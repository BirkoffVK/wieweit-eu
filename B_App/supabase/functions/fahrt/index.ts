// Edge Function „fahrt“ (Sprint 02b): prepoznavanje odgovora i službena vožnja na serveru.
// Popisi odgovora ostaju u bazi (daily_offer_content); preglednik šalje samo što je igrač upisao.
// Logika je ista kao u igri: _shared/lib/ je kopija web/lib/ (npm run supabase:sync).
//
// POST /functions/v1/fahrt, Authorization: Bearer <JWT igrača> (i anonimni), tijelo { aktion, … }:
//   antwort  { datum, richtung: hin|rueck, von, nach, position, frage_id?, eingabe, ja?, hin_ende? }
//            → prepoznavanje, ništa se ne sprema; pogodak vraća i sam odgovor { n, s, j } (igra ga upiše u svoj popis)
//   hin      { datum, von, nach, request_id, gestartet, antworten[] }                 → službena Hinfahrt (atomski)
//   rueck    { datum, request_id, gestartet, antworten[] }                            → Rückfahrt uz vlastitu službenu Hinfahrt
//   fahrt    { datum }                                                                → vlastita službena vožnja dana ili null
//   zusammenfuehren { alt_token }  → vožnje starog anonimnog identiteta prelaze na prijavljeni račun (merge_accounts)
//   profil   { spitzname?, heimat_station?, heimat_ort?, heimat_region? } → Fahrgast spremi (02e); vraća profil
//   konto_loeschen {}                → briše korisnika i sve njegove vožnje (DSGVO); igra zatim kreće anonimno
//   preracun { limit? }              → (Sprint 03b) obradi red za preračun; samo admin (admins + prijava s TOTP, aal2)
//   cron {}                          → (Sprint 03e) samo pg_cron, zaglavlje x-wieweit-cron = WIEWEIT_CRON_SECRET:
//                                      statistika i konačna rijetkost, preračun, e-poruka za moderaciju
// antworten[i] = { eingabe: string|null, ja?: boolean (prihvaćen „Meinst du?“),
//                  versuche?: (string | { text, zeit? })[], zeit?: ISO }
//
// Sprint 03b (odluke Kresimira 18. 11. 2026): odluke moderatora (answer_reviews/answer_rules) dopunjuju popise dana
// (tagLadenVoll): heute/dauerhaft = novi odgovor (tijekom dana rijetkost kao Flugzeug), alias = dodatni zapis postojećeg.
// Preračun: polje koje je bilo pogođeno ostaje; prazno polje dobiva prvi priznati pokušaj po vremenu.
// Igrač koji otvori igru (aktion fahrt) odmah dobiva preračun svoje vožnje ako čeka u redu.
import { createClient } from "npm:@supabase/supabase-js@2";
import { SPIELDATEN } from "../_shared/spieldaten.ts";
import { ortPruefen, spitznamePruefen } from "../_shared/fahrgast.ts";
import type { Ergebnis, Feld, Frage, Netz, Regeln, Tag } from "../_shared/lib/typen.ts";
import { erkennen, indexBauen, normalisieren } from "../_shared/lib/erkennen.ts";
import { feldFolge, feldMap } from "../_shared/lib/felder.ts";
import {
  RECHEN_VERSION,
  hinEndeBerechnen,
  hinFragen,
  hinPfad,
  hinSetAus,
  kmFuer,
  rueckEndeBerechnen,
  rueckFenster,
  rueckFragen,
  rueckPfadAus,
  summe,
  testAntwort,
  zonenDatum,
  type Ende,
} from "../_shared/lib/fahrt.ts";

const R = SPIELDATEN.regeln as unknown as Regeln;
const NETZ = SPIELDATEN.netz as unknown as Netz;
const FM = feldMap(SPIELDATEN.felder as unknown as Feld[]);
// razvoj: brojevi kao odgovori (km vozila) i Rückfahrt bez čekanja – `npx supabase secrets set WIEWEIT_TESTMODUS=1`
const TESTMODUS = Deno.env.get("WIEWEIT_TESTMODUS") === "1";
const RUECK_DAUER_MAX_MS = 45 * 60000; // Rückfahrt pokrenuta do 23:30 smije završiti najkasnije 45 min poslije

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

class Fehler extends Error {
  constructor(public status: number, msg: string) {
    super(msg);
  }
}

const json = (body: unknown, status = 200) =>
  new Response(JSON.stringify(body), { status, headers: { ...CORS, "Content-Type": "application/json" } });

const heute = () => zonenDatum(Date.now());
const DATUM = /^\d{4}-\d{2}-\d{2}$/;
const UUID = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i;
const text = (x: unknown, max = 120) => (typeof x === "string" ? x.trim().slice(0, max) : "");
const zeit = (x: unknown) => (typeof x === "string" && !Number.isNaN(Date.parse(x)) ? new Date(x).toISOString() : null);

// ---------- igrač ----------
async function nutzer(req: Request): Promise<{ uid: string; aal: string | null }> {
  const token = (req.headers.get("Authorization") ?? "").replace(/^Bearer\s+/i, "");
  if (!token) throw new Fehler(401, "Nicht angemeldet");
  const { data, error } = await admin.auth.getClaims(token);
  const sub = data?.claims?.sub;
  if (error || typeof sub !== "string") throw new Fehler(401, "Sitzung ungültig");
  const aal = (data?.claims as { aal?: unknown } | undefined)?.aal;
  return { uid: sub, aal: typeof aal === "string" ? aal : null };
}

// admin = upisan u admins i prijavljen s drugim faktorom (isto pravilo kao public.is_admin u bazi)
async function adminPruefen(uid: string, aal: string | null) {
  if (aal !== "aal2") throw new Fehler(403, "Nur für Admin (mit zweitem Faktor)");
  const { data, error } = await admin.from("admins").select("user_id").eq("user_id", uid).maybeSingle();
  if (error) throw new Fehler(500, error.message);
  if (!data) throw new Fehler(403, "Nur für Admin");
}

// ---------- dan (kratka predmemorija u funkciji) ----------
type TagVoll = Tag & { routenfragen: Record<string, Frage> };
type TagDaten = { offerId: number; datum: string; rulesVersion: string; tag: TagVoll };
const CACHE = new Map<string, { t: number; d: TagDaten }>();

async function tagLaden(datum: unknown): Promise<TagDaten> {
  if (typeof datum !== "string" || !DATUM.test(datum)) throw new Fehler(400, "Datum fehlt");
  if (datum > heute()) throw new Fehler(404, "Dieser Tag ist noch nicht freigegeben");
  const c = CACHE.get(datum);
  if (c && Date.now() - c.t < 5 * 60000) return c.d;
  const { data, error } = await admin
    .from("daily_offers")
    .select("id, game_date, status, rules_version, daily_offer_content(full_day)")
    .eq("country", "de")
    .eq("game_date", datum)
    .maybeSingle();
  if (error) throw new Fehler(500, error.message);
  if (!data || data.status === "draft") throw new Fehler(404, "Für diesen Tag gibt es keinen Fahrplan");
  const inhalt = Array.isArray(data.daily_offer_content) ? data.daily_offer_content[0] : data.daily_offer_content;
  if (!inhalt?.full_day) throw new Fehler(500, "Tagesinhalt fehlt");
  const d: TagDaten = { offerId: data.id, datum, rulesVersion: data.rules_version, tag: inhalt.full_day as TagVoll };
  CACHE.set(datum, { t: Date.now(), d });
  return d;
}

// ---------- odluke moderatora → dopuna popisa dana (Sprint 03b) ----------
type Extra = { qid: string; neu: boolean; upis: string; name: string };
const EXTRA_CACHE = new Map<number, { t: number; d: Extra[] }>();
// novi odgovor tijekom dana vrijedi kao vrlo rijedak (Flugzeug); konačnu rijetkost računa ponoćni posao (03e)
const SELTEN_NEU = R.fahrzeuge.find((f) => f.id === "flugzeug")?.ab_seltenheit ?? 0.9;

async function extrasLaden(offerId: number, frisch = false): Promise<Extra[]> {
  const c = EXTRA_CACHE.get(offerId);
  if (!frisch && c && Date.now() - c.t < 60000) return c.d;
  const [regeln, tag] = await Promise.all([
    admin
      .from("answer_rules")
      .select("id, question_id, normalized, kind, display, canonical")
      .in("kind", ["dauerhaft", "alias"])
      .order("id"),
    admin
      .from("answer_reviews")
      .select("id, question_id, normalized, status, sample, canonical")
      .eq("daily_offer_id", offerId)
      .in("status", ["heute", "dauerhaft", "alias"])
      .order("id"),
  ]);
  if (regeln.error) throw new Fehler(500, regeln.error.message);
  if (tag.error) throw new Fehler(500, tag.error.message);
  const d: Extra[] = [];
  const schon = new Set<string>();
  for (const r of regeln.data ?? []) {
    schon.add(`${r.question_id}|${r.normalized}`);
    d.push({ qid: r.question_id, neu: r.kind === "dauerhaft", upis: r.display, name: r.canonical });
  }
  for (const r of tag.data ?? []) {
    if (schon.has(`${r.question_id}|${r.normalized}`)) continue;
    d.push({ qid: r.question_id, neu: r.status !== "alias", upis: r.sample, name: r.canonical });
  }
  EXTRA_CACHE.set(offerId, { t: Date.now(), d });
  return d;
}

// kopija pitanja s dopunama; novi odgovori idu na kraj popisa (postojeći indeksi ostaju isti)
function frageMitExtras(f: Frage, ex: Extra[]): Frage {
  const antworten = f.antworten.map((a) => ({ ...a, a: [...a.a] }));
  for (const e of ex) {
    const ziel = normalisieren(e.name);
    const vorhanden = antworten.find((a) => normalisieren(a.n) === ziel);
    if (vorhanden) {
      if (!vorhanden.a.includes(e.upis)) vorhanden.a.push(e.upis);
    } else {
      antworten.push({ n: e.name, a: e.upis !== e.name ? [e.upis] : [], s: SELTEN_NEU });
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
  const routenfragen: Record<string, Frage> = {};
  for (const [k, q] of Object.entries(t.tag.routenfragen ?? {})) routenfragen[k] = f(q);
  return { ...t, tag: { ...t.tag, hin: t.tag.hin.map(f), rueck: t.tag.rueck.map(f), routenfragen } };
}

// dan zatvoren (jučer i ranije): boduje se konačnom rijetkošću iz odgovora igrača (odluka Kresimira 17. 11. 2026)
async function tagLadenVoll(datum: unknown, frisch = false): Promise<TagDaten> {
  const t = await tagLaden(datum);
  const [ex, st] = await Promise.all([extrasLaden(t.offerId, frisch), t.datum < heute() ? statsLaden(t.offerId, frisch) : null]);
  return tagMitExtras(t, ex, st);
}

// ---------- kontekst vožnje (put, faktor, pitanja, polja) ----------
function hinKontext(t: TagDaten, von: unknown, nach: unknown) {
  const st = t.tag.stationen;
  if (typeof von !== "string" || typeof nach !== "string" || !st.includes(von) || !st.includes(nach) || von === nach)
    throw new Fehler(400, "Von/Nach gehören nicht zum Tagesdreieck");
  const pfad = hinPfad(NETZ, t.tag, von, nach);
  return {
    von,
    nach,
    pfad,
    faktor: pfad[pfad.length - 1].km / R.ziel_km,
    fragen: hinFragen(t.tag, pfad, t.tag.routenfragen),
    folge: feldFolge(NETZ, pfad),
  };
}

type HinEnde = Pick<Ende, "radar" | "station" | "km" | "ids">;
function rueckKontext(t: TagDaten, von: unknown, nach: unknown, hinEnde: HinEnde | null) {
  const h = hinKontext(t, von, nach);
  const rPfad = rueckPfadAus(NETZ, h.pfad, h.von, hinEnde);
  if (!rPfad || !hinEnde) throw new Fehler(409, "Heute gibt es keine Rückfahrt");
  return {
    h,
    rPfad,
    hinEnde,
    faktor: rPfad[rPfad.length - 1].km / R.ziel_km,
    fragen: rueckFragen(t.tag, rPfad, h.pfad, t.tag.routenfragen),
    folge: feldFolge(NETZ, rPfad),
    hinSet: hinSetAus(hinEnde, h.von),
  };
}

const hinEndeAus = (x: unknown): HinEnde | null => {
  const e = x as HinEnde | null;
  if (!e || typeof e.station !== "string" || typeof e.km !== "number" || !Array.isArray(e.ids)) return null;
  return { station: e.station, km: e.km, ids: e.ids.filter((i) => typeof i === "string"), radar: !!e.radar };
};

// ---------- prepoznavanje jednog odgovora (isto kao Spiel.tsx: senden / vorschlagAntwort) ----------
type Eingabe = { eingabe?: unknown; ja?: unknown; versuche?: unknown; zeit?: unknown };

function auswerten(frage: Frage, faktor: number, e: Eingabe): { idx: number | null; erkennung: string; korrigiert: boolean } {
  const t = text(e?.eingabe);
  if (!t) return { idx: null, erkennung: "keine Antwort", korrigiert: false };
  if (TESTMODUS && /^\d+$/.test(t)) {
    const zahl = parseInt(t, 10);
    if (zahl === 0) return { idx: null, erkennung: "Test 0", korrigiert: false };
    const idx = testAntwort(frage, zahl, faktor, R);
    if (idx != null) return { idx, erkennung: `Test ${zahl}`, korrigiert: false };
  }
  const r = erkennen(t, indexBauen(frage));
  if (r.typ === "treffer") return { idx: r.idx, erkennung: r.grund, korrigiert: r.korrigiert };
  if (r.typ === "vorschlag" && e?.ja === true) return { idx: r.idx, erkennung: `Meinst du – ja (${r.grund})`, korrigiert: true };
  return { idx: null, erkennung: r.grund, korrigiert: false };
}

// krivi pokušaji: stari klijent šalje tekstove, novi { text, zeit }; norm i zeit trebaju redu za pregled (03a)
type VersuchZeile = { text: string; grund: string; norm: string; zeit?: string };
function versucheAus(x: unknown): VersuchZeile[] {
  return (Array.isArray(x) ? x : [])
    .slice(0, 40)
    .map((v) => {
      const o: { text?: unknown; zeit?: unknown } = v && typeof v === "object" ? (v as { text?: unknown; zeit?: unknown }) : { text: v };
      const t = text(o.text);
      const z = zeit(o.zeit);
      return t ? { text: t, grund: "nicht auf der Liste", norm: normalisieren(t), ...(z ? { zeit: z } : {}) } : null;
    })
    .filter((v): v is VersuchZeile => v != null);
}

function ergebnisAus(frage: Frage, faktor: number, e: Eingabe): Ergebnis {
  const a = auswerten(frage, faktor, e);
  const { fahrzeug, km } = kmFuer(a.idx == null ? null : frage.antworten[a.idx], R, faktor);
  const versuche = versucheAus(e?.versuche);
  const eingabe = text(e?.eingabe);
  return {
    antwort: a.idx,
    fahrzeug,
    km,
    versuche,
    ...(eingabe ? { eingabe } : {}),
    ...(a.idx != null ? { korrigiert: a.korrigiert } : {}),
    ...(TESTMODUS ? { erkennung: a.erkennung } : {}),
  };
}

// redci za journey_answers
function antwortZeilen(fragen: Frage[], faktor: number, eingaben: Eingabe[]) {
  return fragen.map((f, i) => {
    const e = eingaben[i] ?? {};
    const a = auswerten(f, faktor, e);
    const erg = ergebnisAus(f, faktor, e);
    const roh = text(e.eingabe);
    return {
      position: i + 1,
      question_id: f.id,
      raw_answer: roh,
      normalized: normalisieren(roh),
      canonical: a.idx == null ? null : f.antworten[a.idx].n,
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
  if (!Array.isArray(x) || x.length !== n) throw new Fehler(400, `Es werden genau ${n} Antworten erwartet`);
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

// indeks odgovora traži se po imenu (canonical): dopune popisa (03b) mogu promijeniti redoslijed na kraju popisa
function ergAusZeilen(zeilen: Zeile[], richtung: "hin" | "rueck", fragen: Frage[], pruef?: Map<string, Pruefung[]>): Ergebnis[] {
  const n = fragen.length;
  const out: Ergebnis[] = [];
  for (const z of zeilen.filter((x) => x.direction === richtung)) {
    const f = fragen[z.position - 1];
    const poImenu = z.canonical && f ? f.antworten.findIndex((a) => a.n === z.canonical) : -1;
    out[z.position - 1] = {
      antwort: poImenu >= 0 ? poImenu : z.answer_index,
      fahrzeug: z.vehicle,
      km: Number(z.km),
      versuche: z.attempts ?? [],
      ...(z.raw_answer ? { eingabe: z.raw_answer } : {}),
      ...(z.answer_index != null ? { korrigiert: z.recognition !== "exakt" } : {}),
      ...(TESTMODUS ? { erkennung: z.recognition } : {}),
      ...(pruef?.get(`${richtung}${z.position}`)?.length ? { pruefung: pruef.get(`${richtung}${z.position}`) } : {}),
    };
  }
  for (let i = 0; i < n; i++) out[i] ??= { antwort: null, fahrzeug: null, km: 0, versuche: [] };
  return out;
}

// deno-lint-ignore no-explicit-any
async function fahrtAntwort(t: TagDaten, j: any) {
  const { data: zeilen, error } = await admin
    .from("journey_answers")
    .select("direction, position, raw_answer, answer_index, recognition, vehicle, km, attempts, canonical")
    .eq("journey_id", j.id)
    .order("position");
  if (error) throw new Fehler(500, error.message);
  const pruef = await pruefungenLaden(j.id);
  const hk = hinKontext(t, j.origin, j.destination);
  const hinFertig = Date.parse(j.hin_completed_at);
  let rueck = null;
  if (j.rueck_result) {
    const rk = rueckKontext(t, j.origin, j.destination, hinEndeAus(j.hin_result));
    rueck = { ende: j.rueck_result, erg: ergAusZeilen(zeilen as Zeile[], "rueck", rk.fragen, pruef), fragen: rk.fragen };
  }
  return {
    id: j.id,
    datum: t.datum,
    von: j.origin,
    nach: j.destination,
    status: j.status,
    hin_fertig: hinFertig,
    rueck_fenster: TESTMODUS ? { ab: 0, bis: null } : rueckFenster(hinFertig, R),
    hin: { ende: j.hin_result, erg: ergAusZeilen(zeilen as Zeile[], "hin", hk.fragen, pruef), fragen: hk.fragen },
    rueck,
    nachberechnet: j.recalculated_at ?? null, // 03b: vrijeme zadnjeg preračuna (obavijest u igri: 03d)
  };
}

async function eigeneFahrt(uid: string, t: TagDaten) {
  const { data, error } = await admin
    .from("journeys")
    .select("*")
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
  const t = await tagLadenVoll(b.datum);
  const k = b.richtung === "rueck" ? rueckKontext(t, b.von, b.nach, hinEndeAus(b.hin_ende)) : hinKontext(t, b.von, b.nach);
  const frage = k.fragen[Number(b.position) - 1];
  if (!frage) throw new Fehler(400, "Frage gibt es nicht");
  // igra i baza moraju imati isti plan (inače: npm run data → npm run supabase:tage)
  if (typeof b.frage_id === "string" && b.frage_id !== frage.id) throw new Fehler(409, "Der Fahrplan im Spiel ist veraltet – bitte neu laden");
  const eingabe = text(b.eingabe);
  if (!eingabe) return { typ: "nichts" };
  const name = (i: number) => frage.antworten[i].n;
  // pogodak: odgovor s rijetkošću (igra iz njega računa vozilo i km kao i lokalno)
  const treffer = (idx: number, korrigiert: boolean, grund: string) => {
    const a = frage.antworten[idx];
    return {
      typ: "treffer",
      idx,
      name: a.n,
      antwort: { n: a.n, a: [], s: a.s, ...(a.j ? { j: 1 } : {}) },
      fahrzeug: kmFuer(a, R, k.faktor).fahrzeug,
      korrigiert,
      ...(TESTMODUS ? { grund } : {}),
    };
  };
  if (TESTMODUS && /^\d+$/.test(eingabe)) {
    const zahl = parseInt(eingabe, 10);
    if (zahl === 0) return { typ: "nichts", grund: "Test 0" };
    const idx = testAntwort(frage, zahl, k.faktor, R);
    if (idx != null) return treffer(idx, false, `Test ${zahl}`);
  }
  const r = erkennen(eingabe, indexBauen(frage));
  const grund = TESTMODUS ? { grund: r.grund } : {};
  if (r.typ === "treffer") return treffer(r.idx, r.korrigiert, r.grund);
  if (r.typ === "vorschlag" && b.ja === true) return treffer(r.idx, true, `Meinst du – ja (${r.grund})`);
  if (r.typ === "vorschlag") return { typ: "vorschlag", idx: r.idx, name: name(r.idx), ...grund };
  if (r.typ === "mehrdeutig") return { typ: "mehrdeutig", idxs: r.idxs, namen: r.idxs.map(name), ...grund };
  return { typ: "nichts", ...grund };
}

// deno-lint-ignore no-explicit-any
async function aktionHin(uid: string, b: any) {
  if (typeof b.request_id !== "string" || !UUID.test(b.request_id)) throw new Fehler(400, "request_id fehlt");
  const t = await tagLadenVoll(b.datum);
  const k = hinKontext(t, b.von, b.nach);
  const eingaben = eingabenAus(b.antworten, k.fragen.length);
  const erg = k.fragen.map((f, i) => ergebnisAus(f, k.faktor, eingaben[i]));
  const ende = hinEndeBerechnen(summe(erg), { netz: NETZ, pfad: k.pfad, folge: k.folge, FM, R, von: k.von });
  const { data, error } = await admin.rpc("complete_hin", {
    p_owner: uid,
    p: {
      request_id: b.request_id,
      game_date: t.datum,
      origin: k.von,
      destination: k.nach,
      started_at: zeit(b.gestartet),
      calc_version: RECHEN_VERSION,
      rules_version: t.rulesVersion,
      result: ende,
      answers: antwortZeilen(k.fragen, k.faktor, eingaben),
    },
  });
  if (error) throw new Fehler(409, error.message);
  return { status: data.status, fahrt: await fahrtAntwort(t, data.journey) };
}

// deno-lint-ignore no-explicit-any
async function aktionRueck(uid: string, b: any) {
  if (typeof b.request_id !== "string" || !UUID.test(b.request_id)) throw new Fehler(400, "request_id fehlt");
  const t = await tagLadenVoll(b.datum);
  const j = await eigeneFahrt(uid, t);
  if (!j) throw new Fehler(409, "Keine offizielle Hinfahrt für diesen Tag");
  if (j.rueck_request_id === b.request_id) return { status: "repeat", fahrt: await fahrtAntwort(t, j) };
  if (j.status !== "hin_completed") return { status: "already_completed", fahrt: await fahrtAntwort(t, j) };

  const jetzt = Date.now();
  const gestartet = zeit(b.gestartet) ? Date.parse(zeit(b.gestartet)!) : jetzt;
  if (!TESTMODUS) {
    const f = rueckFenster(Date.parse(j.hin_completed_at), R);
    if (jetzt < f.ab || gestartet < f.ab - 60000) throw new Fehler(409, "Die Rückfahrt ist noch gesperrt");
    if (gestartet > f.bis || jetzt > f.bis + RUECK_DAUER_MAX_MS) throw new Fehler(409, "Die Rückfahrt ist heute nicht mehr möglich");
  }
  const k = rueckKontext(t, j.origin, j.destination, hinEndeAus(j.hin_result));
  const eingaben = eingabenAus(b.antworten, k.fragen.length);
  const erg = k.fragen.map((f, i) => ergebnisAus(f, k.faktor, eingaben[i]));
  const ende = rueckEndeBerechnen(summe(erg), {
    netz: NETZ,
    rPfad: k.rPfad,
    rFolge: k.folge,
    FM,
    R,
    von: k.h.von,
    hinEnde: k.hinEnde,
    hinSet: k.hinSet,
  });
  const start = new Date(Math.max(gestartet, Date.parse(j.hin_completed_at))).toISOString();
  const { data, error } = await admin.rpc("complete_rueck", {
    p_owner: uid,
    p: {
      request_id: b.request_id,
      game_date: t.datum,
      started_at: start,
      rules_version: t.rulesVersion,
      result: ende,
      answers: antwortZeilen(k.fragen, k.faktor, eingaben),
    },
  });
  if (error) throw new Fehler(409, error.message);
  return { status: data.status, fahrt: await fahrtAntwort(t, data.journey) };
}

// deno-lint-ignore no-explicit-any
async function aktionFahrt(uid: string, b: any) {
  let t = await tagLadenVoll(b.datum);
  let j = await eigeneFahrt(uid, t);
  if (j) {
    // čeka li vlastita vožnja preračun? (03b) – greška ovdje ne smije spriječiti prikaz vožnje
    const r = await preracunObraditi(5, j.id).catch((e) => {
      console.error(e);
      return null;
    });
    if (r?.obradjeno) {
      t = await tagLadenVoll(b.datum);
      j = await eigeneFahrt(uid, t);
    }
  }
  return { fahrt: j ? await fahrtAntwort(t, j) : null };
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
};

// upis koji polje dobiva pri preračunu (odluka Kresimira 18. 11. 2026):
// polje koje je bilo pogođeno ostaje; inače prvi pokušaj koji je sada priznat (pokušaji su spremljeni redom upisa),
// na kraju konačni upis. Ako se na tom mjestu sada nalazi drugo pitanje (druga Rückfahrt trasa), polje je prazno.
function eingabeNeu(f: Frage, faktor: number, z: AntwortZeile | undefined): Eingabe {
  if (!z || z.question_id !== f.id) return {};
  const versuche = (z.attempts ?? []).map((v) => ({ text: v.text, ...(v.zeit ? { zeit: v.zeit } : {}) }));
  const roh: Eingabe = { eingabe: z.raw_answer, ja: z.confirmed === true, versuche };
  if (z.canonical && auswerten(f, faktor, roh).idx != null) return roh;
  for (const v of z.attempts ?? []) {
    const e: Eingabe = { eingabe: v.text, versuche };
    if (auswerten(f, faktor, e).idx != null) return e;
  }
  return roh;
}

// deno-lint-ignore no-explicit-any
const kurz = (x: any) =>
  x ? { km: x.km ?? null, km2: x.km2 ?? null, proz: x.proz ?? null, station: x.station ?? null, radar: !!x.radar, meister: !!x.meister } : null;
const gestern = () => new Date(Date.parse(`${heute()}T12:00:00Z`) - 86400000).toISOString().slice(0, 10);

async function jobPreskociti(jobId: number, razlog: string) {
  await admin.from("recalc_jobs").update({ status: "skipped", done_at: new Date().toISOString(), error: razlog }).eq("id", jobId);
}

async function voznjaPreracunati(jobId: number, journeyId: string): Promise<"done" | "skipped"> {
  const { data: j, error } = await admin.from("journeys").select("*, daily_offers(game_date)").eq("id", journeyId).maybeSingle();
  if (error) throw new Error(error.message);
  if (!j) return (await jobPreskociti(jobId, "Fahrt fehlt"), "skipped");
  const datum: string | undefined = (Array.isArray(j.daily_offers) ? j.daily_offers[0] : j.daily_offers)?.game_date;
  if (j.superseded_at) return (await jobPreskociti(jobId, "nicht offiziell"), "skipped");
  if (!datum || datum < gestern()) return (await jobPreskociti(jobId, "Tag abgeschlossen (nur heute und gestern)"), "skipped");

  const t = await tagLadenVoll(datum, true);
  const { data: zeilen, error: e2 } = await admin
    .from("journey_answers")
    .select("direction, position, question_id, raw_answer, canonical, vehicle, attempts, confirmed")
    .eq("journey_id", j.id);
  if (e2) throw new Error(e2.message);
  const zz = (zeilen ?? []) as AntwortZeile[];
  const finde = (r: "hin" | "rueck", p: number) => zz.find((z) => z.direction === r && z.position === p);

  const hk = hinKontext(t, j.origin, j.destination);
  const hEin = hk.fragen.map((f, i) => eingabeNeu(f, hk.faktor, finde("hin", i + 1)));
  const hinEnde = hinEndeBerechnen(summe(hk.fragen.map((f, i) => ergebnisAus(f, hk.faktor, hEin[i]))), {
    netz: NETZ,
    pfad: hk.pfad,
    folge: hk.folge,
    FM,
    R,
    von: hk.von,
  });
  const neu: (ReturnType<typeof antwortZeilen>[number] & { direction: "hin" | "rueck" })[] = antwortZeilen(hk.fragen, hk.faktor, hEin).map(
    (r) => ({ ...r, direction: "hin" as const })
  );

  // deno-lint-ignore no-explicit-any
  let rueckEnde: any = null;
  if (j.rueck_result) {
    try {
      const rk = rueckKontext(t, j.origin, j.destination, hinEndeAus(hinEnde));
      const rEin = rk.fragen.map((f, i) => eingabeNeu(f, rk.faktor, finde("rueck", i + 1)));
      rueckEnde = rueckEndeBerechnen(summe(rk.fragen.map((f, i) => ergebnisAus(f, rk.faktor, rEin[i]))), {
        netz: NETZ,
        rPfad: rk.rPfad,
        rFolge: rk.folge,
        FM,
        R,
        von: rk.h.von,
        hinEnde: rk.hinEnde,
        hinSet: rk.hinSet,
      });
      neu.push(...antwortZeilen(rk.fragen, rk.faktor, rEin).map((r) => ({ ...r, direction: "rueck" as const })));
    } catch (e) {
      if (!(e instanceof Fehler)) throw e; // nova Hinfahrt nema Rückfahrta (npr. radar) → Rückfahrt bez rezultata
    }
  }

  const potpis = (xs: { direction: string; position: number; canonical: string | null; vehicle: string | null }[]) =>
    xs.map((z) => `${z.direction}${z.position}:${z.canonical ?? ""}:${z.vehicle ?? ""}`).sort().join("|");
  const alt = { hin: kurz(j.hin_result), rueck: kurz(j.rueck_result) };
  const neuK = { hin: kurz(hinEnde), rueck: j.rueck_result ? kurz(rueckEnde) : null };
  const changed = JSON.stringify(alt) !== JSON.stringify(neuK) || potpis(zz) !== potpis(neu);

  const { error: e3 } = await admin.rpc("apply_recalc", {
    p_job: jobId,
    p: {
      changed,
      calc_version: RECHEN_VERSION,
      hin_result: hinEnde,
      rueck_result: rueckEnde,
      answers: neu.map((r) => ({
        direction: r.direction,
        position: r.position,
        question_id: r.question_id,
        canonical: r.canonical,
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
// odluke Kresimira 18. 11. 2026: ponoćni preračun u 00:05 (Europe/Berlin); e-poruka u 9, 12, 15 i 18 h ako ima odgovora za pregled
const MAIL_STUNDEN = [9, 12, 15, 18];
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

async function angebotId(datum: string): Promise<number | null> {
  const { data, error } = await admin
    .from("daily_offers")
    .select("id, status")
    .eq("country", "de")
    .eq("game_date", datum)
    .maybeSingle();
  if (error) throw new Error(error.message);
  return data && data.status !== "draft" ? data.id : null;
}

async function mailSenden(betreff: string, text: string) {
  const key = Deno.env.get("SCW_SECRET_KEY");
  const projekt = Deno.env.get("SCW_PROJECT_ID");
  if (!key || !projekt) return "nicht konfiguriert (SCW_SECRET_KEY / SCW_PROJECT_ID)";
  const res = await fetch("https://api.scaleway.com/transactional-email/v1alpha1/regions/fr-par/emails", {
    method: "POST",
    headers: { "X-Auth-Token": key, "Content-Type": "application/json" },
    body: JSON.stringify({
      from: { email: MAIL_VON, name: "Wie weit? Admin" },
      to: [{ email: MAIL_AN }],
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
  if (!soll || !gleich(geheim, soll)) throw new Fehler(403, "Kein Zugriff");
  const start = Date.now();
  const stunde = berlinStunde();
  const minF = Number((R as unknown as { seltenheit_min_fahrten?: number }).seltenheit_min_fahrten ?? 50);
  const k = Number((R as unknown as { seltenheit_k?: number }).seltenheit_k ?? 100);
  // deno-lint-ignore no-explicit-any
  const bericht: Record<string, any> = { stunde };

  // 1. „Stand“ statistike za danas (ne boduje se)
  const hId = await angebotId(heute());
  if (hId) {
    const { data, error } = await admin.rpc("stats_berechnen", { p_offer: hId, p_min: minF, p_k: k, p_final: false });
    bericht.heute = error ? error.message : data;
  }
  // 2. jučer: konačna rijetkost; ako se promijenila (ponoć ili naknadno priznanje) → preračun cijelog dana
  const gDatum = gestern();
  const gId = await angebotId(gDatum);
  if (gId) {
    const { data, error } = await admin.rpc("stats_berechnen", { p_offer: gId, p_min: minF, p_k: k, p_final: true });
    if (error) bericht.gestern = error.message;
    else {
      bericht.gestern = data;
      STATS_CACHE.delete(gId);
      if (data?.changed) {
        const { data: n } = await admin.rpc("recalc_tag", { p_offer: gId, p_reason: `seltenheit:${gDatum}:${new Date().toISOString().slice(0, 13)}` });
        bericht.preracun_dan = n;
      }
    }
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

  // 4. e-poruka za moderaciju (jednom po satu – cron_log)
  if (MAIL_STUNDEN.includes(stunde)) {
    const { count } = await admin.from("answer_reviews").select("id", { count: "exact", head: true }).eq("status", "pending");
    if (count) {
      const kljuc = `mail:${heute()}:${stunde}`;
      const { error: dup } = await admin.from("cron_log").insert({ key: kljuc, data: { offen: count } });
      if (!dup) {
        try {
          bericht.mail = await mailSenden(
            `Wie weit? – ${count} ${count === 1 ? "Antwort" : "Antworten"} zu prüfen`,
            `Hallo Kresimir,\n\nim Admin warten ${count} ${count === 1 ? "Antwort" : "Antworten"} auf deine Entscheidung.\n\n${ADMIN_URL}\n\n– Wie weit? (automatische Nachricht, ${stunde} Uhr)`
          );
        } catch (e) {
          bericht.mail = String(e instanceof Error ? e.message : e);
          await admin.from("cron_log").delete().eq("key", kljuc); // sljedeći pokušaj smije poslati
        }
      } else bericht.mail = "schon gesendet";
    } else bericht.mail = "nichts offen";
  }
  console.log("cron", JSON.stringify(bericht));
  return bericht;
}

// deno-lint-ignore no-explicit-any
async function aktionPreracun(uid: string, aal: string | null, b: any) {
  await adminPruefen(uid, aal);
  const limit = Math.max(1, Math.min(100, Number(b.limit) || 50));
  return await preracunObraditi(limit);
}

// Spajanje: igrač dokazuje da posjeduje stari anonimni identitet njegovim (osvježenim) tokenom.
// deno-lint-ignore no-explicit-any
async function aktionZusammenfuehren(uid: string, b: any) {
  const alt = typeof b.alt_token === "string" ? b.alt_token : "";
  if (!alt) throw new Fehler(400, "alt_token fehlt");
  const { data, error } = await admin.auth.getClaims(alt);
  const claims = data?.claims as { sub?: string; is_anonymous?: boolean } | undefined;
  if (error || typeof claims?.sub !== "string") throw new Fehler(401, "Alte Sitzung ungültig");
  if (claims.is_anonymous !== true) throw new Fehler(403, "Nur anonyme Fahrten können übernommen werden");
  if (claims.sub === uid) return { verschoben: 0, nicht_offiziell: 0 };
  const { data: r, error: e2 } = await admin.rpc("merge_accounts", { p_alt: claims.sub, p_neu: uid });
  if (e2) throw new Fehler(500, e2.message);
  return r;
}

// ---------- Fahrgast (02e, odluke Kresimira 18. 11. 2026) ----------
const PROFIL_FELDER = "fahrgast_nr, spitzname, heimat_station, heimat_ort, heimat_region";
const STATIONEN = new Set(NETZ.orte.map((o) => o.id));

// mijenja samo poslana polja; null/"" vraća polje na zadano (Fahrgast-broj, Zuhause)
// deno-lint-ignore no-explicit-any
async function aktionProfil(uid: string, b: any) {
  // deno-lint-ignore no-explicit-any
  const neu: Record<string, any> = {};
  try {
    if ("spitzname" in b) neu.spitzname = spitznamePruefen(b.spitzname);
    if ("heimat_station" in b) {
      const st = b.heimat_station == null || b.heimat_station === "" ? null : text(b.heimat_station, 60);
      if (st && !STATIONEN.has(st)) throw new Error("Diesen Bahnhof gibt es im Spiel nicht.");
      neu.heimat_station = st;
    }
    if ("heimat_ort" in b || "heimat_region" in b) {
      const o = ortPruefen(b.heimat_ort, b.heimat_region);
      neu.heimat_ort = o.ort;
      neu.heimat_region = o.region;
    }
  } catch (e) {
    throw new Fehler(400, e instanceof Error ? e.message : String(e));
  }
  if (Object.keys(neu).length) {
    neu.updated_at = new Date().toISOString();
    const { error } = await admin.from("profiles").update(neu).eq("id", uid);
    if (error) {
      if (error.code === "23505") throw new Fehler(409, "Dieser Spitzname ist schon vergeben.");
      throw new Fehler(500, error.message);
    }
  }
  const { data, error } = await admin.from("profiles").select(PROFIL_FELDER).eq("id", uid).maybeSingle();
  if (error) throw new Fehler(500, error.message);
  if (!data) throw new Fehler(404, "Profil fehlt");
  return data;
}

// brisanje: auth.users → profiles → journeys → journey_answers / journey_events (kaskadno)
async function aktionKontoLoeschen(uid: string) {
  const { error } = await admin.auth.admin.deleteUser(uid);
  if (error) throw new Fehler(500, error.message);
  return { geloescht: true };
}

Deno.serve(async (req) => {
  if (req.method === "OPTIONS") return new Response("ok", { headers: CORS });
  if (req.method !== "POST") return json({ fehler: "Nur POST" }, 405);
  try {
    // automatski posao (pg_cron): tajni ključ u zaglavlju umjesto igračevog JWT-a
    const cron = req.headers.get("x-wieweit-cron");
    if (cron !== null) return json(await aktionCron(cron));
    const { uid, aal } = await nutzer(req);
    // deno-lint-ignore no-explicit-any
    const b: any = await req.json().catch(() => {
      throw new Fehler(400, "Ungültige Anfrage");
    });
    switch (b?.aktion) {
      case "antwort":
        return json(await aktionAntwort(b));
      case "hin":
        return json(await aktionHin(uid, b));
      case "rueck":
        return json(await aktionRueck(uid, b));
      case "fahrt":
        return json(await aktionFahrt(uid, b));
      case "zusammenfuehren":
        return json(await aktionZusammenfuehren(uid, b));
      case "profil":
        return json(await aktionProfil(uid, b));
      case "konto_loeschen":
        return json(await aktionKontoLoeschen(uid));
      case "preracun":
        return json(await aktionPreracun(uid, aal, b));
      default:
        throw new Fehler(400, "Unbekannte Aktion");
    }
  } catch (e) {
    if (e instanceof Fehler) return json({ fehler: e.message }, e.status);
    console.error(e);
    return json({ fehler: "Serverfehler" }, 500);
  }
});
