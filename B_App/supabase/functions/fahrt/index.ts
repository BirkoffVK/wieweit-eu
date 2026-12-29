// Edge Function „fahrt“ (Sprint 02b): prepoznavanje odgovora i službena vožnja na serveru.
// Popisi odgovora ostaju u bazi (daily_offer_content); preglednik šalje samo što je igrač upisao.
// Logika je ista kao u igri: _shared/lib/ je kopija web/lib/ (npm run supabase:sync).
//
// POST /functions/v1/fahrt, Authorization: Bearer <JWT igrača> (i anonimni), tijelo { aktion, … }:
// Sprint 60 (odluke Kresimira 4. 12. 2026): jedna vožnja dana Von → cilj (iz plana dana, ne iz zahtjeva); nema Rückfahrta ni lokalnog pitanja.
//   antwort  { datum, position, frage_id?, eingabe, ja? }
//            → prepoznavanje, ništa se ne sprema; pogodak vraća i sam odgovor { n, s, j } (igra ga upiše u svoj popis)
//   hin      { datum, request_id, gestartet, antworten[] }                            → službena vožnja dana (atomski)
//   fahrt    { datum }                                                                → vlastita službena vožnja dana ili null
//            (67-01: puni popisi odgovora s udjelom igrača odmah nakon vožnje; 04b ukinut)
//   zusammenfuehren { alt_token }  → vožnje starog anonimnog identiteta prelaze na prijavljeni račun (merge_accounts)
//   konten_verbinden { anderes_token, bleibt } → dva prava računa postaju jedan (konto_merge); bleibt: "ich" | "anderes"
//   profil   { spitzname?, heimat_station?, heimat_ort?, heimat_region? } → Fahrgast spremi (02e); vraća profil
//   konto_loeschen {}                → briše korisnika i sve njegove vožnje (DSGVO); igra zatim kreće anonimno
//                                      (06b: s aktivnim, neotkazanim Aboom 409 – najprije otkazati, da Paddle ne naplaćuje dalje)
//   abo_verwalten {}                 → (Sprint 06b) privremene poveznice Paddle portala: otkaz jednim klikom, način plaćanja,
//                                      pregled; samo za vlastitu pretplatu
//   kandidat { datum, position, nr } → (Sprint 04a) igrač za pitanje kandidira jedan nepriznati upis
//            (nr iz kandidatur.upisi); vraća vlastitu vožnju { fahrt }
//   tagesstand { datum, hin?, hin_radar? } → (Sprint 04c) uživo: broj službenih vožnji dana;
//            od 20 vožnji histogram (5 %) i usporedba igračevog rezultata (hinter/vor); rezultat iz vlastite službene
//            vožnje, inače (Nur zum Spaß) iz zahtjeva
//   preracun { limit? }              → (Sprint 03b) obradi red za preračun; samo admin (admins + prijava s TOTP, aal2)
//   testdaten { schritt, … }         → (Sprint 61-06) admin: testni podaci korak po korak (vidi testdaten.ts)
//   rute { karta, anzahl }           → (77-07) admin: N novih ruta karte (bez datuma; mreža iz netz_orte / netz_kanten, pravila karte)
//   ruta_neu { karta, von?, ziel?, seed?, speichern } → (77-07) admin: ručna ruta (prijedlog / spremanje kao nova ruta)
//   (dan dobiva rutu i paket kroz raspored – baza: admin_raspored_anwenden / admin_raspored_tag)
//   heimat_laden { land, quelle? }   → (79-07) admin: zavičaj igrača za zemlju (GeoNames Postal Codes → heimat_regionen, heimat_orte) – heimat.ts;
//                                      81-10: quelle „orte“ = opći popis naselja (bez PLZ), pokrajina iz obrisa karte
//   orte_kandidaten { land }         → (79-01) admin: kandidati za kolodvore nove karte (GeoNames cities5000, ≥ 5.000 st.) – orte.ts
//   karta_objavi { karta }           → (78-00f) admin: „Objavi mrežu“ – polja, kolodvori u koordinatama karte i manja mjesta → karta_geometrie, spiel_felder
//   razlikovne { zielgruppe, sprache, od?, limit? } → (92-07) admin: razlikovne riječi (`kurz`) za sljedećih `limit` pitanja iza kursora `od`;
//                                      isti izračun kao igra (razlikovneRijeci); vraća { weiter, kraj } – admin ponavlja do kraja
//   cron {}                          → (Sprint 03e) samo pg_cron, zaglavlje x-wieweit-cron = WIEWEIT_CRON_SECRET:
//                                      statistika i konačna rijetkost, preračun, e-poruka za moderaciju
// antworten[i] = { eingabe: string|null, ja?: boolean (prihvaćen „Meinst du?“),
//                  versuche?: (string | { text, zeit? })[], zeit?: ISO }
//
// Sprint 03b (odluke Kresimira 18. 11. 2026): odluke moderatora (answer_reviews/answer_rules) dopunjuju popise dana
// (tagLadenVoll): heute/dauerhaft = novi odgovor (tijekom dana rijetkost kao Flugzeug), alias = dodatni zapis postojećeg.
// Preračun: polje koje je bilo pogođeno ostaje; prazno polje dobiva prvi priznati pokušaj po vremenu.
// Sprint 04a (odluka Kresimira 19. 11. 2026): po pitanju samo JEDAN kandidat (igrač ga bira nakon vožnje; jedini upis =
// automatski kandidat); u red za pregled ulazi samo kandidat, preračun uzima samo njega. Redci prije 04a: stari način.
// Igrač koji otvori igru (aktion fahrt) odmah dobiva preračun svoje vožnje ako čeka u redu.
import { AsyncLocalStorage } from "node:async_hooks";
import { createClient } from "npm:@supabase/supabase-js@2";
import { PaddleFehler, portalLinks } from "../_shared/paddle.ts";
import { ortPruefen, spitznamePruefen } from "../_shared/fahrgast.ts";
import type { Ergebnis, Feld, Frage, Netz, Regeln, Tag } from "../_shared/lib/typen.ts";
import { erkennen, indexBauen, normalisieren, razlikovneRijeci, schluessel, type Index } from "../_shared/lib/erkennen.ts";
import { feldFolge, feldMap } from "../_shared/lib/felder.ts";
import { RECHEN_VERSION, endeBerechnen, fahrtFaktor, kmFuer, summe, tagPfad, testAntwort, zonenDatum } from "../_shared/lib/fahrt.ts";
import { rutenErzeugen, type NetzKante, type NetzOrt, type TrassenRegeln } from "../_shared/lib/trassen.ts";
import { kartaGeometrie, type Klein, type Obris } from "../_shared/lib/karta.ts";
import { testdatenSchritt } from "./testdaten.ts";
import { orteKandidaten } from "./orte.ts";
import { heimatLaden } from "./heimat.ts";

// 78-00g (Kresimir 10. 12. 2026: sadržaj bez builda): mreža i polja po KARTI iz baze (karta_geometrie – „Objavi mrežu“ u adminu), ne više iz
// ugrađenih podataka (spieldaten.ts). 64-01a: pravila iz baze (spiel_regeln).
// Sprint 106-06 (27. 12. 2026): teški podaci se učitavaju iznova samo kad se promijeni verzija sadržaja (inhalt_verzija, čita se jednom u 60 s –
// promjena u adminu i dalje vidljiva za ≤ 60 s), a geometrija samo za kartu iz zahtjeva (prije svih 57 karata, 1,5 MB, svakih 60 s).
type Verzije = Record<string, number>;
let VERZIJE: { t: number; d: Verzije } | null = null;
let VERZIJE_P: Promise<void> | null = null;
function verzijeLaden(): Promise<void> {
  if (VERZIJE && Date.now() - VERZIJE.t < 60000) return Promise.resolve();
  VERZIJE_P ??= (async () => {
    const { data, error } = await admin.rpc("inhalt_verzija_lesen");
    // baza ne odgovara: stara verzija vrijedi još jedan krug; na početku prazna (ključ „“ – učitava se kad verzija stigne)
    VERZIJE = { t: Date.now(), d: error ? (VERZIJE?.d ?? {}) : ((data ?? {}) as Verzije) };
  })().finally(() => (VERZIJE_P = null));
  return VERZIJE_P;
}
const verzija = (...b: string[]) => b.map((x) => VERZIJE?.d[x] ?? 0).join(".");
// hladna instanca: podaci se čitaju usporedno s verzijom (upit za verziju kreće prvi), ključ se upisuje kad stigne
const kljucNakon = async (v: string | null, ...b: string[]) => v ?? (await verzijeLaden(), verzija(...b));
type SpielDaten = { R: Regeln; NETZ: Netz; FM: ReturnType<typeof feldMap> };
const GEO = new Map<string, { v: string; d: Omit<SpielDaten, "R"> }>(); // po karti
const GEO_P = new Map<string, Promise<void>>();
/** geometrija jedne karte – čeka je svaki put koji vozi (tagLaden) i testni podaci */
function geoLaden(karta: string): Promise<void> {
  const v = VERZIJE ? verzija("karte") : null;
  if (!karta || (v && GEO.get(karta)?.v === v)) return Promise.resolve();
  let p = GEO_P.get(karta);
  if (!p) {
    p = (async () => {
      const { data, error } = await admin.from("karta_geometrie").select("netz, felder").eq("karta", karta).maybeSingle();
      if (error) {
        if (GEO.has(karta)) return; // baza trenutačno ne odgovara – stara geometrija vrijedi
        throw new Fehler(500, error.message);
      }
      if (data) GEO.set(karta, { v: await kljucNakon(v, "karte"), d: { NETZ: data.netz as Netz, FM: feldMap(data.felder as Feld[]) } });
      else GEO.delete(karta);
    })().finally(() => GEO_P.delete(karta));
    GEO_P.set(karta, p);
  }
  return p;
}
function spielDaten(spiel: string): SpielDaten {
  const d = GEO.get(IGRE?.d[spiel]?.karta ?? "")?.d;
  if (!d) throw new Fehler(404, "spiel_fehlt");
  return { ...d, R: regeln() };
}
let REGELN: { v: string; d: Regeln | null } | null = null;
async function regelnLaden(): Promise<void> {
  const v = VERZIJE ? verzija("regeln", "igre") : null;
  if (v && REGELN?.v === v) return;
  // pravila su ista za sve igre (pogled spiel_regeln = igre × regeln) – dovoljan je jedan redak
  const { data, error } = await admin.from("spiel_regeln").select("regeln").limit(1);
  // 16. 12. 2026: bez igara (sve igre obrisane, ed_03) pogled je prazan – admin radnje (kandidati, objava mreže) moraju raditi;
  // regeln_fehlen javlja regeln() tek kad radnja stvarno treba igru
  if (error) {
    if (REGELN) return; // baza trenutačno ne odgovara – stara pravila vrijede još jedan krug
    throw new Fehler(500, error.message);
  }
  REGELN = { v: await kljucNakon(v, "regeln", "igre"), d: (data?.[0]?.regeln as Regeln | undefined) ?? null };
}
// 77-07 (Kresimir 10. 12. 2026): igre iz baze – karta, zona karte (dan igre, „jučer“, zatvaranje dana), jezik pitanja (po verziji sadržaja, 106-06).
// sprache = jezik za prepoznavanje i moderaciju (dva slova; at / ch → de preko jezici.ui_sprache).
// 81-03: jezici = jezici sadržaja igre (osnovni prvi + dodatni jezici izvora; ui = jezik sučelja tog jezika, npr. chf → fr-CH)
// 87-14d: igra kontinenta (karta KO-…) – jezik → izvor (quelle, izdanje); dan na jeziku igrača gradi tag_fragen_izvor
type IgraInfo = { karta: string; zona: string; jezik: string; sprache: string; aktiv: boolean; jezici: { kod: string; ui: string; quelle?: string; izdanje?: string }[] };
let IGRE: { v: string; d: Record<string, IgraInfo>; geo: Set<string> } | null = null; // geo = karte s objavljenom mrežom
// zadana igra = prva aktivna igra (redoslijed u adminu)
let STANDARD = "";
async function igrenLaden(): Promise<void> {
  const v = VERZIJE ? verzija("igre", "karte") : null;
  if (v && IGRE?.v === v) return;
  const [ig, ge, zg, jz] = await Promise.all([
    admin.from("igre").select("kod, karta, jezik, aktiv, reihenfolge, nr, quellen, karte(zeitzone), jezici(ui_sprache)").order("reihenfolge").order("nr"),
    admin.from("karta_geometrie").select("karta"),
    admin.from("zielgruppen").select("id, sprache, dodatni_jezici"), // 81-03; 87-14d: sprache
    admin.from("jezici").select("kod, ui_sprache"),
  ]);
  if (ig.error || ge.error || zg.error || jz.error || !ig.data) { // 16. 12. 2026: prazan popis igara dopušten (spiel_fehlt kad radnja treba igru)
    if (IGRE) return;
    throw new Fehler(500, ig.error?.message ?? ge.error?.message ?? zg.error?.message ?? jz.error?.message ?? "igre_fehlen");
  }
  const dodatni = new Map((zg.data ?? []).map((z) => [z.id as string, (z.dodatni_jezici ?? []) as string[]]));
  const jezikIzvora = new Map((zg.data ?? []).map((z) => [z.id as string, String(z.sprache ?? "")]));
  const uiVon = new Map((jz.data ?? []).map((j) => [j.kod as string, String(j.ui_sprache ?? j.kod)]));
  // deno-lint-ignore no-explicit-any
  const jeziciVon = (x: any) => {
    if (String(x.karta).startsWith("KO-")) {
      // 87-14d: kontinent – jezik izvora prije dodatnih, raniji izvor prije kasnijeg (kao igra_izvori_jezika)
      const m = new Map<string, { quelle: string; izdanje: string }>();
      const qs = (Array.isArray(x.quellen) ? x.quellen : []) as { quelle: string; izdanje: string }[];
      for (const q of qs) {
        const j = jezikIzvora.get(q.quelle);
        if (j && !m.has(j)) m.set(j, q);
      }
      for (const q of qs) for (const d of dodatni.get(q.quelle) ?? []) if (!m.has(d)) m.set(d, q);
      const l = [x.jezik, ...[...m.keys()].filter((k) => k !== x.jezik).sort()];
      return l.map((kod) => ({ kod, ui: uiVon.get(kod) ?? kod, ...(m.get(kod) ?? {}) }));
    }
    const l: string[] = [x.jezik];
    for (const q of Array.isArray(x.quellen) ? x.quellen : []) for (const d of dodatni.get(q?.quelle) ?? []) if (!l.includes(d)) l.push(d);
    return l.map((kod) => ({ kod, ui: uiVon.get(kod) ?? kod }));
  };
  // deno-lint-ignore no-explicit-any
  const kljuc = await kljucNakon(v, "igre", "karte");
  IGRE = { v: kljuc, geo: new Set((ge.data ?? []).map((g) => g.karta as string)), d: Object.fromEntries(ig.data.map((x: any) => [x.kod as string, {
    karta: x.karta, zona: x.karte?.zeitzone ?? "Europe/Berlin", jezik: x.jezik, sprache: String(x.jezici?.ui_sprache ?? x.jezik).slice(0, 2), aktiv: !!x.aktiv,
    jezici: jeziciVon(x),
  }])) };
  // deno-lint-ignore no-explicit-any
  STANDARD = ((ig.data.find((x: any) => x.aktiv) ?? ig.data[0])?.kod ?? "") as string;
}
const zone = (spiel = STANDARD) => IGRE?.d[spiel]?.zona ?? "Europe/Berlin";
function regeln(): Regeln {
  const r = REGELN?.d;
  if (!r) throw new Fehler(500, "regeln_fehlen");
  return r;
}
// postaje profila (zavičaj): kolodvori svih objavljenih karata
async function istStation(id: string): Promise<boolean> {
  const { data, error } = await admin.from("karta_geometrie").select("karta").contains("netz", { orte: [{ id }] }).limit(1);
  if (error) throw new Fehler(500, error.message);
  return !!data?.length;
}
// Testmodus (Sprint 39, odluka Kresimira 27. 11. 2026): brojevi kao odgovori (km vozila), erkennung-ispis,
// heute_loeschen – samo za prijavljene račune s popisa `testmodus_emails` (Admin → Einstellungen; baza: ist_tester).
// Secret WIEWEIT_TESTMODUS ostaje glavni prekidač: 0 = nitko (zadano uključeno). Po zahtjevu, bez dijeljenja među zahtjevima.
const TESTMODUS_GLOBAL = Deno.env.get("WIEWEIT_TESTMODUS") !== "0";
const testCtx = new AsyncLocalStorage<boolean>();
const testmodus = () => testCtx.getStore() === true;
const testerCache = new Map<string, { bis: number; ja: boolean }>(); // 60 s po korisniku (jedan upit manje po zahtjevu)
async function istTester(uid: string): Promise<boolean> {
  if (!TESTMODUS_GLOBAL) return false;
  const c = testerCache.get(uid);
  if (c && c.bis > Date.now()) return c.ja;
  const { data, error } = await admin.rpc("ist_tester", { p_uid: uid });
  const ja = !error && data === true;
  testerCache.set(uid, { bis: Date.now() + 60000, ja });
  return ja;
}

function geheimerSchluessel(): string {
  const roh = Deno.env.get("SUPABASE_SECRET_KEYS");
  if (roh) {
    try {
      const k = JSON.parse(roh) as Record<string, string>;
      const v = k.default ?? Object.values(k)[0];
      if (v) return v;
    } catch {
      // pada na stari ključ
    }
  }
  return Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!;
}
const admin = createClient(Deno.env.get("SUPABASE_URL")!, geheimerSchluessel(), {
  auth: { persistSession: false, autoRefreshToken: false },
});

const CORS = {
  "Access-Control-Allow-Origin": "*",
  "Access-Control-Allow-Headers": "authorization, x-client-info, apikey, content-type",
  "Access-Control-Allow-Methods": "POST, OPTIONS",
};

// Sprint 37 (odluka Kresimira 25. 11. 2026): igraču se šalje KOD greške (+ vrijednosti), tekst bira igra na jeziku igrača
// (web/texte/<jezik>.json → server.<kod>). Poruke iz baze (error.message) i dalje idu kao tekst u polju fehler.
class Fehler extends Error {
  constructor(public status: number, msg: string, public werte?: Record<string, string | number>) {
    super(msg);
  }
}
const KOD = /^[a-z][a-z0-9_]*$/;
const fehlerJson = (e: { message: string; status: number; werte?: Record<string, string | number> }) =>
  json(KOD.test(e.message) ? { code: e.message, werte: e.werte, fehler: e.message } : { fehler: e.message }, e.status);

const json = (body: unknown, status = 200) =>
  new Response(JSON.stringify(body), { status, headers: { ...CORS, "Content-Type": "application/json" } });

const heute = (spiel = STANDARD) => zonenDatum(Date.now(), zone(spiel)); // 57-09: dan po zoni igre
const DATUM = /^\d{4}-\d{2}-\d{2}$/;

// 77-07 (Kresimir 10. 12. 2026): igra = karta + jezik pitanja, šifra IG001-K-DE-L-de (daily_offers.igra, igre.kod). Zahtjev nosi igra
// (ili stari ključ spiel); bez nje zadana igra. Igra je igriva čim za nju postoje objavljeni dani u rasporedu.
const SPIEL_RE = /^IG\d{3}-K-(?:[A-Z]{2}|IR-[A-Z0-9-]+|KO-[A-Z]{2})-L-[a-z]{2,3}$/; // 80-02: jezik 2–3 slova (chd); 87-05: IR karta (IR-DACH); 87-14a: kontinent (KO-EU)
// deno-lint-ignore no-explicit-any
function spielAus(b: any): string {
  const s = b?.igra ?? b?.spiel ?? STANDARD;
  if (typeof s !== "string" || !SPIEL_RE.test(s)) throw new Fehler(400, "spiel_ungueltig");
  if (!IGRE?.d[s]) throw new Fehler(404, "spiel_fehlt");
  return s;
}
const UUID = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i;
const text = (x: unknown, max = 120) => (typeof x === "string" ? x.trim().slice(0, max) : "");
const zeit = (x: unknown) => (typeof x === "string" && !Number.isNaN(Date.parse(x)) ? new Date(x).toISOString() : null);

// ---------- igrač ----------
async function nutzer(req: Request): Promise<{ uid: string; aal: string | null }> {
  const token = (req.headers.get("Authorization") ?? "").replace(/^Bearer\s+/i, "");
  if (!token) throw new Fehler(401, "nicht_angemeldet");
  const { data, error } = await admin.auth.getClaims(token);
  const sub = data?.claims?.sub;
  if (error || typeof sub !== "string") throw new Fehler(401, "sitzung_ungueltig");
  const aal = (data?.claims as { aal?: unknown } | undefined)?.aal;
  return { uid: sub, aal: typeof aal === "string" ? aal : null };
}

// admin = upisan u admins i prijavljen s drugim faktorom (isto pravilo kao public.is_admin u bazi)
async function adminPruefen(uid: string, aal: string | null) {
  if (aal !== "aal2") throw new Fehler(403, "nur_admin_2fa");
  const { data, error } = await admin.from("admins").select("user_id").eq("user_id", uid).maybeSingle();
  if (error) throw new Fehler(500, error.message);
  if (!data) throw new Fehler(403, "nur_admin");
}

// ---------- dan (kratka predmemorija u funkciji) ----------
type TagVoll = Tag;
type TagDaten = { offerId: number; datum: string; rulesVersion: string; tag: TagVoll; spiel: string };
const CACHE = new Map<string, { t: number; d: TagDaten }>();

async function tagLaden(datum: unknown, spiel = STANDARD): Promise<TagDaten> {
  if (typeof datum !== "string" || !DATUM.test(datum)) throw new Fehler(400, "datum_fehlt");
  if (datum > heute(spiel)) throw new Fehler(404, "tag_nicht_frei");
  const ck = `${spiel}|${datum}`;
  const c = CACHE.get(ck);
  const geo = geoLaden(IGRE?.d[spiel]?.karta ?? ""); // 106-06: mreža karte usporedno s danom
  if (c && Date.now() - c.t < 5 * 60000) {
    await geo;
    return c.d;
  }
  const [{ data, error }] = await Promise.all([
    admin
      .from("daily_offers")
      .select("id, game_date, status, rules_version, daily_offer_content(full_day)")
      .eq("igra", spiel)
      .eq("game_date", datum)
      .maybeSingle(),
    geo,
  ]);
  if (error) throw new Fehler(500, error.message);
  if (!data || data.status === "draft") throw new Fehler(404, "kein_fahrplan");
  const inhalt = Array.isArray(data.daily_offer_content) ? data.daily_offer_content[0] : data.daily_offer_content;
  if (!inhalt?.full_day) throw new Fehler(500, "tagesinhalt_fehlt");
  const d: TagDaten = { offerId: data.id, datum, rulesVersion: data.rules_version, tag: inhalt.full_day as TagVoll, spiel };
  CACHE.set(ck, { t: Date.now(), d });
  return d;
}

// ---------- odluke moderatora → dopuna popisa dana (Sprint 03b) ----------
type Extra = { qid: string; neu: boolean; upis: string; name: string; kod?: string | null; sprache?: string }; // 63-03c: kod = šifra ciljnog odgovora (alias); 65-04b1: jezik upisa
const EXTRA_CACHE = new Map<number, { t: number; d: Extra[] }>();
// 92-09 (O8): odbijeni unosi (answer_rules falsch) po „pitanje|jezik“ – ključevi moderacije; osvježava se s extrasLaden, samo na serveru
let FALSCH = new Map<string, Set<string>>();
const indexMitFalsch = (f: Frage): Index => ({ ...indexBauen(f), falsch: FALSCH.get(`${f.id}|${f.sprache ?? "de"}`) });
// novi odgovor tijekom dana vrijedi kao vrlo rijedak (Flugzeug); konačnu rijetkost računa ponoćni posao (03e)
const seltenNeu = () => regeln().fahrzeuge.find((f) => f.id === "flugzeug")?.ab_seltenheit ?? 0.9;

async function extrasLaden(offerId: number, frisch = false): Promise<Extra[]> {
  const c = EXTRA_CACHE.get(offerId);
  if (!frisch && c && Date.now() - c.t < 60000) return c.d;
  const [regeln, tag] = await Promise.all([
    admin
      .from("answer_rules")
      .select("id, question_id, normalized, kind, display, canonical, antwort_kod, sprache")
      .in("kind", ["dauerhaft", "alias", "falsch"])
      .order("id"),
    admin
      .from("answer_reviews")
      .select("id, question_id, normalized, status, sample, canonical, antwort_kod, sprache")
      .eq("daily_offer_id", offerId)
      .in("status", ["heute", "dauerhaft", "alias"])
      .order("id"),
  ]);
  if (regeln.error) throw new Fehler(500, regeln.error.message);
  if (tag.error) throw new Fehler(500, tag.error.message);
  const d: Extra[] = [];
  const schon = new Set<string>();
  const falsch = new Map<string, Set<string>>();
  for (const r of regeln.data ?? []) {
    if (r.kind === "falsch") {
      const k = `${r.question_id}|${r.sprache ?? "de"}`;
      (falsch.get(k) ?? falsch.set(k, new Set()).get(k)!).add(r.normalized);
      continue;
    }
    schon.add(`${r.question_id}|${r.sprache}|${r.normalized}`);
    d.push({ qid: r.question_id, neu: r.kind === "dauerhaft", upis: r.display, name: r.canonical, kod: r.antwort_kod, sprache: r.sprache });
  }
  for (const r of tag.data ?? []) {
    if (schon.has(`${r.question_id}|${r.sprache}|${r.normalized}`)) continue;
    d.push({ qid: r.question_id, neu: r.status !== "alias", upis: r.sample, name: r.canonical, kod: r.antwort_kod, sprache: r.sprache });
  }
  EXTRA_CACHE.set(offerId, { t: Date.now(), d });
  FALSCH = falsch;
  return d;
}

// kopija pitanja s dopunama; novi odgovori idu na kraj popisa (postojeći indeksi ostaju isti)
function frageMitExtras(f: Frage, ex: Extra[]): Frage {
  const antworten = f.antworten.map((a) => ({ ...a, a: [...a.a] }));
  for (const e of ex) {
    // 63-03c: alias se veže uz odgovor po šifri (isti odgovor u svakom jeziku); bez šifre po nazivu
    const ziel = normalisieren(e.name);
    const vorhanden = (e.kod ? antworten.find((a) => a.k === e.kod) : undefined) ?? antworten.find((a) => normalisieren(a.n) === ziel);
    if (vorhanden) {
      if (!vorhanden.a.includes(e.upis)) vorhanden.a.push(e.upis);
    } else {
      // 63-05: novi odgovor (dauerhaft) nosi šifru dodijeljenu u moderaciji – vožnja je sprema izravno
      antworten.push({ n: e.name, a: e.upis !== e.name ? [e.upis] : [], s: seltenNeu(), ...(e.kod ? { k: e.kod } : {}) });
    }
  }
  return { ...f, antworten };
}

// ---------- konačna rijetkost zatvorenog dana (Sprint 03e) ----------
// pitanje → (ime odgovora → seltenheit); samo odgovori s dovoljno vožnji (ostali zadržavaju seltenheit_start)
type Stats = Map<string, Map<string, number>>;
const STATS_CACHE = new Map<number, { t: number; d: Stats }>();

async function statsLaden(offerId: number, frisch = false): Promise<Stats> {
  const c = STATS_CACHE.get(offerId);
  if (!frisch && c && Date.now() - c.t < 5 * 60000) return c.d;
  const { data, error } = await admin
    .from("answer_daily_stats")
    .select("question_id, canonical, seltenheit")
    .eq("daily_offer_id", offerId)
    .not("seltenheit", "is", null);
  if (error) throw new Fehler(500, error.message);
  const d: Stats = new Map();
  for (const z of data ?? []) {
    if (!d.has(z.question_id)) d.set(z.question_id, new Map());
    d.get(z.question_id)!.set(z.canonical, Number(z.seltenheit));
  }
  STATS_CACHE.set(offerId, { t: Date.now(), d });
  return d;
}

// Test 24. 11. 2026 (odluka Kresimira, kao dokle.eu): udio današnjih vožnji s istim odgovorom – iz answer_daily_stats
// (satni izračun); samo kad pitanje ima barem 20 vožnji, inače igra pokazuje riječ rijetkosti
// 68-01 (Kresimir 6. 12. 2026): udio među igračima istog jezika sadržaja (answer_daily_stats.sprache, prag 20 po jeziku)
// 106-06: predmemorija drži obećanje – jedan upit po danu (prije je svaki odgovor dana, dok je prazna, slao vlastiti isti upit)
type Anteile = { a: Map<string, number>; n: Map<string, number> };
const ANTEIL_CACHE = new Map<number, { t: number; p: Promise<Anteile | null> }>();
async function anteileDesTages(offerId: number): Promise<Anteile | null> {
    const { data, error } = await admin
      .from("answer_daily_stats")
      .select("direction, question_id, canonical, sprache, share, n_total")
      .eq("daily_offer_id", offerId);
    if (error) return null;
    const a = new Map<string, number>();
    const n = new Map<string, number>();
    for (const z of data ?? []) {
      const q = `${z.sprache}|${z.direction}|${z.question_id}`;
      a.set(`${q}|${z.canonical}`, Number(z.share));
      n.set(q, Math.max(n.get(q) ?? 0, Number(z.n_total)));
    }
    // 81-03: „*“ = svi jezici zajedno (igra s više jezika) – udio = zbroj odgovora ÷ zbroj vožnji svih jezika
    const broj = new Map<string, number>();
    for (const z of data ?? []) {
      const q = `*|${z.direction}|${z.question_id}`;
      const k = `${q}|${z.canonical}`;
      broj.set(k, (broj.get(k) ?? 0) + Number(z.share) * (n.get(`${z.sprache}|${z.direction}|${z.question_id}`) ?? 0));
    }
    for (const [q, v] of [...n]) if (!q.startsWith("*|")) n.set(`*|${q.slice(q.indexOf("|") + 1)}`, (n.get(`*|${q.slice(q.indexOf("|") + 1)}`) ?? 0) + v);
    for (const [k, v] of broj) {
      const g = n.get(k.slice(0, k.lastIndexOf("|"))) ?? 0;
      if (g > 0) a.set(k, v / g);
    }
    return { a, n };
}
async function anteilLaden(offerId: number, richtung: string, qid: string, canonical: string, sprache: string): Promise<number | null> {
  let z = ANTEIL_CACHE.get(offerId);
  if (!z || Date.now() - z.t > 2 * 60000) {
    z = { t: Date.now(), p: anteileDesTages(offerId) };
    ANTEIL_CACHE.set(offerId, z);
  }
  const c = await z.p;
  if (!c) {
    if (ANTEIL_CACHE.get(offerId) === z) ANTEIL_CACHE.delete(offerId); // greška: sljedeći poziv pokušava ponovno
    return null;
  }
  const q = `${sprache}|${richtung}|${qid}`;
  if ((c.n.get(q) ?? 0) < 20) return null;
  return c.a.get(`${q}|${canonical}`) ?? 0;
}

function tagMitExtras(t: TagDaten, ex: Extra[], st?: Stats | null): TagDaten {
  if (!ex.length && !st?.size) return t;
  const proFrage = new Map<string, Extra[]>();
  for (const e of ex) proFrage.set(e.qid, [...(proFrage.get(e.qid) ?? []), e]);
  const f = (q: Frage) => {
    let n = proFrage.has(q.id) ? frageMitExtras(q, proFrage.get(q.id)!) : q;
    const s = st?.get(q.id);
    if (s?.size) {
      if (n === q) n = { ...q, antworten: q.antworten.map((a) => ({ ...a })) };
      for (const a of n.antworten) if (s.has(a.n)) a.s = s.get(a.n)!;
    }
    return n;
  };
  return { ...t, tag: { ...t.tag, fragen: t.tag.fragen.map(f) } };
}

// 45-P4 (odluka Kresimira 29. 11. 2026): „konačna rijetkost ne mijenja rezultat … kako je bilo, bilo je“. Vožnja se uvijek boduje
// rijetkošću s popisa (seltenheit_start); odgovori igrača (answer_daily_stats) služe samo za prikaz („Im Vergleich“, udio, Reisen).
// Naknadno se preračunava samo vožnja igrača čiji je predloženi odgovor priznat (recalc_enqueue) – i ona rijetkošću s popisa.
// Prekidač ostaje radi starog pravila (17. 11. 2026: zatvoren dan = rijetkost iz odgovora igrača + ponoćni preračun svih vožnji).
const SELTENHEIT_AUS_SPIELERN = false;

// 77-07: pitanja dana su već na jeziku igre (raspored: paket na jeziku igre) – bez skupina i bez prijevoda dana;
// odluke moderacije vrijede na jeziku igre (65-04b1: na jeziku na kojem su nastale)
// 81-03: ui = jezik sučelja / upisa igrača (fr-CH ili fr) – u igri s više jezika bira jezik sadržaja (inhaltSprache)
async function tagLadenVoll(datum: unknown, frisch = false, spiel = STANDARD, ui?: string | null): Promise<TagDaten> {
  const t = await tagLaden(datum, spiel);
  const [ex, st] = await Promise.all([
    extrasLaden(t.offerId, frisch),
    SELTENHEIT_AUS_SPIELERN && t.datum < heute(t.spiel) ? statsLaden(t.offerId, frisch) : null,
  ]);
  const s = spielSprache(spiel);
  if (IGRE?.d[spiel]?.karta.startsWith("KO-")) return await tagKontinent(t, ex, st, ui);
  if (!mehrsprachig(spiel)) return mitSprache(tagMitExtras(t, ex.filter((e) => (e.sprache ?? s) === s), st), s);
  // 81-03: odluke moderacije svih jezika igre vrijede za sve (alias se veže uz šifru odgovora)
  const sve = new Set(IGRE!.d[spiel].jezici.map((j) => j.ui.slice(0, 2)));
  const kod = inhaltSprache(spiel, ui);
  return mitSprache(naJeziku(tagMitExtras(t, ex.filter((e) => sve.has(e.sprache ?? s)), st), kod), uiJezika(spiel, kod).slice(0, 2));
}

// 87-14d: igra kontinenta – osnovni dan (ruta, paket) + pitanja i popis odgovora iz izvora jezika igrača (po šiframa; id pitanja osnovni,
// o = osnovni naziv – zajednička statistika). Prepoznavanje samo na jeziku igrača (41 jezik zajedno – preveliko i sudari među jezicima).
// Odluke moderacije: samo jezika igrača. Bez izvora za jezik (ili greška) → osnovni dan.
const TAG_JEZIK = new Map<string, { t: number; f: Frage[] | null }>();
async function tagKontinent(t: TagDaten, ex: Extra[], st: Stats | null, ui?: string | null): Promise<TagDaten> {
  const kod = inhaltSprache(t.spiel, ui);
  const j = IGRE!.d[t.spiel].jezici.find((x) => x.kod === kod);
  let tag = t;
  if (kod !== IGRE!.d[t.spiel].jezik && j?.quelle) {
    const ck = `${t.offerId}|${kod}`;
    let c = TAG_JEZIK.get(ck);
    if (!c || Date.now() - c.t > 5 * 60000) {
      const { data, error } = await admin.rpc("tag_fragen_izvor", {
        p_kat: t.tag.fragen.map((f) => f.id), p_quelle: j.quelle, p_izdanje: j.izdanje, p_jezik: kod,
      });
      c = { t: Date.now(), f: error ? null : ((data ?? null) as Frage[] | null) };
      TAG_JEZIK.set(ck, c);
    }
    if (c.f?.length === t.tag.fragen.length) tag = { ...t, tag: { ...t.tag, fragen: c.f } };
  }
  const sp = uiJezika(t.spiel, tag === t ? IGRE!.d[t.spiel].jezik : kod).slice(0, 2);
  const bezL = { ...tag, tag: { ...tag.tag, fragen: tag.tag.fragen.map((f) => { const { l: _l, ...x } = f as Frage & { l?: unknown }; return x as Frage; }) } };
  return mitSprache(tagMitExtras(bezL, ex.filter((e) => (e.sprache ?? sp) === sp), st), sp);
}

// ---------- 81-03 igra s više jezika (Švicarska: chd · chf · chi) ----------
const mehrsprachig = (spiel: string) => (IGRE?.d[spiel]?.jezici.length ?? 0) > 1;
const uiJezika = (spiel: string, kod: string) => IGRE?.d[spiel]?.jezici.find((j) => j.kod === kod)?.ui ?? kod;
// jezik sadržaja igrača: točno sučelje (fr-CH → chf), zatim isti osnovni jezik (fr / fr-FR → chf), inače osnovni jezik igre (kao igra_jezik_za)
function inhaltSprache(spiel: string, ui?: string | null): string {
  const l = IGRE?.d[spiel]?.jezici ?? [];
  const u = String(ui ?? "").toLowerCase();
  return (
    l.find((j) => j.ui.toLowerCase() === u)?.kod ??
    l.slice(1).find((j) => u && j.ui.toLowerCase().split("-")[0] === u.split("-")[0])?.kod ??
    IGRE?.d[spiel]?.jezik ??
    "de"
  );
}
type JezikTekst = { frage?: string; grenzen?: string; n?: string; a?: string[]; r?: string[] };
// dan na jeziku igrača: pitanje i nazivi iz „l“ (81-02), bez prijevoda osnovni; prepoznavanje prima nazive i aliase SVIH jezika igre;
// o = osnovni naziv (spremanje i statistika zajednička, ursprung); redoslijed odgovora (indeksi) ostaje isti
function naJeziku(t: TagDaten, kod: string): TagDaten {
  const osnovni = IGRE?.d[t.spiel]?.jezik;
  const fragen = t.tag.fragen.map((f) => {
    const { l: fl, ...frage } = f as Frage & { l?: Record<string, JezikTekst> };
    const ft = kod !== osnovni ? fl?.[kod] : undefined;
    const antworten = frage.antworten.map((a) => {
      if (!a) return a;
      const { l: al, ...ant } = a as typeof a & { l?: Record<string, JezikTekst> };
      const n = (kod !== osnovni ? al?.[kod]?.n : undefined) || ant.n;
      const svi = [ant.n, ...(ant.a ?? []), ...Object.values(al ?? {}).flatMap((x) => [x.n ?? "", ...(x.a ?? [])])];
      // 92-06: razlikovne riječi svih jezika igre – samo kad ih ima svaki jezik, inače ih jezgra računa sama (92-05)
      const rs = [ant.r, ...Object.values(al ?? {}).map((x) => x.r)];
      const r = rs.every(Array.isArray) ? [...new Set(rs.flat() as string[])] : undefined;
      const { r: _r, ...bez } = ant;
      return { ...bez, n, a: [...new Set(svi.filter((x) => x && x !== n))], ...(n !== ant.n ? { o: ant.o ?? ant.n } : {}), ...(r ? { r } : {}) };
    });
    return { ...frage, ...(ft?.frage ? { frage: ft.frage, grenzen: ft.grenzen ?? "" } : {}), antworten };
  });
  return { ...t, tag: { ...t.tag, fragen } };
}

// 65-03a: pitanje nosi jezik svog popisa – prepoznavanje bira modul tog jezika (indexBauen)
function mitSprache(t: TagDaten, sprache: string): TagDaten {
  return { ...t, tag: { ...t.tag, fragen: t.tag.fragen.map((f) => ({ ...f, sprache })) } };
}

// jezik upisa igrača (sučelje) – sprema se uz vožnju i moderaciju (65-04b1); pitanja su na jeziku igre
// deno-lint-ignore no-explicit-any
function sprachAus(b: any): string | null {
  const s = typeof b?.sprache === "string" ? b.sprache.slice(0, 2).toLowerCase() : "";
  return /^[a-z]{2}$/.test(s) ? s : null;
}
// 81-03: jezik sučelja igrača (puni, npr. fr-CH) – bira jezik sadržaja u igri s više jezika; stari klijent šalje samo sprache
// deno-lint-ignore no-explicit-any
const uiAus = (b: any): string | null => (typeof b?.ui === "string" && /^[a-z]{2}(-[A-Z]{2})?$/.test(b.ui) ? b.ui : sprachAus(b));
// 81-03: udio igrača – igra s više jezika broji sve jezike zajedno („*“), inače po jeziku vožnje (68-01)
const statSprache = (spiel: string, sprache: string) => (mehrsprachig(spiel) ? "*" : sprache);
// jezik pitanja igre (dva slova za prepoznavanje): igre.jezik preko jezici.ui_sprache
const spielSprache = (spiel: string): string => IGRE?.d[spiel]?.sprache ?? "de";
const ursprung = (a: { n: string; o?: string }) => a.o ?? a.n; // izvorni naziv za spremanje i statistiku

// ---------- kontekst vožnje (put, faktor, pitanja, polja) ----------
// Sprint 60: Von i cilj dolaze iz plana dana (isti za sve igrače)
function hinKontext(t: TagDaten) {
  const { R, NETZ, FM } = spielDaten(t.spiel);
  const pfad = tagPfad(NETZ, t.tag);
  return {
    von: t.tag.von,
    nach: t.tag.ziel,
    pfad,
    faktor: fahrtFaktor(pfad[pfad.length - 1].km, R, t.tag.fragen.length), // 87-09: 8 / n
    fragen: t.tag.fragen,
    folge: feldFolge(NETZ, pfad),
    R,
    NETZ,
    FM,
  };
}

// ---------- prepoznavanje jednog odgovora (isto kao Spiel.tsx: senden / vorschlagAntwort) ----------
type Eingabe = { eingabe?: unknown; ja?: unknown; versuche?: unknown; zeit?: unknown };

function auswerten(frage: Frage, faktor: number, e: Eingabe, R: Regeln): { idx: number | null; erkennung: string; korrigiert: boolean } {
  const t = text(e?.eingabe);
  if (!t) return { idx: null, erkennung: "keine_antwort", korrigiert: false }; // 65-07a: kod
  if (testmodus() && /^\d+$/.test(t)) {
    const zahl = parseInt(t, 10);
    if (zahl === 0) return { idx: null, erkennung: "Test 0", korrigiert: false };
    const idx = testAntwort(frage, zahl, faktor, R);
    if (idx != null) return { idx, erkennung: `Test ${zahl}`, korrigiert: false };
  }
  const r = erkennen(t, indexMitFalsch(frage));
  if (r.typ === "treffer") return { idx: r.idx, erkennung: r.grund, korrigiert: r.korrigiert };
  if (r.typ === "vorschlag" && e?.ja === true) return { idx: r.idx, erkennung: `ja:${r.grund}`, korrigiert: true }; // 65-03a: kod
  return { idx: null, erkennung: r.grund, korrigiert: false };
}

// krivi pokušaji: stari klijent šalje tekstove, novi { text, zeit }; norm i zeit trebaju redu za pregled (03a)
type VersuchZeile = { text: string; grund: string; norm: string; zeit?: string };
// 65-03d: norm = ključ moderacije po jeziku popisa (pitanje nosi jezik – mitSprache)
function versucheAus(x: unknown, sprache?: string): VersuchZeile[] {
  return (Array.isArray(x) ? x : [])
    .slice(0, 40)
    .map((v) => {
      const o: { text?: unknown; zeit?: unknown } = v && typeof v === "object" ? (v as { text?: unknown; zeit?: unknown }) : { text: v };
      const t = text(o.text);
      const z = zeit(o.zeit);
      return t ? { text: t, grund: "nicht_auf_liste", norm: schluessel(t, sprache), ...(z ? { zeit: z } : {}) } : null;
    })
    .filter((v): v is VersuchZeile => v != null);
}

function ergebnisAus(frage: Frage, faktor: number, e: Eingabe, R: Regeln): Ergebnis {
  const a = auswerten(frage, faktor, e, R);
  const { fahrzeug, km } = kmFuer(a.idx == null ? null : frage.antworten[a.idx], R, faktor);
  const versuche = versucheAus(e?.versuche, frage.sprache);
  const eingabe = text(e?.eingabe);
  return {
    antwort: a.idx,
    fahrzeug,
    km,
    versuche,
    ...(eingabe ? { eingabe } : {}),
    ...(a.idx != null ? { korrigiert: a.korrigiert } : {}),
    ...(testmodus() ? { erkennung: a.erkennung } : {}),
  };
}

// redci za journey_answers
function antwortZeilen(fragen: Frage[], faktor: number, eingaben: Eingabe[], R: Regeln) {
  return fragen.map((f, i) => {
    const e = eingaben[i] ?? {};
    const a = auswerten(f, faktor, e, R);
    const erg = ergebnisAus(f, faktor, e, R);
    const roh = text(e.eingabe);
    return {
      position: i + 1,
      question_id: f.id,
      raw_answer: roh,
      normalized: schluessel(roh, f.sprache), // 65-03d: ključ po jeziku popisa
      canonical: a.idx == null ? null : ursprung(f.antworten[a.idx]), // 65-02a: izvorni naziv (statistika zajednička)
      antwort_kod: a.idx == null ? null : (f.antworten[a.idx].k ?? null), // 63-03e: šifra odgovora izravno (okidač samo zaštita)
      answer_index: a.idx,
      recognition: a.erkennung,
      vehicle: erg.fahrzeug,
      km: Math.round(erg.km * 100) / 100,
      attempts: erg.versuche,
      answered_at: zeit(e.zeit),
      confirmed: e.ja === true,
    };
  });
}

function eingabenAus(x: unknown, n: number): Eingabe[] {
  if (!Array.isArray(x) || x.length !== n) throw new Fehler(400, "antworten_anzahl", { n });
  return x.map((e) => (e && typeof e === "object" ? (e as Eingabe) : {}));
}

// ---------- odgovor klijentu: službena vožnja s rješenjima ----------
type Zeile = {
  direction: "hin" | "rueck";
  position: number;
  raw_answer: string;
  answer_index: number | null;
  recognition: string;
  vehicle: string | null;
  km: number | string;
  attempts: { text: string; grund: string }[];
  canonical: string | null;
  antwort_kod?: string | null; // 65-02a: odgovor po šifri (popis može biti preveden)
  kandidat_upisi?: { nr: number; text: string }[] | null; // 04a: nepriznati upisi (null = redak prije 04a)
  candidate_no?: number | null;
  candidate_auto?: boolean | null;
  km_start?: number | string | null; // Test 24. 11. 2026: km pri dolasku (prije preračuna)
  vehicle_start?: string | null;
};

// status vlastitih neprepoznatih upisa (03d, zahtjev Kresimira 18. 11. 2026): Fahrtenbuch pokazuje svaki upis sa statusom
type Pruefung = { text: string; status: "offen" | "anerkannt" | "abgelehnt"; als?: string };
const PRUEF_STATUS: Record<string, Pruefung["status"]> = {
  pending: "offen",
  heute: "anerkannt",
  dauerhaft: "anerkannt",
  alias: "anerkannt",
  falsch: "abgelehnt",
};

async function pruefungenLaden(journeyId: string): Promise<Map<string, Pruefung[]>> {
  const { data, error } = await admin
    .from("answer_entries")
    .select("direction, position, attempt_no, raw_text, answer_reviews(status, canonical)")
    .eq("journey_id", journeyId)
    .order("attempt_no");
  const m = new Map<string, Pruefung[]>();
  const zadnji = new Map<string, Pruefung>();
  if (error) {
    console.error("pruefungenLaden", error.message); // bez statusa vožnja se i dalje prikazuje
    return m;
  }
  // deno-lint-ignore no-explicit-any
  for (const z of (data ?? []) as any[]) {
    const r = Array.isArray(z.answer_reviews) ? z.answer_reviews[0] : z.answer_reviews;
    const status = PRUEF_STATUS[r?.status] ?? "offen";
    const k = `${z.direction}${z.position}`;
    const p: Pruefung = { text: z.raw_text, status, ...(status === "anerkannt" && r?.canonical ? { als: r.canonical } : {}) };
    if (z.attempt_no === 0) zadnji.set(k, p); // konačni upis polja dolazi nakon pokušaja
    else m.set(k, [...(m.get(k) ?? []), p]);
  }
  for (const [k, p] of zadnji) m.set(k, [...(m.get(k) ?? []), p]);
  return m;
}

// 04a: nepriznati upisi pitanja i izabrani kandidat (samo redci od 04a koji imaju upise)
function kandidaturAus(z: Zeile, offen: boolean): Pick<Ergebnis, "kandidatur"> {
  const ku = Array.isArray(z.kandidat_upisi) ? z.kandidat_upisi : [];
  if (!ku.length) return {};
  const nr = z.candidate_no ?? null;
  return {
    kandidatur: {
      upisi: ku.map((u) => ({ nr: Number(u.nr), text: String(u.text) })),
      nr,
      ...(nr != null && z.candidate_auto ? { auto: true } : {}),
      offen: offen && nr == null,
    },
  };
}

// indeks odgovora traži se po imenu (canonical): dopune popisa (03b) mogu promijeniti redoslijed na kraju popisa
// offen (04a): kandidat se još smije izabrati (službena vožnja, dan igre još traje)
function ergAusZeilen(
  zeilen: Zeile[],
  richtung: "hin" | "rueck",
  fragen: Frage[],
  pruef?: Map<string, Pruefung[]>,
  offen = false
): Ergebnis[] {
  const n = fragen.length;
  const out: Ergebnis[] = [];
  for (const z of zeilen.filter((x) => x.direction === richtung)) {
    const f = fragen[z.position - 1];
    // 65-02a: po šifri, pa po izvornom nazivu (popis može biti preveden)
    const poKodu = z.antwort_kod && f ? f.antworten.findIndex((a) => a.k === z.antwort_kod) : -1;
    const poImenu = poKodu >= 0 ? poKodu : z.canonical && f ? f.antworten.findIndex((a) => ursprung(a) === z.canonical) : -1;
    out[z.position - 1] = {
      antwort: poImenu >= 0 ? poImenu : z.answer_index,
      fahrzeug: z.vehicle,
      km: Number(z.km),
      versuche: z.attempts ?? [],
      ...(z.raw_answer ? { eingabe: z.raw_answer } : {}),
      ...(z.answer_index != null ? { korrigiert: z.recognition !== "exakt" } : {}),
      ...(testmodus() ? { erkennung: z.recognition } : {}),
      ...(pruef?.get(`${richtung}${z.position}`)?.length ? { pruefung: pruef.get(`${richtung}${z.position}`) } : {}),
      ...kandidaturAus(z, offen),
      // Test 24. 11. 2026 (transparentnost): km pri dolasku, samo kad se preračunom promijenio
      ...(z.km_start != null && Math.round(Number(z.km_start)) !== Math.round(Number(z.km))
        ? { km_start: Number(z.km_start), fahrzeug_start: z.vehicle_start ?? null }
        : {}),
    };
  }
  for (let i = 0; i < n; i++) out[i] ??= { antwort: null, fahrzeug: null, km: 0, versuche: [] };
  return out;
}

// Dan zatvoren = nakon zadnje moguće vožnje (vožnja započeta prije ponoći smije se predati do 00:30 po zoni igre; 25. 12. 2026, prije 00:15) – isto game_date_open u bazi.
// 04b (puni popis tek nakon zatvaranja, nurEigene) ukinut u 67-01 (Kresimir 6. 12. 2026) – popis je otvoren odmah nakon vožnje.
const ABSCHLUSS_MIN = 30;
function zonenMinute(spiel: string): number {
  const p = new Intl.DateTimeFormat("en-GB", { timeZone: zone(spiel), hour: "2-digit", minute: "2-digit", hourCycle: "h23" }).formatToParts(
    new Date()
  );
  return Number(p.find((x) => x.type === "hour")?.value ?? 0) * 60 + Number(p.find((x) => x.type === "minute")?.value ?? 0);
}
function tagAbgeschlossen(datum: string, spiel: string): boolean {
  if (datum < gestern(spiel)) return true;
  return datum === gestern(spiel) && zonenMinute(spiel) >= ABSCHLUSS_MIN;
}

// deno-lint-ignore no-explicit-any
async function fahrtAntwort(t: TagDaten, j: any) {
  const { data: zeilen, error } = await admin
    .from("journey_answers")
    .select("direction, position, raw_answer, answer_index, recognition, vehicle, km, attempts, canonical, antwort_kod, kandidat_upisi, candidate_no, candidate_auto, km_start, vehicle_start")
    .eq("journey_id", j.id)
    .order("position");
  if (error) throw new Fehler(500, error.message);
  // 45-K7 (odluka Kresimira 29. 11. 2026): detalji odgovora čuvaju se 15 dana – završena starija vožnja bez redaka ima samo rezultat
  // (kalendar Fahrtenbucha i dalje pokazuje km; ovdje poruka umjesto praznih pitanja)
  if (!zeilen?.length && j.hin_completed_at && t.datum < gestern(t.spiel)) throw new Fehler(410, "details_abgelaufen");
  const pruef = await pruefungenLaden(j.id);
  const offen = !tagAbgeschlossen(t.datum, t.spiel) && !j.superseded_at; // 04a: kandidat do zatvaranja dana (00:30)
  const voll = tagAbgeschlossen(t.datum, t.spiel); // 45-P4: samo oznaka „endgueltig“
  const hk = hinKontext(t);
  const hinFertig = Date.parse(j.hin_completed_at);
  const hErg = ergAusZeilen(zeilen as Zeile[], "hin", hk.fragen, pruef, offen);
  // 67-01 / 67-03 (Kresimir 6. 12. 2026, 04b ukinut): puni popis priznatih odgovora odmah nakon vožnje, s udjelom igrača
  // po odgovoru (anteilLaden: od 20 vožnji pitanja, stanje sada; nakon zatvaranja dana konačno); 68-01: među igračima jezika vožnje
  const sprache = statSprache(t.spiel, typeof j.sprache === "string" && j.sprache ? j.sprache.slice(0, 2) : await spielSprache(t.spiel));
  const hFragen = await Promise.all(
    hk.fragen.map(async (f) => {
      const antworten = await Promise.all(
        f.antworten.map(async (a) => {
          if (!a) return a;
          const p = await anteilLaden(t.offerId, "hin", f.id, ursprung(a), sprache);
          return p == null ? a : { ...a, p };
        })
      );
      return { ...f, antworten };
    })
  );
  return {
    id: j.id,
    datum: t.datum,
    von: j.origin,
    nach: j.destination,
    status: j.status,
    hin_fertig: hinFertig,
    hin: { ende: j.hin_result, erg: hErg, fragen: hFragen },
    nachberechnet: j.recalculated_at ?? null, // 03b: vrijeme zadnjeg preračuna (obavijest u igri: 03d)
    hin_start: j.hin_result_start ? kurz(j.hin_result_start) : null, // Test 24. 11. 2026: rezultat pri dolasku
    endgueltig: voll, // dan zatvoren (45-P4: bez ponoćnog preračuna; mijenja se samo priznatim vlastitim odgovorom)
  };
}

// 74-04: postojeća vožnja uvijek s pitanjima svoje skupine (i kad je igrač u međuvremenu promijenio jezik)

async function eigeneFahrt(uid: string, t: TagDaten) {
  const { data, error } = await admin
    .from("journeys")
    .select("*, recalc_jobs(status)") // 106-06: čeka li vožnja preračun (bez zasebnog poziva claim_recalc_jobs)
    .eq("owner_id", uid)
    .eq("daily_offer_id", t.offerId)
    .is("superseded_at", null) // „nicht offiziell“ (nadjačane pri spajanju) se ne vraćaju
    .maybeSingle();
  if (error) throw new Fehler(500, error.message);
  return data;
}

// ---------- akcije ----------
// deno-lint-ignore no-explicit-any
async function aktionAntwort(b: any) {
  const t = await tagLadenVoll(b.datum, false, spielAus(b), uiAus(b));
  const k = hinKontext(t);
  const frage = k.fragen[Number(b.position) - 1];
  if (!frage) throw new Fehler(400, "frage_fehlt");
  // igra i baza moraju imati isti plan (inače: npm run data → npm run supabase:tage)
  if (typeof b.frage_id === "string" && b.frage_id !== frage.id) throw new Fehler(409, "fahrplan_veraltet");
  const eingabe = text(b.eingabe);
  if (!eingabe) return { typ: "nichts" };
  const name = (i: number) => frage.antworten[i].n;
  // pogodak: odgovor s rijetkošću (igra iz njega računa vozilo i km kao i lokalno)
  const richtung = "hin";
  const sprache = statSprache(t.spiel, sprachAus(b) ?? (await spielSprache(t.spiel))); // 68-01: isto kao journeys.sprache; 81-03: više jezika = „*“
  const treffer = async (idx: number, korrigiert: boolean, grund: string) => {
    const a = frage.antworten[idx];
    const anteil = await anteilLaden(t.offerId, richtung, frage.id, ursprung(a), sprache);
    return {
      typ: "treffer",
      idx,
      name: a.n,
      antwort: { n: a.n, a: [], s: a.s, ...(a.j ? { j: 1 } : {}) },
      fahrzeug: kmFuer(a, k.R, k.faktor).fahrzeug,
      korrigiert,
      ...(anteil != null ? { anteil } : {}),
      ...(testmodus() ? { grund } : {}),
    };
  };
  if (testmodus() && /^\d+$/.test(eingabe)) {
    const zahl = parseInt(eingabe, 10);
    if (zahl === 0) return { typ: "nichts", grund: "Test 0" };
    const idx = testAntwort(frage, zahl, k.faktor, k.R);
    if (idx != null) return await treffer(idx, false, `Test ${zahl}`);
  }
  const r = erkennen(eingabe, indexMitFalsch(frage));
  const grund = testmodus() ? { grund: r.grund } : {};
  if (r.typ === "treffer") return await treffer(r.idx, r.korrigiert, r.grund);
  if (r.typ === "vorschlag" && b.ja === true) return await treffer(r.idx, true, `ja:${r.grund}`); // 65-03a: kod
  if (r.typ === "vorschlag") return { typ: "vorschlag", idx: r.idx, name: name(r.idx), ...grund };
  if (r.typ === "mehrdeutig") return { typ: "mehrdeutig", idxs: r.idxs, namen: r.idxs.map(name), ...grund };
  return { typ: "nichts", ...grund };
}

// deno-lint-ignore no-explicit-any
async function aktionHin(uid: string, b: any) {
  if (typeof b.request_id !== "string" || !UUID.test(b.request_id)) throw new Fehler(400, "request_id_fehlt");
  const t = await tagLadenVoll(b.datum, false, spielAus(b), uiAus(b));
  const k = hinKontext(t);
  const eingaben = eingabenAus(b.antworten, k.fragen.length);
  const erg = k.fragen.map((f, i) => ergebnisAus(f, k.faktor, eingaben[i], k.R));
  const ende = endeBerechnen(summe(erg), { netz: k.NETZ, pfad: k.pfad, folge: k.folge, FM: k.FM, R: k.R, von: k.von, n: k.fragen.length });
  const { data, error } = await admin.rpc("complete_hin", {
    p_owner: uid,
    p: {
      request_id: b.request_id,
      igra: t.spiel, // 77-07: igra (baza: daily_offers.igra) – vožnja pamti igru, rutu, paket i jezik
      game_date: t.datum,
      origin: k.von,
      destination: k.nach,
      started_at: zeit(b.gestartet),
      calc_version: RECHEN_VERSION,
      rules_version: t.rulesVersion,
      sprache: sprachAus(b) ?? (await spielSprache(t.spiel)), // 65-04b1: jezik igrača (prijedlozi i pravila po jeziku)
      result: ende,
      answers: antwortZeilen(k.fragen, k.faktor, eingaben, k.R),
    },
  });
  if (error) throw new Fehler(409, error.message);
  return { status: data.status, fahrt: await fahrtAntwort(t, data.journey) };
}

// 06a (odluke Kresimira 20. 11. 2026): detalji vožnje danas i jučer besplatno; starije samo s pravom
// 06b: pravo = Abo, proba ili staro test-pravo fahrtenbuch_archive (public.recht(…, 'fahrtenbuch'))
// gestern(): definirano niže (04b) – po zoni igre (57-09)
async function archivPruefen(uid: string, datum: string, spiel: string) {
  if (datum >= gestern(spiel)) return;
  const { data, error } = await admin.rpc("recht", { p_user: uid, p_was: "fahrtenbuch" });
  if (error) throw new Fehler(500, error.message);
  if (data !== true) throw new Fehler(403, "archiv_abo");
}

// 06b: otkaz jednim klikom – igra otvara Paddleovu stranicu otkaza izravno (Kündigungsbutton)
async function aktionAboVerwalten(uid: string) {
  const { data, error } = await admin
    .from("entitlements")
    .select("external_customer_id, external_subscription_id, status, ends_at")
    .eq("user_id", uid)
    .eq("entitlement_key", "abo")
    .not("external_customer_id", "is", null)
    .order("updated_at", { ascending: false })
    .limit(1)
    .maybeSingle();
  if (error) throw new Fehler(500, error.message);
  if (!data) throw new Fehler(404, "kein_paddle_abo");
  return await portalLinks(data.external_customer_id, data.external_subscription_id);
}

// deno-lint-ignore no-explicit-any
async function aktionFahrt(uid: string, b: any) {
  if (typeof b?.datum === "string" && DATUM.test(b.datum)) await archivPruefen(uid, b.datum, spielAus(b));
  const osnovni = await tagLaden(b.datum, spielAus(b)); // 106-06: vožnja usporedno s ostatkom dana (dan je već u predmemoriji)
  let [t, j] = await Promise.all([tagLadenVoll(b.datum, false, spielAus(b), uiAus(b)), eigeneFahrt(uid, osnovni)]);
  if (j && ((j.recalc_jobs ?? []) as { status: string }[]).some((x) => x.status === "queued" || x.status === "running")) {
    // čeka li vlastita vožnja preračun? (03b) – greška ovdje ne smije spriječiti prikaz vožnje
    const r = await preracunObraditi(5, j.id).catch((e) => {
      console.error(e);
      return null;
    });
    if (r?.obradjeno) {
      t = await tagLadenVoll(b.datum, false, spielAus(b), uiAus(b));
      j = await eigeneFahrt(uid, t);
    }
  }
  return { fahrt: j ? await fahrtAntwort(t, j) : null };
}

// 04a: igrač za pitanje kandidira jedan nepriznati upis (pravila provjerava baza: kandidat_waehlen)
// deno-lint-ignore no-explicit-any
async function aktionKandidat(uid: string, b: any) {
  const richtung = "hin"; // Sprint 60: samo jedna vožnja dnevno
  const position = Number(b?.position);
  const nr = Number(b?.nr);
  if (!richtung || !Number.isInteger(position) || position < 1 || position > 30 || !Number.isInteger(nr) || nr < 0 || nr > 40) {
    throw new Fehler(400, "anfrage_ungueltig");
  }
  const t = await tagLadenVoll(b.datum, false, spielAus(b), uiAus(b));
  const j = await eigeneFahrt(uid, t);
  if (!j) throw new Fehler(404, "keine_fahrt");
  const { error } = await admin.rpc("kandidat_waehlen", {
    p_owner: uid,
    p_journey: j.id,
    p_direction: richtung,
    p_position: position,
    p_nr: nr,
  });
  if (error) throw new Fehler(409, error.message);
  // isti upis je možda već priznat (drugi igrač) → preračun odmah
  await preracunObraditi(5, j.id).catch((e) => console.error(e));
  const t2 = await tagLadenVoll(b.datum, false, spielAus(b), uiAus(b));
  const j2 = (await eigeneFahrt(uid, t2)) ?? j;
  return { fahrt: await fahrtAntwort(t2, j2) };
}

// 04c: Tagesstand – uživo usporedba s ostalima nakon vožnje (pragove provodi baza: tagesstand)
// deno-lint-ignore no-explicit-any
async function aktionTagesstand(uid: string, b: any) {
  const datum = typeof b?.datum === "string" && DATUM.test(b.datum) ? b.datum : null;
  if (!datum || datum > heute(spielAus(b))) throw new Fehler(400, "datum_ungueltig");
  const id = await angebotId(datum, spielAus(b));
  if (!id) throw new Fehler(404, "tag_fehlt");
  const { data: j, error } = await admin
    .from("journeys")
    .select("hin_result")
    .eq("owner_id", uid)
    .eq("daily_offer_id", id)
    .is("superseded_at", null)
    .maybeSingle();
  if (error) throw new Fehler(500, error.message);
  const zahl = (x: unknown) => (typeof x === "number" && Number.isFinite(x) && x >= 0 && x <= 300 ? x : null);
  const hin = j ? zahl(j.hin_result?.proz) : zahl(b.hin);
  const { data, error: e2 } = await admin.rpc("tagesstand", {
    p_offer: id,
    p_hin: hin,
    p_hin_radar: j ? !!j.hin_result?.radar : b.hin_radar === true,
    p_rueck: null,
    p_rueck_radar: false,
  });
  if (e2) throw new Fehler(500, e2.message);
  return { ...data, offiziell: !!j };
}

// ---------- preračun (Sprint 03b) ----------
type AntwortZeile = {
  direction: "hin" | "rueck";
  position: number;
  question_id: string;
  raw_answer: string;
  canonical: string | null;
  vehicle: string | null;
  attempts: { text: string; zeit?: string }[] | null;
  confirmed: boolean | null;
  kandidat_upisi: unknown[] | null; // 04a; null = redak prije 04a
  candidate_no: number | null;
};

// upis koji polje dobiva pri preračunu:
// polje koje je bilo pogođeno ostaje; inače (od 04a, odluka Kresimira 19. 11. 2026) samo izabrani kandidat
// (nr 0 = konačni upis, n = n-ti pokušaj); bez kandidata konačni upis. Redci prije 04a (kandidat_upisi = null):
// prvi pokušaj koji je sada priznat (odluka 18. 11. 2026). Ako se na tom mjestu sada nalazi drugo pitanje,
// polje je prazno.
function eingabeNeu(f: Frage, faktor: number, z: AntwortZeile | undefined, R: Regeln): Eingabe {
  if (!z || z.question_id !== f.id) return {};
  const versuche = (z.attempts ?? []).map((v) => ({ text: v.text, ...(v.zeit ? { zeit: v.zeit } : {}) }));
  const roh: Eingabe = { eingabe: z.raw_answer, ja: z.confirmed === true, versuche };
  if (z.canonical && auswerten(f, faktor, roh, R).idx != null) return roh;
  // 65-02a: upis na jeziku igrača (preračun radi nad izvornim popisom) – priznati odgovor ostaje priznat po izvornom nazivu
  if (z.canonical && f.antworten.some((a) => ursprung(a) === z.canonical)) return { ...roh, eingabe: z.canonical };
  if (z.kandidat_upisi != null) {
    if (z.candidate_no == null || z.candidate_no === 0) return roh;
    const v = z.attempts?.[z.candidate_no - 1];
    return v ? { eingabe: v.text, versuche } : roh;
  }
  for (const v of z.attempts ?? []) {
    const e: Eingabe = { eingabe: v.text, versuche };
    if (auswerten(f, faktor, e, R).idx != null) return e;
  }
  return roh;
}

// deno-lint-ignore no-explicit-any
const kurz = (x: any) =>
  x ? { km: x.km ?? null, km2: x.km2 ?? null, proz: x.proz ?? null, station: x.station ?? null, radar: !!x.radar, meister: !!x.meister } : null;
const gestern = (spiel = STANDARD) => new Date(Date.parse(`${heute(spiel)}T12:00:00Z`) - 86400000).toISOString().slice(0, 10);

async function jobPreskociti(jobId: number, razlog: string) {
  await admin.from("recalc_jobs").update({ status: "skipped", done_at: new Date().toISOString(), error: razlog }).eq("id", jobId);
}

async function voznjaPreracunati(jobId: number, journeyId: string): Promise<"done" | "skipped"> {
  const { data: j, error } = await admin.from("journeys").select("*, daily_offers(game_date, igra)").eq("id", journeyId).maybeSingle();
  if (error) throw new Error(error.message);
  if (!j) return (await jobPreskociti(jobId, "Fahrt fehlt"), "skipped");
  const angebot = Array.isArray(j.daily_offers) ? j.daily_offers[0] : j.daily_offers;
  const datum: string | undefined = angebot?.game_date;
  const spiel: string = angebot?.igra ?? STANDARD;
  if (j.superseded_at) return (await jobPreskociti(jobId, "nicht offiziell"), "skipped");
  if (!datum || datum < gestern(spiel)) return (await jobPreskociti(jobId, "Tag abgeschlossen (nur heute und gestern)"), "skipped");

  // 65-04b/65-03d: preračun na jeziku vožnje – alias priznat na tom jeziku vrijedi samo na prevedenom popisu, prepoznavanje modulom tog jezika
  const t = await tagLadenVoll(datum, true, spiel, j.sprache); // 81-03: jezik vožnje
  const { data: zeilen, error: e2 } = await admin
    .from("journey_answers")
    .select("direction, position, question_id, raw_answer, canonical, vehicle, attempts, confirmed, kandidat_upisi, candidate_no")
    .eq("journey_id", j.id);
  if (e2) throw new Error(e2.message);
  const zz = (zeilen ?? []) as AntwortZeile[];
  const finde = (r: "hin" | "rueck", p: number) => zz.find((z) => z.direction === r && z.position === p);

  const hk = hinKontext(t);
  const hEin = hk.fragen.map((f, i) => eingabeNeu(f, hk.faktor, finde("hin", i + 1), hk.R));
  const hinEnde = endeBerechnen(summe(hk.fragen.map((f, i) => ergebnisAus(f, hk.faktor, hEin[i], hk.R))), {
    netz: hk.NETZ,
    pfad: hk.pfad,
    folge: hk.folge,
    FM: hk.FM,
    R: hk.R,
    von: hk.von,
    n: hk.fragen.length,
  });
  // 75-03: eingabeNeu za prepoznavanje uzima izvorni naziv (canonical) – igračev upis (raw_answer) ostaje kakav je napisao, nikad izvorni (njemački) naziv
  const neu: (ReturnType<typeof antwortZeilen>[number] & { direction: "hin" | "rueck" })[] = antwortZeilen(hk.fragen, hk.faktor, hEin, hk.R).map((r) => {
    const z = finde("hin", r.position);
    const roh = z && z.canonical && r.raw_answer === z.canonical && z.raw_answer && z.raw_answer !== z.canonical ? z.raw_answer : null;
    return { ...r, ...(roh ? { raw_answer: roh, normalized: schluessel(roh, hk.fragen[r.position - 1]?.sprache) } : {}), direction: "hin" as const };
  });

  const potpis = (xs: { direction: string; position: number; canonical: string | null; vehicle: string | null }[]) =>
    xs.map((z) => `${z.direction}${z.position}:${z.canonical ?? ""}:${z.vehicle ?? ""}`).sort().join("|");
  const alt = { hin: kurz(j.hin_result) };
  const neuK = { hin: kurz(hinEnde) };
  const changed = JSON.stringify(alt) !== JSON.stringify(neuK) || potpis(zz) !== potpis(neu);

  const { error: e3 } = await admin.rpc("apply_recalc", {
    p_job: jobId,
    p: {
      changed,
      calc_version: RECHEN_VERSION,
      hin_result: hinEnde,
      rueck_result: null,
      answers: neu.map((r) => ({
        direction: r.direction,
        position: r.position,
        question_id: r.question_id,
        canonical: r.canonical,
        antwort_kod: r.antwort_kod,
        answer_index: r.answer_index,
        recognition: r.recognition,
        vehicle: r.vehicle,
        km: r.km,
      })),
      alt,
      neu: neuK,
    },
  });
  if (e3) throw new Error(e3.message);
  return "done";
}

// obradi red: sve (admin, kasnije ponoćni posao) ili samo jednu vožnju (igrač otvori igru)
async function preracunObraditi(limit: number, journeyId?: string) {
  const { data: jobs, error } = await admin.rpc("claim_recalc_jobs", { p_limit: limit, p_journey: journeyId ?? null });
  if (error) throw new Error(error.message);
  const gotovo = new Set<string>();
  let obradjeno = 0;
  let preskoceno = 0;
  let greske = 0;
  for (const job of (jobs ?? []) as { id: number; journey_id: string; tries: number }[]) {
    if (gotovo.has(job.journey_id)) {
      await admin.from("recalc_jobs").update({ status: "done", done_at: new Date().toISOString() }).eq("id", job.id);
      continue;
    }
    try {
      const r = await voznjaPreracunati(job.id, job.journey_id);
      gotovo.add(job.journey_id);
      if (r === "done") obradjeno++;
      else preskoceno++;
    } catch (e) {
      greske++;
      console.error("preracun", job.id, e);
      await admin
        .from("recalc_jobs")
        .update({ status: job.tries >= 5 ? "failed" : "queued", error: String(e instanceof Error ? e.message : e).slice(0, 500) })
        .eq("id", job.id);
    }
  }
  return { obradjeno, preskoceno, greske };
}

// ---------- automatski posao (Sprint 03e): pg_cron svaki sat u :05 → aktion cron ----------
// odluke Kresimira 18. 11. 2026: ponoćni preračun u 00:05 (Europe/Berlin). 78-01 (Kresimir 10. 12. 2026): e-poruka o odgovorima samo kad ih
// se nakupi (prag) i najviše jednom dnevno, od podešenog sata – prag i vrijeme u adminu (fahrschein_einstellungen, područje „betrieb“)
const MAIL_AN = "kontakt@wieweit.com";
const MAIL_VON = "noreply@mail.wieweit.com";
const ADMIN_URL = "https://admin.wieweit.com";

function gleich(a: string, b: string) {
  if (a.length !== b.length) return false;
  let x = 0;
  for (let i = 0; i < a.length; i++) x |= a.charCodeAt(i) ^ b.charCodeAt(i);
  return x === 0;
}

// sat po Europe/Berlin kao broj 0–23 (formatToParts: de-DE inače formatira „18 Uhr“)
const berlinStunde = () =>
  Number(
    new Intl.DateTimeFormat("en-GB", { timeZone: "Europe/Berlin", hour: "2-digit", hourCycle: "h23" })
      .formatToParts(new Date())
      .find((p) => p.type === "hour")?.value ?? NaN
  ) % 24;

async function angebotId(datum: string, spiel = STANDARD): Promise<number | null> {
  const { data, error } = await admin
    .from("daily_offers")
    .select("id, status")
    .eq("igra", spiel)
    .eq("game_date", datum)
    .maybeSingle();
  if (error) throw new Error(error.message);
  return data && data.status !== "draft" ? data.id : null;
}

// 06b: i igraču (podsjetnik pred kraj probe) – an/vonName
async function mailSenden(betreff: string, text: string, an = MAIL_AN, vonName = "Wie weit? Admin") {
  const key = Deno.env.get("SCW_SECRET_KEY");
  const projekt = Deno.env.get("SCW_PROJECT_ID");
  if (!key || !projekt) return "nicht konfiguriert (SCW_SECRET_KEY / SCW_PROJECT_ID)";
  const res = await fetch("https://api.scaleway.com/transactional-email/v1alpha1/regions/fr-par/emails", {
    method: "POST",
    headers: { "X-Auth-Token": key, "Content-Type": "application/json" },
    body: JSON.stringify({
      from: { email: MAIL_VON, name: vonName },
      to: [{ email: an }],
      subject: betreff,
      text,
      project_id: projekt,
    }),
  });
  if (!res.ok) throw new Error(`Scaleway ${res.status}: ${(await res.text()).slice(0, 300)}`);
  return "gesendet";
}

async function aktionCron(geheim: string) {
  const soll = Deno.env.get("WIEWEIT_CRON_SECRET") ?? "";
  if (!soll || !gleich(geheim, soll)) throw new Fehler(403, "kein_zugriff");
  const start = Date.now();
  const stunde = berlinStunde();
  const minF = Number(regeln().seltenheit_min_fahrten ?? 50);
  const k = Number(regeln().seltenheit_k ?? 100);
  // deno-lint-ignore no-explicit-any
  const bericht: Record<string, any> = { stunde };

  // 1. „Stand“ statistike za danas (ne boduje se); 2. jučer: konačna rijetkost JEDNOM (ponoć) → preračun tog dana (45-P1: naknadno
  // priznanje više ne preračunava cijeli dan). Sprint 10b: za svako izdanje igre koje ima dan.
  for (const spiel of Object.keys(IGRE?.d ?? {}).filter((s) => IGRE!.d[s].aktiv && IGRE!.geo.has(IGRE!.d[s].karta))) {
    const gDatum = gestern(spiel); // 57-09: „jučer“ po zoni igre (gb zaključuje sat kasnije)
    // deno-lint-ignore no-explicit-any
    const b: Record<string, any> = spiel === STANDARD ? bericht : (bericht[spiel] = {});
    const hId = await angebotId(heute(spiel), spiel);
    if (hId) {
      const { data, error } = await admin.rpc("stats_berechnen", { p_offer: hId, p_min: minF, p_k: k, p_final: false });
      b.heute = error ? error.message : data;
    }
    const gId = await angebotId(gDatum, spiel);
    // 45-P1 (odluka Kresimira 29. 11. 2026): konačna rijetkost JEDNOM (u ponoć; ako posao tada ne uspije, prvi sljedeći sat).
    // Kad je dan konačan, više se ne slaže iznova i nikad se ne preračunava cijeli dan: odluka moderacije stavlja u red samo
    // vožnje s tim odgovorom (recalc_enqueue), a brojač odgovora pomiče apply_recalc.
    const { data: gSum } = gId ? await admin.from("daily_summary").select("final").eq("daily_offer_id", gId).maybeSingle() : { data: null };
    if (gId && gSum?.final) b.gestern = "final";
    else if (gId) {
      const { data, error } = await admin.rpc("stats_berechnen", { p_offer: gId, p_min: minF, p_k: k, p_final: true });
      if (error) b.gestern = error.message;
      else {
        b.gestern = data;
        STATS_CACHE.delete(gId);
        // 45-P4: bez ponoćnog preračuna svih vožnji dana (rezultat ostaje kakav je bio) – statistika dana se samo zaključuje za prikaz
        if (SELTENHEIT_AUS_SPIELERN && data?.changed) {
          const { data: n } = await admin.rpc("recalc_tag", { p_offer: gId, p_reason: `seltenheit:${spiel === STANDARD ? "" : spiel + ":"}${gDatum}:${new Date().toISOString().slice(0, 13)}` });
          b.preracun_dan = n;
        }
      }
    }
    if (spiel !== STANDARD && !Object.keys(b).length) delete bericht[spiel];
  }
  // 3. red za preračun – dok ima vremena (ostatak: sljedeći sat ili kad igrač otvori igru)
  let obradjeno = 0;
  let greske = 0;
  while (Date.now() - start < 100000) {
    const r = await preracunObraditi(40);
    obradjeno += r.obradjeno + r.preskoceno;
    greske += r.greske;
    if (r.obradjeno + r.preskoceno + r.greske === 0 || r.greske > 0) break;
  }
  bericht.preracun = { obradjeno, greske };

  // 4. e-poruka za moderaciju: od podešenog sata, ako je otvorenih odgovora ≥ prag, jednom dnevno (cron_log) – s brojem po igri
  const { data: post } = await admin.from("fahrschein_einstellungen").select("schluessel, wert").in("schluessel", ["mail_antworten_schwelle", "mail_antworten_zeit"]);
  const pw = Object.fromEntries((post ?? []).map((x: { schluessel: string; wert: string }) => [x.schluessel, x.wert]));
  const schwelle = Number(pw.mail_antworten_schwelle ?? 20);
  const abStunde = Number(String(pw.mail_antworten_zeit ?? "09:00").split(":")[0]);
  if (schwelle > 0 && stunde >= abStunde) {
    const { data: proIgra } = await admin.rpc("antworten_offen_pro_igra");
    const po = (proIgra ?? {}) as Record<string, number>;
    const count = Object.values(po).reduce((s, n) => s + n, 0);
    if (count >= schwelle) {
      const kljuc = `mail:${heute()}`;
      const { error: dup } = await admin.from("cron_log").insert({ key: kljuc, data: { offen: count, po_igri: po } });
      if (!dup) {
        const zeilen = Object.entries(po).map(([ig, n]) => `  ${ig}: ${n}`).join("\n");
        try {
          bericht.mail = await mailSenden(
            `Wie weit? – ${count} ${count === 1 ? "Antwort" : "Antworten"} zu prüfen`,
            `Hallo Kresimir,\n\nim Admin warten ${count} ${count === 1 ? "Antwort" : "Antworten"} auf deine Entscheidung:\n${zeilen}\n\n${ADMIN_URL}\n\n– Wie weit? (automatische Nachricht, höchstens einmal am Tag ab ${schwelle} offenen Antworten)`
          );
        } catch (e) {
          bericht.mail = String(e instanceof Error ? e.message : e);
          await admin.from("cron_log").delete().eq("key", kljuc); // sljedeći pokušaj smije poslati
        }
      } else bericht.mail = "schon gesendet";
    } else bericht.mail = `${count} offen (< ${schwelle})`;
  }
  // 5. (06b) e-poruka pred kraj probe – UKLONJENO u Sprintu 37-05 (odluka Kresimira 26. 11. 2026): e-pošta samo za kod za prijavu
  console.log("cron", JSON.stringify(bericht));
  return bericht;
}

// deno-lint-ignore no-explicit-any
async function aktionPreracun(uid: string, aal: string | null, b: any) {
  await adminPruefen(uid, aal);
  const limit = Math.max(1, Math.min(100, Number(b.limit) || 50));
  return await preracunObraditi(limit);
}

// 77-05/07 (Kresimir 10. 12. 2026): ruta nema datum – karta + start + kraj + kolodvori, šifra HR-R00042 (baza: rute; šifre dodjeljuje
// rute_einfuegen). Generator: lib/trassen.ts (rutenErzeugen) – razmak polazišta i cilja po redoslijedu ruta (miješanje, ne kontrola).
// Dan dobiva rutu kroz raspored (baza: admin_raspored_anwenden / admin_raspored_tag). Radnja se upisuje u dnevnik admina.
const KARTA_RE = /^(?:[A-Z]{2}|IR-[A-Z0-9-]+|KO-[A-Z]{2})$/; // 87-05: Interrail karta = šifra regije (IR-DACH); 87-14a: kontinent (KO-EU)
const LAND_RE = /^[A-Z]{2}$/;
// 87-05: države karte (IR karta → države dijelova regije, inače sama karta) – baza karta_laender
async function kartaLaender(karta: string): Promise<string[]> {
  if (LAND_RE.test(karta)) return [karta];
  const { data, error } = await admin.rpc("karta_laender", { p_karta: karta });
  if (error) throw new Fehler(500, error.message);
  return ((data ?? []) as string[]).filter((x) => LAND_RE.test(x));
}
// deno-lint-ignore no-explicit-any
async function netzKarte(b: any) {
  const karta = typeof b.karta === "string" && KARTA_RE.test(b.karta) ? b.karta : null;
  if (!karta) throw new Fehler(400, "karta_ungueltig");
  const [kt, o, k, r] = await Promise.all([
    admin.from("karte").select("trasse").eq("kod", karta).maybeSingle(),
    admin.from("netz_orte").select("id, typ, lat, lon, endpunkt").eq("karta", karta).eq("aktiv", true).range(0, 9999),
    admin.from("netz_kanten").select("a, b, km").eq("karta", karta).range(0, 99999),
    admin.from("rute").select("kod, von, ziel").eq("karta", karta).order("kod").range(0, 99999),
  ]);
  for (const x of [kt, o, k, r]) if (x.error) throw new Fehler(500, x.error.message);
  if (!kt.data) throw new Fehler(404, "karta_fehlt");
  if (!o.data?.length || !k.data?.length) throw new Fehler(409, "netz_fehlt");
  return {
    karta,
    regeln: kt.data.trasse as TrassenRegeln,
    orte: o.data as NetzOrt[],
    kanten: (k.data as { a: string; b: string; km: number | string }[]).map((x) => ({ ...x, km: Number(x.km) })) as NetzKante[],
    bisher: (r.data ?? []) as { kod: string; von: string; ziel: string }[],
  };
}
async function rutenSpeichern(karta: string, neu: { von: string; ziel: string; trasse: { ueber: string[]; km: number; ids: string[] } }[], quelle: string) {
  const { data, error } = await admin.rpc("rute_einfuegen", {
    p_karta: karta,
    p_rute: neu.map((x) => ({ von: x.von, ziel: x.ziel, ids: x.trasse.ids, ueber: x.trasse.ueber, km: x.trasse.km })),
    p_quelle: quelle,
  });
  if (error) throw new Fehler(500, error.message);
  return (data ?? []) as string[];
}

// rute { karta, od, dana, pregazi } → 95-01 (Kresimir 17. 12. 2026): jedna nova ruta po datumu u plan karte (rute_plan) i na dan svih igara
// karte; datumi s vožnjama nikad, bez pregazi ni datumi koji već imaju rutu (baza: rute_plan_datumi / rute_plan_upisati). Pitanja se ne diraju.
// 96-13b: karta = plan; plan zemlje koja vozi na karti IR lige (MT → IR-APEN, baza plan_mapa) – rute na mreži IR karte, posebne za zemlju
// deno-lint-ignore no-explicit-any
async function aktionRuten(uid: string, aal: string | null, b: any) {
  await adminPruefen(uid, aal);
  if (typeof b.od !== "string" || !DATUM.test(b.od)) throw new Fehler(400, "datum_fehlt");
  const dana = Math.max(1, Math.min(60, Math.floor(Number(b.dana) || 0)));
  const plan = typeof b.karta === "string" && KARTA_RE.test(b.karta) ? b.karta : null;
  if (!plan) throw new Fehler(400, "karta_ungueltig");
  const d = await admin.rpc("rute_plan_datumi", { p_karta: plan, p_od: b.od, p_dana: dana, p_pregazi: b.pregazi === true });
  if (d.error) throw new Fehler(500, d.error.message);
  const datumi = (d.data ?? []) as string[];
  if (!datumi.length) return { neu: 0, kodovi: [], datumi: 0 };
  // 108-05 (Kresimir 27. 12. 2026): najprije rute plana koje još nemaju datum (niz bez datuma), generator samo za ostatak
  const s = await admin.rpc("rute_slobodne", { p_plan: plan, p_n: datumi.length });
  if (s.error) throw new Fehler(500, s.error.message);
  const slobodne = (s.data ?? []) as string[];
  const g = slobodne.length < datumi.length ? await planRuten(plan, datumi.length - slobodne.length) : { kodovi: [] as string[], domaci: undefined };
  const kodovi = [...slobodne, ...g.kodovi];
  const u = await admin.rpc("rute_plan_upisati", { p_karta: plan, p_datumi: datumi.slice(0, kodovi.length), p_rute: kodovi });
  if (u.error) throw new Fehler(500, u.error.message);
  await admin.from("admin_protokoll").insert({
    admin_id: uid, aktion: "rute_erzeugt", ziel: plan,
    daten: {
      neu: g.kodovi.length, iz_niza: slobodne.length, od: datumi[0], do: datumi[kodovi.length - 1], pregazi: b.pregazi === true, status: u.data,
      ...(g.domaci === undefined ? {} : { domaci: g.domaci }),
    },
  });
  return { neu: kodovi.length, kodovi, datumi: kodovi.length };
}

// nove rute generatora za plan (karta, ili zemlja koja vozi na karti IR lige): mreža karte plana, spremanje; domaci = koliko ih ima
// kolodvor zemlje među prva tri (samo plan ≠ karta)
async function planRuten(plan: string, anzahl: number) {
  const m = await admin.rpc("plan_mapa", { p_plan: plan });
  if (m.error) throw new Fehler(500, m.error.message);
  const mapa = (m.data as string | null) ?? plan;
  const n = await netzKarte({ karta: mapa });
  // 17. 12. 2026 (Kresimir): mala zemlja na tuđoj karti (plan ≠ karta) – rute po mogućnosti s kolodvorom te zemlje među prva tri (lib/trassen.ts)
  let domaci: string[] | undefined;
  if (mapa !== plan) {
    const o = await admin.from("netz_orte").select("id").eq("karta", mapa).eq("aktiv", true).like("land", `${plan}-%`).range(0, 9999);
    if (o.error) throw new Fehler(500, o.error.message);
    domaci = (o.data ?? []).map((x: { id: string }) => x.id);
  }
  let neu;
  try {
    neu = rutenErzeugen({ orte: n.orte, kanten: n.kanten, regeln: n.regeln, bisher: n.bisher, anzahl, karta: n.karta, domaci });
  } catch {
    throw new Fehler(409, "regeln_zu_streng"); // 57-11: pravila rute (karta) prestroga za ovu mrežu
  }
  const kodovi = await rutenSpeichern(n.karta, neu, "generator");
  return { kodovi, domaci: domaci ? neu.filter((r) => r.trasse.ids.slice(0, 3).some((id) => domaci!.includes(id))).length : undefined };
}

// rute_niz { karta, broj } → 108-05 (Kresimir 27. 12. 2026): nove rute bez datuma u niz plana (rute.plan + rute.nr, baza rute_niz_upisati).
// Datum dobivaju tek u rasporedu („rute“ uzima najprije slobodne rute niza). Raspored i pitanja se ne diraju.
// deno-lint-ignore no-explicit-any
async function aktionRutenNiz(uid: string, aal: string | null, b: any) {
  await adminPruefen(uid, aal);
  const broj = Math.max(1, Math.min(20, Math.floor(Number(b.broj) || 0)));
  const plan = typeof b.karta === "string" && KARTA_RE.test(b.karta) ? b.karta : null;
  if (!plan) throw new Fehler(400, "karta_ungueltig");
  const g = await planRuten(plan, broj);
  const u = await admin.rpc("rute_niz_upisati", { p_plan: plan, p_rute: g.kodovi });
  if (u.error) throw new Fehler(500, u.error.message);
  await admin.from("admin_protokoll").insert({
    admin_id: uid, aktion: "rute_niz", ziel: plan,
    daten: { neu: g.kodovi.length, von: g.kodovi[0], bis: g.kodovi[g.kodovi.length - 1], ...(g.domaci === undefined ? {} : { domaci: g.domaci }) },
  });
  return { neu: g.kodovi.length, kodovi: g.kodovi };
}

// ruta_neu { karta, von?, ziel?, seed?, speichern } – ručna ruta iz admina (prozor s kartom): speichern = false → prijedlog; true → nova ruta
// deno-lint-ignore no-explicit-any
async function aktionRutaNeu(uid: string, aal: string | null, b: any) {
  await adminPruefen(uid, aal);
  const id = (x: unknown) => (typeof x === "string" && /^[a-z0-9_-]{1,60}$/.test(x) ? x : undefined);
  const n = await netzKarte(b);
  let neu;
  try {
    [neu] = rutenErzeugen({
      orte: n.orte, kanten: n.kanten, regeln: n.regeln, bisher: n.bisher, anzahl: 1, karta: n.karta,
      wunschVon: id(b.von), wunschZiel: id(b.ziel), seed: typeof b.seed === "string" ? b.seed.slice(0, 20) : undefined,
    });
  } catch (e) {
    throw new Fehler(409, e instanceof Error && e.message === "luft" ? "luft_kurz" : "keine_strecke");
  }
  if (b.speichern !== true) return { vorschau: neu };
  const [kod] = await rutenSpeichern(n.karta, [neu], "rucno");
  await admin.from("admin_protokoll").insert({ admin_id: uid, aktion: "ruta_neu", ziel: n.karta, daten: { kod, strecke: neu.von + ">" + neu.ziel, km: neu.trasse.km } });
  return { gespeichert: true, kod, ruta: neu };
}

// 79-01: orte_kandidaten { land } → kandidati za kolodvore nove karte (GeoNames; izbor i veze slaže admin, upis admin_netz_uvoz)
// deno-lint-ignore no-explicit-any
async function aktionOrteKandidaten(uid: string, aal: string | null, b: any) {
  await adminPruefen(uid, aal);
  const land = typeof b.land === "string" && KARTA_RE.test(b.land) ? b.land : null;
  if (!land) throw new Fehler(400, "land_ungueltig");
  const laender = await kartaLaender(land); // 87-05: IR karta – kandidati svih država regije (admin ih reže obrisom)
  try {
    const orte = (await Promise.all(laender.map((l) => orteKandidaten(l)))).flat().sort((a, b) => b.einwohner - a.einwohner);
    return { land, orte };
  } catch (e) {
    throw new Fehler(502, `geonames: ${e instanceof Error ? e.message : String(e)}`);
  }
}

// 92-07: generator razlikovnih riječi – jedan dio (N pitanja) po pozivu (CPU Edge funkcije), upis samo promijenjenih redaka bez kurz_rucno
const ZG_RE = /^[a-z]{2}-[A-Z0-9]{2,8}$/; // i znamenke (IR izvor pl-V4)
const SPR_RE = /^[a-z]{2,3}$/;
// deno-lint-ignore no-explicit-any
async function aktionRazlikovne(uid: string, aal: string | null, b: any) {
  await adminPruefen(uid, aal);
  const zielgruppe = typeof b.zielgruppe === "string" && ZG_RE.test(b.zielgruppe) ? b.zielgruppe : null;
  const sprache = typeof b.sprache === "string" && SPR_RE.test(b.sprache) ? b.sprache : null;
  if (!zielgruppe || !sprache) throw new Fehler(400, "anfrage_ungueltig");
  const od = typeof b.od === "string" ? b.od.slice(0, 80) : "";
  const limit = Number.isInteger(b.limit) ? Math.min(Math.max(b.limit, 1), 200) : 40;
  // modul prepoznavanja = jezik sučelja tog jezika sadržaja (kao u igri: chi → it, brp → pt)
  const jz = await admin.from("jezici").select("ui_sprache").eq("kod", sprache).maybeSingle();
  if (jz.error) throw new Fehler(500, jz.error.message);
  const modul = String(jz.data?.ui_sprache ?? sprache).slice(0, 2);
  const q = await admin.rpc("admin_kurz_quelle", { p_zielgruppe: zielgruppe, p_sprache: sprache, p_od: od, p_limit: limit });
  if (q.error) throw new Fehler(500, q.error.message);
  const { fragen, weiter, kraj } = q.data as { fragen: { q: string; a: { e: string; c: string; n: string; a: string[]; h: boolean }[] }[]; weiter: string | null; kraj: boolean };
  const daten: { e: string; c: string; r: string[] }[] = [];
  let antworten = 0;
  for (const f of fragen) {
    const frage = { id: f.q, frage: "", grenzen: "", typ: "", bereich: "", sprache: modul, antworten: f.a.map((x) => ({ n: x.n, a: x.a, s: 0 })) } as Frage;
    const R = razlikovneRijeci(frage);
    f.a.forEach((x, i) => {
      antworten++;
      if (!x.h) daten.push({ e: x.e, c: x.c, r: R.get(i) ?? [] });
    });
  }
  let geaendert = 0;
  for (let i = 0; i < daten.length; i += 2000) {
    const u = await admin.rpc("admin_kurz_setzen", { p_zielgruppe: zielgruppe, p_sprache: sprache, p_daten: daten.slice(i, i + 2000) });
    if (u.error) throw new Fehler(500, u.error.message);
    geaendert += Number(u.data ?? 0);
  }
  if (kraj) await admin.from("admin_protokoll").insert({ admin_id: uid, aktion: "razlikovne", ziel: `${zielgruppe}:${sprache}`, daten: {} });
  return { fragen: fragen.length, antworten, geaendert, weiter: weiter ?? od, kraj };
}

// 78-00f (Kresimir 10. 12. 2026: sadržaj bez builda; O-2): „Objavi mrežu“ – geometrija karte iz obrisa i mreže u bazi (lib/karta.ts, isto kao
// dosadašnji build) → karta_geometrie (igra, Worker) i spiel_felder (bodovi, Erfolgi). Bez builda i deploya.
// deno-lint-ignore no-explicit-any
async function aktionKartaObjavi(uid: string, aal: string | null, b: any) {
  await adminPruefen(uid, aal);
  const karta = typeof b.karta === "string" && KARTA_RE.test(b.karta) ? b.karta : null;
  if (!karta) throw new Fehler(400, "karta_ungueltig");
  const laender = await kartaLaender(karta); // 87-05: IR karta – manja mjesta svih država regije
  const [kt, o, k, kl, h] = await Promise.all([
    admin.from("karte").select("obris").eq("kod", karta).maybeSingle(),
    admin.from("netz_orte").select("id, name, typ, lat, lon").eq("karta", karta).eq("aktiv", true).order("reihenfolge").range(0, 9999),
    admin.from("netz_kanten").select("a, b, km").eq("karta", karta).range(0, 99999),
    admin.from("mjesta_klein").select("name, land, einwohner, lat, lon").in("land", laender).range(0, 99999),
    admin.rpc("karta_netz_hash", { p_karta: karta }),
  ]);
  for (const r of [kt, o, k, kl, h]) if (r.error) throw new Fehler(500, r.error.message);
  if (!kt.data) throw new Fehler(404, "karta_fehlt");
  if (!kt.data.obris) throw new Fehler(409, "obris_fehlt");
  const orte = (o.data ?? []) as { id: string; name: string; typ: string; lat: number; lon: number }[];
  if (!orte.length) throw new Fehler(409, "netz_fehlt");
  const aktiv = new Set(orte.map((x) => x.id));
  const kanten = ((k.data ?? []) as { a: string; b: string; km: number | string }[])
    .filter((x) => aktiv.has(x.a) && aktiv.has(x.b))
    .map((x) => [x.a, x.b, Number(x.km)] as [string, string, number]);
  const klein: Klein[] = ((kl.data ?? []) as { name: string; land: string; einwohner: number; lat: number; lon: number }[])
    .map((x) => ({ n: x.name, c: x.land, p: x.einwohner, lat: x.lat, lon: x.lon }));
  const g = kartaGeometrie({ obris: kt.data.obris as Obris, orte: orte.map((x) => ({ ...x, lat: Number(x.lat), lon: Number(x.lon) })), kanten, klein, land: laender });
  const { error: e1 } = await admin.from("karta_geometrie").upsert({
    karta, netz: g.netz, felder: g.felder, flaeche_km2: g.flaeche_km2, klein: g.klein, netz_hash: h.data as string, objavljeno: new Date().toISOString(),
  });
  if (e1) throw new Fehler(500, e1.message);
  const { error: e2 } = await admin.from("spiel_felder").delete().eq("karta", karta);
  if (e2) throw new Fehler(500, e2.message);
  const { error: e3 } = await admin.from("spiel_felder").insert(g.felder.map((f) => ({ karta, id: f.id, km2: f.a, bl: f.bl })));
  if (e3) throw new Fehler(500, e3.message);
  await admin.from("admin_protokoll").insert({ admin_id: uid, aktion: "karta_objavljena", ziel: karta, daten: { polja: g.felder.length, km2: g.flaeche_km2, klein: g.klein.length } });
  return { polja: g.felder.length, flaeche_km2: g.flaeche_km2, summe_km2: g.summe_km2, klein: g.klein.length, kanten: kanten.length };
}

// Spajanje: igrač dokazuje da posjeduje stari anonimni identitet njegovim (osvježenim) tokenom.
// deno-lint-ignore no-explicit-any
async function aktionZusammenfuehren(uid: string, b: any) {
  const alt = typeof b.alt_token === "string" ? b.alt_token : "";
  if (!alt) throw new Fehler(400, "alt_token_fehlt");
  const { data, error } = await admin.auth.getClaims(alt);
  const claims = data?.claims as { sub?: string; is_anonymous?: boolean } | undefined;
  if (error || typeof claims?.sub !== "string") throw new Fehler(401, "alte_sitzung");
  if (claims.is_anonymous !== true) throw new Fehler(403, "nur_anonym");
  if (claims.sub === uid) return { verschoben: 0, nicht_offiziell: 0 };
  // 06a: prava pristupa (Fahrtenbuch) idu s vožnjama na novi račun – prije spajanja (stari profil se može obrisati)
  const { error: e1 } = await admin.rpc("entitlements_merge", { p_alt: claims.sub, p_neu: uid });
  if (e1) throw new Fehler(500, e1.message);
  // Sprint 13: članstva i vlasništvo liga idu na račun (gost je mogao ući preko pozivnice)
  const { error: e3 } = await admin.rpc("ligen_merge", { p_alt: claims.sub, p_neu: uid });
  if (e3 && !/ligen_merge/.test(e3.message)) throw new Fehler(500, e3.message); // bez migracije 13: preskoči
  const { data: r, error: e2 } = await admin.rpc("merge_accounts", { p_alt: claims.sub, p_neu: uid });
  if (e2) throw new Fehler(500, e2.message);
  // 45-P2: Erfolge i Bahnpunkte računa JEDNOM iznova – vožnje, dueli i lige gosta su upravo prešli na njega (okidači to više ne rade)
  const { error: e4 } = await admin.rpc("fortschritt_sicher", { p_user: uid });
  if (e4) console.error("fortschritt_sicher", e4.message);
  return r;
}

// ---------- spajanje dvaju pravih računa (26. 12. 2026, plan izdanja C5b) ----------
// Igrač je prijavljen na jedan račun (JWT poziva) i upravo je prijavom dokazao drugi (anderes_token) – npr. Apple sa skrivenom
// adresom i račun na pravu adresu. „bleibt“ kaže koji ostaje: „ich“ = račun poziva, „anderes“ = račun iz anderes_token
// (igra uvijek ostavlja račun s kojeg je igrač krenuo). Sve seli baza (konto_merge, jedna transakcija), zatim se drugi račun briše.
// Ponovljen poziv nakon prekida je bezopasan: što je već preseljeno ostaje, briše se ono što je ostalo.
// deno-lint-ignore no-explicit-any
async function aktionKontenVerbinden(uid: string, b: any) {
  const token = typeof b.anderes_token === "string" ? b.anderes_token : "";
  if (!token) throw new Fehler(400, "alt_token_fehlt");
  const { data, error } = await admin.auth.getClaims(token);
  const claims = data?.claims as { sub?: string; is_anonymous?: boolean } | undefined;
  if (error || typeof claims?.sub !== "string") throw new Fehler(401, "alte_sitzung");
  if (claims.is_anonymous === true) throw new Fehler(403, "nur_konten"); // gost ide putem „zusammenfuehren“
  if (claims.sub === uid) return { verschoben: 0, nicht_offiziell: 0 };
  const bleibt = b.bleibt === "anderes" ? claims.sub : uid;
  const weg = bleibt === uid ? claims.sub : uid;
  const { data: r, error: e1 } = await admin.rpc("konto_merge", { p_weg: weg, p_bleibt: bleibt });
  if (e1) {
    // baza javlja „konto:<kod>“: zwei_abos (pretplata ili obitelj na oba računa), nur_konten, admin, fehlt
    const m = /^konto:([a-z_]+)$/.exec(e1.message);
    if (m) throw new Fehler(409, m[1] === "zwei_abos" ? "zwei_abos" : "konten_nicht_moeglich");
    throw new Fehler(500, e1.message);
  }
  // račun koji odlazi: Google / Apple su već preseljeni, ostatak (sesije, e-pošta kao način prijave, profil) nestaje s njim
  const { error: e2 } = await admin.auth.admin.deleteUser(weg);
  if (e2) throw new Fehler(500, e2.message);
  // adresa: prava umjesto skrivene Appleove (ili ona na koju se igrač prijavljivao kodom) – slobodna je tek nakon brisanja
  const email = (r as { email?: string | null } | null)?.email;
  if (email) {
    const { error: e3 } = await admin.auth.admin.updateUserById(bleibt, { email, email_confirm: true });
    if (e3) console.error("konten_verbinden email", e3.message);
  }
  // Erfolge i Bahnpunkte jednom iznova, kao kod gosta (45-P2)
  const { error: e4 } = await admin.rpc("fortschritt_sicher", { p_user: bleibt });
  if (e4) console.error("fortschritt_sicher", e4.message);
  const erg = r as { verschoben?: number; nicht_offiziell?: number } | null;
  return { verschoben: erg?.verschoben ?? 0, nicht_offiziell: erg?.nicht_offiziell ?? 0 };
}

// ---------- Fahrgast (02e, odluke Kresimira 18. 11. 2026) ----------
const PROFIL_FELDER = "fahrgast_nr, spitzname, heimat_station, heimat_ort, heimat_region";

// mijenja samo poslana polja; null/"" vraća polje na zadano (Fahrgast-broj, Zuhause)
// deno-lint-ignore no-explicit-any
async function aktionProfil(uid: string, b: any) {
  // deno-lint-ignore no-explicit-any
  const neu: Record<string, any> = {};
  try {
    if ("spitzname" in b) neu.spitzname = await spitznamePruefen(admin, b.spitzname);
    if ("heimat_station" in b) {
      const st = b.heimat_station == null || b.heimat_station === "" ? null : text(b.heimat_station, 60);
      if (st && !(await istStation(st))) throw new Error("bahnhof_unbekannt");
      neu.heimat_station = st;
    }
    if ("heimat_ort" in b || "heimat_region" in b) {
      const o = await ortPruefen(admin, b.heimat_ort, b.heimat_region);
      neu.heimat_ort = o.ort;
      neu.heimat_region = o.region;
    }
  } catch (e) {
    throw new Fehler(400, e instanceof Error ? e.message : String(e), (e as { werte?: Record<string, string | number> }).werte);
  }
  if (Object.keys(neu).length) {
    neu.updated_at = new Date().toISOString();
    const { error } = await admin.from("profiles").update(neu).eq("id", uid);
    if (error) {
      if (error.code === "23505") throw new Fehler(409, "spitzname_vergeben");
      throw new Fehler(500, error.message);
    }
  }
  const { data, error } = await admin.from("profiles").select(PROFIL_FELDER).eq("id", uid).maybeSingle();
  if (error) throw new Fehler(500, error.message);
  if (!data) throw new Fehler(404, "profil_fehlt");
  return data;
}

// Test 24. 11. 2026 (odluka Kresimira): samo u Testmodusu – današnje vožnje prijavljenog igrača (sve lige) i današnji bodovi
async function aktionHeuteLoeschen(uid: string) {
  if (!testmodus()) throw new Fehler(403, "nur_testmodus");
  const { data, error } = await admin.rpc("test_heute_loeschen", { p_user: uid });
  if (error) throw new Fehler(500, error.message);
  return { geloescht: (data as number) ?? 0 };
}

// brisanje: auth.users → profiles → journeys → journey_answers / journey_events (kaskadno)
async function aktionKontoLoeschen(uid: string) {
  // 06b: laufendes, nicht gekündigtes Abo → najprije otkazati (inače bi Paddle naplaćivao račun koji više ne postoji)
  const { data: abo, error: e0 } = await admin
    .from("entitlements")
    .select("cancel_at")
    .eq("user_id", uid)
    .eq("entitlement_key", "abo")
    .eq("source", "abo")
    .in("status", ["active", "grace"])
    .gt("ends_at", new Date().toISOString());
  if (e0) throw new Fehler(500, e0.message);
  if (abo?.some((a) => !a.cancel_at)) throw new Fehler(409, "abo_laeuft");
  // 105-09 (uvjeti, točka 7): i otkazana pretplata – dok plaćeno razdoblje traje, račun briše samo admin (uz povrat)
  if (abo?.some((a) => Date.parse(a.cancel_at) > Date.now())) throw new Fehler(409, "abo_bezahlt");
  const { error } = await admin.auth.admin.deleteUser(uid);
  if (error) throw new Fehler(500, error.message);
  return { geloescht: true };
}

// 106-06: podaci za svaki zahtjev – verzija (na hladnoj instanci usporedno), pravila, igre i karta zajedno
async function osnovaLaden(spiel: unknown): Promise<void> {
  const v = verzijeLaden();
  if (VERZIJE) await v;
  // karta je dio šifre igre (IG001-K-DE-L-de) – mreža kreće odmah; greška se javlja tek kad je radnja stvarno treba (tagLaden)
  const karta = typeof spiel === "string" ? /^IG\d{3}-K-(.+)-L-[a-z]{2,3}$/.exec(spiel)?.[1] : null;
  if (karta) void geoLaden(karta).catch(() => {});
  await Promise.all([regelnLaden(), igrenLaden()]); // 64-01a, 77-07
}
const START_INSTANZ = Date.now();
let zahtjeva = 0;

Deno.serve(async (req) => {
  if (req.method === "OPTIONS") return new Response("ok", { headers: CORS });
  if (req.method !== "POST") return json({ code: "nur_post", fehler: "nur_post" }, 405);
  const poc = Date.now();
  const kalt = zahtjeva++ === 0;
  let osnova = 0;
  let akcija = "";
  try {
    // automatski posao (pg_cron): tajni ključ u zaglavlju umjesto igračevog JWT-a
    const cron = req.headers.get("x-wieweit-cron");
    if (cron !== null) {
      await osnovaLaden(null);
      return json(await aktionCron(cron));
    }
    // deno-lint-ignore no-explicit-any
    const b: any = await req.json().catch(() => {
      throw new Fehler(400, "anfrage_ungueltig");
    });
    akcija = String(b?.aktion ?? "").slice(0, 30);
    // 106-06: igrač (token, tester) i osnovni podaci zajedno
    const [{ uid, aal, tester }] = await Promise.all([nutzer(req).then(async (n) => ({ ...n, tester: await istTester(n.uid) })), osnovaLaden(b?.igra ?? b?.spiel)]);
    osnova = Date.now() - poc;
    return await testCtx.run(tester, async () => {
    switch (b?.aktion) {
      case "antwort":
        return json(await aktionAntwort(b));
      case "hin":
        return json(await aktionHin(uid, b));
      case "fahrt":
        return json(await aktionFahrt(uid, b));
      case "zusammenfuehren":
        return json(await aktionZusammenfuehren(uid, b));
      case "konten_verbinden":
        return json(await aktionKontenVerbinden(uid, b));
      case "profil":
        return json(await aktionProfil(uid, b));
      case "konto_loeschen":
        return json(await aktionKontoLoeschen(uid));
      case "heute_loeschen":
        return json(await aktionHeuteLoeschen(uid));
      case "kandidat":
        return json(await aktionKandidat(uid, b));
      case "tagesstand":
        return json(await aktionTagesstand(uid, b));
      case "preracun":
        return json(await aktionPreracun(uid, aal, b));
      case "rute":
        return json(await aktionRuten(uid, aal, b));
      case "rute_niz":
        return json(await aktionRutenNiz(uid, aal, b));
      case "ruta_neu":
        return json(await aktionRutaNeu(uid, aal, b));
      case "heimat_laden": {
        await adminPruefen(uid, aal);
        const land = typeof b.land === "string" && LAND_RE.test(b.land) ? b.land : null;
        if (!land) throw new Fehler(400, "land_ungueltig");
        // 81-10: quelle „plz“ (poštanski brojevi) ili „orte“ (opći popis naselja); greške heimat_* kao kod (admin pokazuje tekst)
        const quelle = b.quelle === "orte" ? "orte" : "plz";
        try {
          const r = await heimatLaden(admin, land, quelle);
          await admin.from("admin_protokoll").insert({ admin_id: uid, aktion: "heimat_laden", ziel: land, daten: { ...r, quelle } });
          return json(r);
        } catch (e) {
          const m = e instanceof Error ? e.message : String(e);
          throw /^heimat_[a-z_]+$/.test(m) ? new Fehler(502, m, { land }) : new Fehler(502, "heimat_fehler", { land, text: m.slice(0, 200) });
        }
      }
      case "orte_kandidaten":
        return json(await aktionOrteKandidaten(uid, aal, b));
      case "karta_objavi":
        return json(await aktionKartaObjavi(uid, aal, b));
      case "razlikovne":
        return json(await aktionRazlikovne(uid, aal, b));
      case "testdaten":
        await adminPruefen(uid, aal);
        // 61-06: kod testnih podataka admin vidi pravi tekst greške (korak + poruka baze) umjesto „serverfehler“
        try {
          await geoLaden(IGRE?.d[spielAus(b)]?.karta ?? "");
          return json(await testdatenSchritt(admin, uid, b, { spielDaten, heute, fehler: (s, c) => new Fehler(s, c) }));
        } catch (e) {
          if (e instanceof Fehler) throw e;
          throw new Fehler(500, `testdaten ${String(b.schritt)}: ${e instanceof Error ? e.message : String(e)}`);
        }
      case "abo_verwalten":
        return json(await aktionAboVerwalten(uid));
      default:
        throw new Fehler(400, "aktion_unbekannt");
    }
    });
  } catch (e) {
    if (e instanceof Fehler || e instanceof PaddleFehler) return fehlerJson(e);
    console.error(e);
    return json({ code: "serverfehler", fehler: "serverfehler" }, 500);
  } finally {
    // 106-06, korak 0: trajanje u zapisu funkcije – hladna instanca i spori pozivi; bez podataka o igraču
    const ms = Date.now() - poc;
    if (kalt || ms > 800) console.log(JSON.stringify({ mjerenje: "fahrt", akcija, kalt, ms, osnova, radnja: ms - osnova, instanca_ms: poc - START_INSTANZ }));
  }
});
