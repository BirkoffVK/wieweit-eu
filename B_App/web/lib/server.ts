// Veza s Supabaseom (Sprint 02c): anonimna sesija i Edge Function „fahrt“.
// Prekidač: Supabase način je uključen kad u .env.local postoje NEXT_PUBLIC_SUPABASE_URL i
// NEXT_PUBLIC_SUPABASE_PUBLISHABLE_KEY, a NEXT_PUBLIC_WIEWEIT_LOKAL nije "1" (78-00h3: build-data.mjs ukinut).
// U lokalnom načinu igra radi kao prototip (popisi odgovora u pregledniku, ništa se ne šalje).
import { createClient, type SupabaseClient } from "@supabase/supabase-js";
import type { Antwort, Ergebnis, Frage, Spieldaten, Tag } from "./typen";
import type { Ende } from "./fahrt";
import { D, SPIEL_ID, startPfad } from "./spieldaten";
import { lernSync, lernUmschreiben, type LernAntwort } from "./lernSync";
import type { LernStand } from "./lernen";

import { roboterToken } from "./turnstile";
import { aktuelleSprache, t, textDa } from "./texte";
import { ABO_EVENT } from "./abo";
import { inhaltUi } from "./liga";
import { testmodusSetzen } from "./testmodus";
const URL_ = process.env.NEXT_PUBLIC_SUPABASE_URL ?? "";
const KEY = process.env.NEXT_PUBLIC_SUPABASE_PUBLISHABLE_KEY ?? "";
export const SERVER_AKTIV = !!URL_ && !!KEY && process.env.NEXT_PUBLIC_WIEWEIT_LOKAL !== "1";

// 77-08 (Kresimir 10. 12. 2026): igra broji dane od prvog datuma u rasporedu (Tag 1 = prvi dan igre, interno); prikazuje se broj iz
// rasporeda (daily_offers.day_no = igre.prvi_dan_nr + …, npr. 2595) – tagAnzeige. Početak (D.spiel.start) upisuje tageLaden.
const tag1 = () => {
  const s = D.spiel?.start;
  if (!s) return Date.UTC(new Date().getUTCFullYear(), new Date().getUTCMonth(), new Date().getUTCDate());
  const [j, m, d] = s.split("-").map(Number);
  return Date.UTC(j, m - 1, d);
};
export const datumFuerTag = (n: number) => new Date(tag1() + (n - 1) * 86400000).toISOString().slice(0, 10);
/** broj dana za prikaz (raspored igre: prvi dan = igre.prvi_dan_nr) */
export const tagAnzeige = (n: number) => n + (D.spiel?.prvi_dan_nr ?? 1) - 1;

// Sprint 61-04 / 77-08: dani igre iz rasporeda (daily_offers po igri, public_day – bez popisa odgovora; RLS: objavljeni dani do danas).
// Pitanja su već na jeziku igre (paket na jeziku igre) – bez skupina i bez prijevoda. Upisuje ih u podatke igre (D.tage[tag − 1]). Jednom po igri.
// 16. 12. 2026: jednom po igri I jeziku sadržaja – KO-EU učitan dok je nacionalna igra bila CH (chf) ostajao je na chf i nakon prelaska na HR
const tageGeladen = new WeakMap<Spieldaten, string>();
const MEHRSPRACHIG = new Set<string>(); // 81-04: igre s više jezika sadržaja (dan nosi „jezici“)
const DAN_MS = 86400000;
// 109-08 (A3): zašto se dani nisu učitali (poruka za igrača) – briše se nakon uspješnog učitavanja
const LADE_FEHLER = new WeakMap<Spieldaten, string>();
export const tageLadeFehler = (daten: Spieldaten) => LADE_FEHLER.get(daten) ?? null;
export const tageLadeFehlerMerken = (daten: Spieldaten, poruka: string) => void LADE_FEHLER.set(daten, poruka);
export async function tageLaden(spiel: string, daten: Spieldaten): Promise<void> {
  const jezikKljuc = inhaltUi(aktuelleSprache());
  if (!SERVER_AKTIV || tageGeladen.get(daten) === jezikKljuc) return;
  await sitzung();
  // Sprint 102-03: uz dane i koridori ruta (igra nema mrežu karte – lib/tagNetz.ts); bez koridora dan javlja tagFehler
  const [{ data, error }, , koridori] = await Promise.all([
    sb().from("daily_offers").select("day_no, game_date, public_day").eq("igra", spiel).order("game_date"),
    gruppenNamenLaden(daten.spiel?.quelle ?? undefined),
    rpc<Record<string, Tag["koridor"]>>("tage_koridori", { p_igra: spiel }).catch(() => ({}) as Record<string, Tag["koridor"]>),
  ]);
  if (error) throw dbFehler(error);
  const zeilen = (data ?? []) as { day_no: number; game_date: string; public_day: Tag }[];
  // 109-08 (A2): igra bez ijednog objavljenog dana zadržava početak iz Workera – prazan početak je rušio igru (Novi Zeland)
  const start = zeilen[0]?.game_date ?? daten.spiel?.start ?? "";
  if (daten.spiel) daten.spiel = { ...daten.spiel, start, prvi_dan_nr: zeilen[0]?.day_no ?? daten.spiel.prvi_dan_nr };
  const tage: Tag[] = [];
  // 81-04: igra s više jezika (Švicarska) – pitanje na jeziku sadržaja igrača (baza: igra_jezik_za po jeziku sučelja); bez prijevoda osnovni
  const mehr = zeilen.some((r) => ((r.public_day as Tag & { jezici?: string[] }).jezici?.length ?? 0) > 1);
  if (mehr) MEHRSPRACHIG.add(spiel);
  // 16. 12. 2026: jezik nacionalne igre igrača (inhaltUi), ne samo sučelje – ista igra kontinenta / IR na jeziku zemlje igrača
  const kod = mehr ? await rpc<string>("igra_jezik_za", { p_igra: spiel, p_ui: jezikKljuc }).catch(() => "") : "";
  // 81-12: nazivi grupa i tema na jeziku sadržaja igrača (gruppen_namen_text); bez prijevoda osnovni naziv
  if (kod && daten.spiel?.quelle) {
    const { data: gn } = await sb().from("gruppen_namen_text").select("kod, name").eq("zielgruppe", daten.spiel.quelle).eq("sprache", kod);
    for (const g of (gn ?? []) as { kod: string; name: string }[]) GRUPPEN_NAMEN[g.kod] = g.name;
  }
  // 61-03e: pitanja bez popisa odgovora dobivaju prazan popis (ekran pitanja ga očekuje; popis nikad ne ide u preglednik)
  for (const r of zeilen) {
    const n = Math.round((Date.parse(`${r.game_date}T12:00:00Z`) - Date.parse(`${start}T12:00:00Z`)) / DAN_MS) + 1;
    const fragen = (r.public_day.fragen ?? []).map((f) => {
      const { l, ...frage } = f as typeof f & { l?: Record<string, { frage?: string; grenzen?: string }> };
      const ft = kod ? l?.[kod] : undefined;
      return { ...frage, ...(ft?.frage ? { frage: ft.frage, grenzen: ft.grenzen ?? "" } : {}), antworten: f.antworten ?? [] };
    });
    const koridor = r.public_day.ruta ? (koridori ?? {})[r.public_day.ruta] ?? undefined : undefined;
    tage[n - 1] = { ...r.public_day, tag: n, fragen, koridor };
  }
  daten.tage = tage;
  tageGeladen.set(daten, jezikKljuc);
  LADE_FEHLER.delete(daten);
}

// 75-06 / 77-08: nazivi grupa (teme duela 01–24, podgrupe) za izvor pitanja igre (gruppen_namen) – "" kad izvor nema naziv
let GRUPPEN_NAMEN: Record<string, string> = {};
let GRUPPEN_QUELLE = "";
export const gruppenName = (kod: string) => GRUPPEN_NAMEN[kod] ?? "";
async function gruppenNamenLaden(quelle: string | undefined): Promise<void> {
  if (!quelle || quelle === GRUPPEN_QUELLE) return;
  const { data } = await sb().from("gruppen_namen").select("kod, name").eq("zielgruppe", quelle);
  GRUPPEN_QUELLE = quelle;
  GRUPPEN_NAMEN = Object.fromEntries(((data ?? []) as { kod: string; name: string }[]).map((g) => [g.kod, g.name]));
}
// 77-08: izabrana igra u profil (baza po njoj bira jezik duela – spieler_duell_jezik); samo prijavljeni, bez čekanja
export function igraMerken(igra: string) {
  if (!SERVER_AKTIV) return;
  void sb().auth.getSession().then(({ data }) => {
    if (data.session && !data.session.user.is_anonymous) void sb().rpc("igra_setzen", { p_igra: igra }).then(() => {}, () => {});
  });
}

// 88-07: čarobnjaci – uključeni (admin) i viđeni (profil prijavljenog igrača)
export async function carobnjaciAktivLaden(): Promise<Record<string, boolean> | null> {
  if (!SERVER_AKTIV) return null;
  const { data, error } = await sb().from("carobnjaci").select("id, aktiv");
  if (error || !data) return null;
  return Object.fromEntries((data as { id: string; aktiv: boolean }[]).map((c) => [c.id, c.aktiv]));
}
async function prijavljen(): Promise<boolean> {
  if (!SERVER_AKTIV) return false;
  const { data } = await sb().auth.getSession();
  return !!data.session && !data.session.user.is_anonymous;
}
export async function carobnjaciProfilLaden(): Promise<string[] | null> {
  if (!(await prijavljen())) return null;
  const { data, error } = await sb().rpc("carobnjaci_vidjeni");
  return error ? null : ((data as string[] | null) ?? []);
}
export function carobnjakProfilSetzen(id: string, vidjen: boolean) {
  void prijavljen().then((da) => {
    if (da) void sb().rpc("carobnjak_setzen", { p_id: id, p_vidjen: vidjen }).then(() => {}, () => {});
  });
}

let client: SupabaseClient | null = null;
function sb(): SupabaseClient {
  if (!client) client = createClient(URL_, KEY, { auth: { persistSession: true, autoRefreshToken: true, storageKey: "wieweit-auth" } });
  return client;
}

// 109-05 (O5): provjera robota pred prijavu (lib/turnstile.ts); bez ključa ništa
const captcha = async (aktion: string) => {
  const captchaToken = await roboterToken(process.env.NEXT_PUBLIC_TURNSTILE_SITEKEY ?? "", aktion, aktuelleSprache().slice(0, 2), t("auth.roboter_bitte"));
  return captchaToken ? { captchaToken } : {};
};

// 109-05 (O4, Krešimir 28. 12. 2026): račun gosta nastaje tek kad je zemlja izabrana. Dok je otvoren samo izbor zemlje, sitzung() novog
// posjetitelja čeka (tko već ima sesiju, ne čeka); otpušta Spiel.tsx kad otvara igru.
let gastFrei: () => void = () => {};
const gastErlaubt = new Promise<void>((ok) => (gastFrei = ok));
export const gastErlauben = () => gastFrei();

// sesija: postojeća ili nova anonimna (bez e-pošte; povezivanje s računom kasnije)
let sitzungP: Promise<void> | null = null;
let authHoerer = false;
/** 106-15: je li igrač gost – zadnje poznato stanje, bez čekanja (za izbornike); nepoznato = gost */
let gastSada = true;
export const sitzungGast = () => gastSada;
const gastMerken = (s?: SitzungInfo | null) => void (gastSada = !s || !!s.user.is_anonymous || !s.user.email);
export function sitzung(): Promise<void> {
  if (!authHoerer && typeof window !== "undefined" && SERVER_AKTIV) {
    // Sprint 39 (nalaz Android 27. 11.): Testmodus provjeriti pri svakoj promjeni sesije (vraćena sesija, prijava,
    // osvježen token, odjava) – prva provjera pri pokretanju zna pasti dok token još nije osvježen
    // 39b: poziv odgođen (setTimeout) – supabase-js ne preporučuje pozive klijenta unutar ovog callbacka
    authHoerer = true;
    sb().auth.onAuthStateChange((_ev, session) => {
      gastMerken(session);
      setTimeout(() => void testmodusPruefen(session), 0);
    });
  }
  if (!sitzungP)
    sitzungP = (async () => {
      const { data } = await sb().auth.getSession();
      if (data.session) {
        void mailSpracheMerken().catch(() => {});
        return void testmodusPruefen(data.session);
      }
      await gastErlaubt;
      const { error } = await sb().auth.signInAnonymously({ options: await captcha("gast") });
      // 109-08 (A3): poruka na jeziku igrača (auth.captcha_failed), nikad engleski tekst Supabasea
      if (error) throw authFehler(/captcha/i.test(error.message) ? { ...error, message: error.message, code: "captcha_failed" } : error);
      testmodusSetzen(false);
      void mailSpracheMerken().catch(() => {});
    })().catch((e) => {
      sitzungP = null;
      throw e;
    });
  return sitzungP;
}

// 65-07b: jezik e-pošte s kodom – Supabase Auth predlošci (supabase/templates/) granaju po user_metadata.sprache (dva slova);
// upisuje se samo kad se razlikuje od jezika sučelja (promjena jezika iznova učita igru → sitzung)
async function mailSpracheMerken(): Promise<void> {
  const sprache = aktuelleSprache().slice(0, 2);
  const { data } = await sb().auth.getSession();
  const u = data.session?.user;
  if (!u || u.user_metadata?.sprache === sprache) return;
  await sb().auth.updateUser({ data: { sprache } });
}

// Sprint 39 (odluka Kresimira 27. 11. 2026): Testmodus samo za prijavljene račune s popisa testera (Admin → Einstellungen);
// server odlučuje (bin_tester), igra samo prikazuje. Bez servera (lokalni razvoj) Testmodus je uvijek uključen.
// 39b (nalaz Android 27. 11.): provjera po access tokenu, ne po korisniku – rezultat sa zastarjelim tokenom (vraćena sesija na
// hladnom startu) više ne blokira provjeru s osvježenim; od istodobnih provjera vrijedi samo zadnja pokrenuta.
let testerFuer: string | null = null; // access token zadnje uspjele provjere
let pruefNr = 0;
type SitzungInfo = { access_token: string; user: { email?: string | null; is_anonymous?: boolean } };
export async function testmodusPruefen(s?: SitzungInfo | null): Promise<void> {
  if (!SERVER_AKTIV) return testmodusSetzen(true);
  const nr = ++pruefNr;
  if (s === undefined) s = (await sb().auth.getSession()).data.session;
  if (nr !== pruefNr) return;
  if (!s || s.user.is_anonymous || !s.user.email) {
    testerFuer = null;
    return testmodusSetzen(false);
  }
  if (testerFuer === s.access_token) return;
  const { data, error } = await sb().rpc("bin_tester");
  if (nr !== pruefNr) return; // u međuvremenu je pokrenuta novija provjera
  if (error) {
    testerFuer = null; // nije uspjelo – sljedeća promjena sesije (npr. osvježen token) ponavlja
    return testmodusSetzen(false);
  }
  testerFuer = s.access_token;
  testmodusSetzen(data === true);
}

export class ServerFehler extends Error {
  constructor(msg: string, public status: number, public code?: string) {
    super(msg);
  }
}

// Sprint 44-02 (odluka Kresimira 28. 11. 2026, O4): baza javlja kod „područje:kod“ (vrijednosti u details kao JSON, npr. {"n": 3}),
// igra prikazuje tekst iz datoteke jezika. 37-04/05/06 prefiksi (fs, gruppe, bp) imaju svoje skupine, ostali db.<područje>_<kod>.
// (65-01: nepoznat kod ili stari tekst više se ne prikazuje sirov – vidi dbText.)
const DB_SKUPINE: Record<string, string> = { fs: "fahrscheine.fehler_", gruppe: "gruppe.fehler_", bp: "erfolge.fehler_", familie: "familie.fehler_" };
// 65-01 (Kresimir 5. 12. 2026: „sve što igra javlja ide kroz switch jezika“): i goli kod (liga_kein_mitglied → db.liga_kein_mitglied);
// poruka bez teksta u datoteci jezika (stari tekst baze, nepoznat kod) NE prikazuje se sirova nego kao opća poruka na jeziku igrača.
export function dbText(poruka: string, details?: string | null): string {
  let werte: Record<string, string | number> | undefined;
  try {
    werte = details ? JSON.parse(details) : undefined;
  } catch {}
  const m = /^([a-z]+):(\w+)$/.exec(poruka);
  const k = m ? `${DB_SKUPINE[m[1]] ?? `db.${m[1]}_`}${m[2]}` : /^[a-z][a-z0-9_]*$/.test(poruka) ? `db.${poruka}` : "";
  if (k && textDa(k)) return t(k, werte);
  console.warn("poruka bez teksta:", poruka); // za razvoj; igrač vidi opću poruku
  return t("fehler.etwas_schiefgelaufen");
}
const dbFehler = (e: { message: string; details?: string | null }, status = 400) => new ServerFehler(dbText(e.message, e.details), status);
// 65-01: greške prijave (Supabase Auth, engleski tekst) → tekst na jeziku igrača po kodu greške (auth.<kod>), inače opća poruka prijave
function authFehler(e: { message: string; code?: string; status?: number }): ServerFehler {
  const kod = e.code ?? (/expired|invalid.*token|token.*invalid/i.test(e.message) ? "otp_expired" : /rate limit|too many/i.test(e.message) ? "over_email_send_rate_limit" : "");
  const k = `auth.${kod}`;
  if (!kod || !textDa(k)) console.warn("prijava:", e.code, e.message);
  return new ServerFehler(kod && textDa(k) ? t(k) : t("auth.fehler"), e.status ?? 0);
}

// 77-08: igra (šifra igre) u svakom pozivu – aktivna igra u trenutku poziva; poziv može navesti i drugu (body.spiel, npr. Fahrtenbuch svih igara).
// 25. 12. 2026: poziv koji visi (slaba mreža) prekida se nakon `ms` kao „nema veze“ – gumb nikad ne ostaje blokiran
function mitFrist<T>(p: Promise<T>, ms: number): Promise<T> {
  return new Promise<T>((ok, fehler) => {
    const uhr = setTimeout(() => fehler(new ServerFehler(t("fehler.keine_verbindung"), 0)), ms);
    p.then(ok, fehler).finally(() => clearTimeout(uhr));
  });
}
async function rufen<T>(body: Record<string, unknown>): Promise<T> {
  await sitzung();
  const spiel = typeof body.spiel === "string" ? body.spiel : SPIEL_ID;
  const { spiel: _s, ...rest } = body;
  void _s;
  // 77-08: pitanja su na jeziku igre; sprache = jezik upisa igrača (sprema se uz vožnju i moderaciju)
  // 81-04: igra s više jezika – igrač piše na jeziku svog sučelja (fr-CH → fr); ui bira jezik sadržaja na serveru
  // 16. 12. 2026: ui = jezik sadržaja po nacionalnoj igri igrača (inhaltUi) – Edge po njemu bira jezik igre kontinenta / IR
  const ui = inhaltUi(aktuelleSprache());
  const upis = MEHRSPRACHIG.has(spiel) ? ui : (D.spiel?.sprache ?? aktuelleSprache());
  const tijelo = { ...rest, sprache: upis.slice(0, 2), ui, igra: spiel };
  const { data, error } = await sb().functions.invoke("fahrt", { body: tijelo });
  if (error) {
    let msg = t("fehler.keine_verbindung");
    let status = 0;
    let code: string | undefined;
    const ctx = (error as { context?: Response }).context;
    if (ctx && typeof ctx.json === "function") {
      status = ctx.status;
      try {
        const j = await ctx.json();
        // Sprint 37: server šalje kod (+ vrijednosti), tekst je na jeziku igre; poruke iz baze dolaze kao tekst
        const k = typeof j?.code === "string" ? `server.${j.code}` : "";
        if (typeof j?.code === "string") code = j.code;
        if (k && textDa(k)) msg = t(k, j.werte);
        else if (j?.fehler) msg = dbText(j.fehler); // 44-02: poruka baze kroz fahrt (npr. kandidat_waehlen) – kod

      } catch {
        // tijelo nije JSON
      }
    }
    throw new ServerFehler(msg, status, code);
  }
  return data as T;
}

// UUID v4 i bez sigurnog konteksta (mobitel preko http://192.168…, gdje crypto.randomUUID ne postoji)
export function neueId(): string {
  const b = new Uint8Array(16);
  crypto.getRandomValues(b);
  b[6] = (b[6] & 0x0f) | 0x40;
  b[8] = (b[8] & 0x3f) | 0x80;
  const h = [...b].map((x) => x.toString(16).padStart(2, "0")).join("");
  return `${h.slice(0, 8)}-${h.slice(8, 12)}-${h.slice(12, 16)}-${h.slice(16, 20)}-${h.slice(20)}`;
}

// ---------- tipovi odgovora servera ----------
export type ServerErkennung =
  // anteil (Test 24. 11. 2026): udio današnjih vožnji s tim odgovorom (0–1), kad dan ima dovoljno vožnji
  | { typ: "treffer"; idx: number; name: string; antwort: Antwort; fahrzeug: string; korrigiert: boolean; grund?: string; anteil?: number }
  | { typ: "vorschlag"; idx: number; name: string; grund?: string }
  | { typ: "mehrdeutig"; idxs: number[]; namen: string[]; grund?: string }
  | { typ: "nichts"; grund?: string };

export type ServerTeil = { ende: Ende; erg: Ergebnis[]; fragen: Frage[] };
export type ServerFahrt = {
  id: string;
  datum: string;
  von: string;
  nach: string;
  status: "hin_completed" | "completed" | "recalculated";
  hin_fertig: number;
  hin: ServerTeil;
  // Test 24. 11. 2026 (transparentnost): rezultat pri dolasku na cilj i je li dan zatvoren (km konačni)
  hin_start?: { km: number | null; km2: number | null; proz: number | null; station: string | null; radar: boolean } | null;
  endgueltig?: boolean;
  nachberechnet?: string | null; // 03d: vrijeme zadnjeg preračuna (obavijest u igri)
};
// official = ova predaja je službena; repeat = već primljeno; other_device = drugi uređaj je bio brži
export type ServerStatus = "official" | "repeat" | "other_device";

// versuche s vremenom upisa (Sprint 03b): server iz njih puni red za pregled i bira prvi priznati pokušaj pri preračunu
export type Eingabe = { eingabe: string | null; ja?: boolean; versuche: { text: string; zeit?: string }[]; zeit?: string };
export const eingabeAus = (e: Ergebnis | undefined): Eingabe => ({
  eingabe: e?.eingabe ?? null,
  ...(e?.ja ? { ja: true } : {}),
  versuche: (e?.versuche ?? []).map((v) => ({ text: v.text, ...(v.zeit ? { zeit: v.zeit } : {}) })),
  ...(e?.zeit ? { zeit: e.zeit } : {}),
});

// Sprint 60: Von i cilj određuje server iz plana dana
export type HinPaket = { datum: string; request_id: string; gestartet: string | null; antworten: Eingabe[] };

export const serverAntwort = (b: {
  datum: string;
  position: number;
  frage_id: string;
  eingabe: string;
  ja?: boolean;
}) => mitFrist(rufen<ServerErkennung>({ aktion: "antwort", ...b }), 6000);

export const serverHin = (p: HinPaket) => mitFrist(rufen<{ status: ServerStatus; fahrt: ServerFahrt }>({ aktion: "hin", ...p }), 25000);
/** 106-06 (P13): ima li igrač službenu vožnju za ovaj dan – izravno iz baze (da / ne), bez pokretanja Edge funkcije */
export const voznjaPostoji = (datum: string, spiel = SPIEL_ID) =>
  mitFrist(sitzung().then(() => rpc<boolean>("voznja_postoji", { p_igra: spiel, p_datum: datum })), 8000);
export const serverFahrt = (datum: string, spiel?: string) => mitFrist(rufen<{ fahrt: ServerFahrt | null }>({ aktion: "fahrt", datum, ...(spiel ? { spiel } : {}) }), 20000);
// 04c: Tagesstand – uživo nakon vožnje; hin = null dok nema min (20) službenih vožnji dana
export type Histogramm = { n: number; radar: number; avg: number | null; max: number | null; bins: number[]; hinter?: number; vor?: number; gleich?: number };
export type Tagesstand = {
  fahrten: number;
  min: number;
  hin: Histogramm | null;
  stand: string;
  offiziell: boolean;
};
export const serverTagesstand = (b: { datum: string; hin?: number; hin_radar?: boolean }) =>
  rufen<Tagesstand>({ aktion: "tagesstand", ...b });

// 04a: jedan nepriznati upis po pitanju kandidira se za popis (nr iz Ergebnis.kandidatur.upisi); vraća osvježenu vožnju
export const serverKandidat = (b: { datum: string; position: number; nr: number }) => rufen<{ fahrt: ServerFahrt }>({ aktion: "kandidat", ...b });

// ---------- račun: prijava e-poštom (6-znamenkasti kod), odluka 17. 11. 2026 ----------
// Anonimni igrač → updateUser({ email }) → kod (email_change) → isti identitet postaje račun (povijest ostaje).
// E-pošta već ima račun (npr. s drugog uređaja) → prijava kodom (signInWithOtp) → vožnje ovog uređaja se spajaju
// na račun (merge_accounts; isti dan: ranija vožnja ostaje službena, mlađa „nicht offiziell“).
// verborgen (26. 12. 2026): igrač je pri prijavi s Appleom sakrio adresu – račun nosi Appleovu prosljednu adresu, koja se ne prikazuje
export type Konto = { anonym: boolean; email: string | null; verborgen?: boolean };
const ALT_KEY = "wieweit-alt-sitzung"; // anonimna sesija ovog uređaja dok traje prijava na postojeći račun
const APPLE_VERBORGEN = /@privaterelay\.appleid\.com$/i;

export async function kontoLaden(): Promise<Konto> {
  await sitzung();
  const { data } = await sb().auth.getSession();
  const u = data.session?.user;
  void testmodusPruefen(data.session); // Sprint 39: nakon prijave / odjave osvježi Testmodus
  return { anonym: !u || !!u.is_anonymous || !u.email, email: u?.email ?? null, verborgen: APPLE_VERBORGEN.test(u?.email ?? "") };
}

/** 106-08: prijava uspjela bez ponovnog učitavanja – zaglavlje, Fahrgast i kartice Aboa čitaju stanje iznova */
export const KONTO_EVENT = "wieweit-konto";
const kontoGeaendert = () => {
  if (typeof window === "undefined") return;
  window.dispatchEvent(new Event(KONTO_EVENT));
  window.dispatchEvent(new CustomEvent(ABO_EVENT));
};

// 109-05: račun može nositi drugi jezik nego što ga igrač sada gleda (prijava s novog uređaja). Tuđi račun prije prijave ne diramo;
// jezik ide uz zahtjev, a predložak e-pošte ga čita iz .RedirectTo (supabase/templates/code_anmelden.html).
const codeZiel = () => `${window.location.origin}/?sprache=${aktuelleSprache().slice(0, 2)}`;

export type CodeArt = "verbinden" | "anmelden";

// korak 1: pošalji kod; vraća koja se vrsta potvrde očekuje
export async function codeSenden(email: string): Promise<CodeArt> {
  await sitzung();
  const { data } = await sb().auth.getSession();
  const s = data.session;
  if (s?.user.is_anonymous) {
    await mailSpracheMerken().catch(() => {}); // 65-07b: kod stiže na jeziku igrača
    const { error } = await sb().auth.updateUser({ email });
    if (!error) return "verbinden";
    const vorhanden = error.code === "email_exists" || /already|registered|exists/i.test(error.message);
    if (!vorhanden) throw authFehler(error);
    // e-pošta već ima račun: zapamti anonimnu sesiju ovog uređaja za spajanje nakon prijave
    try {
      localStorage.setItem(ALT_KEY, JSON.stringify({ refresh_token: s.refresh_token, uid: s.user.id }));
    } catch {}
  }
  const { error } = await sb().auth.signInWithOtp({ email, options: { shouldCreateUser: false, emailRedirectTo: codeZiel(), ...(await captcha("code")) } });
  if (error) throw authFehler(error);
  return "anmelden";
}

// korak 2: potvrdi kod; nakon prijave na postojeći račun spoji vožnje ovog uređaja
export async function codeBestaetigen(email: string, code: string, art: CodeArt): Promise<{ verschoben: number; nicht_offiziell: number } | null> {
  const token = code.replace(/\s/g, "");
  const { error } = await sb().auth.verifyOtp({ email, token, type: art === "verbinden" ? "email_change" : "email" });
  if (error) throw authFehler(error);
  void mailSpracheMerken().catch(() => {}); // 65-07b: račun pamti jezik za sljedeći kod
  if (art === "verbinden") {
    kontoGeaendert();
    return null;
  }
  const erg = await zusammenfuehren();
  kontoGeaendert();
  return erg;
}

// spajanje (i ponovni pokušaj pri sljedećem otvaranju, ako je prekinuto)
export async function zusammenfuehren(): Promise<{ verschoben: number; nicht_offiziell: number } | null> {
  let alt: { refresh_token: string; uid: string } | null = null;
  try {
    alt = JSON.parse(localStorage.getItem(ALT_KEY) ?? "null");
  } catch {}
  if (!alt?.refresh_token) return null;
  const { data: neu } = await sb().auth.getSession();
  if (!neu.session || neu.session.user.is_anonymous || neu.session.user.id === alt.uid) return null;
  lernUmschreiben(alt.uid, neu.session.user.id); // 105-04: napredak u Učenju s ovog uređaja sada je od računa
  // svjež token stare anonimne sesije (zasebni klijent, ne dira trenutnu prijavu)
  const tmp = createClient(URL_, KEY, { auth: { persistSession: false, autoRefreshToken: false, detectSessionInUrl: false } });
  const { data: r, error } = await tmp.auth.refreshSession({ refresh_token: alt.refresh_token });
  if (error || !r.session) {
    // stara sesija više ne vrijedi: nema što spojiti
    try {
      localStorage.removeItem(ALT_KEY);
    } catch {}
    return null;
  }
  const erg = await rufen<{ verschoben: number; nicht_offiziell: number }>({ aktion: "zusammenfuehren", alt_token: r.session.access_token });
  try {
    localStorage.removeItem(ALT_KEY);
  } catch {}
  return erg;
}

// ---------- još jedan način prijave i spajanje dvaju računa (26. 12. 2026, plan izdanja C5b) ----------
// Povod: tko se prijavi Appleom i sakrije adresu, a kasnije kodom ili Googleom na pravu adresu, dobije dva računa.
// 1) Prijavljeni račun dodaje način prijave: Google / Apple (linkIdentity) ili, uz skrivenu adresu, svoju e-poštu (updateUser + kod).
// 2) Taj Google / Apple / adresa već ima SVOJ račun → igrač potvrdi spajanje i dokaže drugi račun prijavom na njega;
//    sve prelazi na račun s kojeg je krenuo, drugi se briše (Edge fahrt „konten_verbinden“, baza konto_merge).
//    Gost ne ide ovuda – njegov je put zusammenfuehren().
export type Anmeldeweg = "email" | OAuthAnbieter;
export type Verbunden = { verschoben: number; nicht_offiziell: number };
const nebenKlient = () => createClient(URL_, KEY, { auth: { persistSession: false, autoRefreshToken: false, detectSessionInUrl: false } });

// načini prijave koje račun već ima (svježe sa servera, ne iz spremljene sesije)
export async function anmeldewegeLaden(): Promise<Anmeldeweg[]> {
  await sitzung();
  const { data, error } = await sb().auth.getUserIdentities();
  if (error) throw authFehler(error);
  const p = new Set((data?.identities ?? []).map((i) => i.provider));
  return (["email", "google", "apple"] as const).filter((w) => p.has(w));
}

// e-pošta uz skrivenu adresu, korak 1: „code“ = kod je poslan na novu adresu · „vorhanden“ = adresa već ima svoj račun (→ spajanje)
export async function emailZusatzSenden(email: string): Promise<"code" | "vorhanden"> {
  await sitzung();
  await mailSpracheMerken().catch(() => {});
  const { error } = await sb().auth.updateUser({ email });
  if (!error) return "code";
  if (error.code === "email_exists" || /already|registered|exists/i.test(error.message)) return "vorhanden";
  throw authFehler(error);
}

// korak 2: kod s nove adrese; adresa računa je od sada ta (prijava kodom, a i Googleom s istom adresom, vodi na isti račun)
// Uvjet u Supabaseu: Authentication → Email → „Secure email change“ isključen (inače traži i kod sa stare, skrivene adrese).
export async function emailZusatzBestaetigen(email: string, code: string): Promise<void> {
  const { error } = await sb().auth.verifyOtp({ email, token: code.replace(/\s/g, ""), type: "email_change" });
  if (error) throw authFehler(error);
  const { data } = await sb().auth.getUser();
  if ((data.user?.email ?? "").toLowerCase() !== email) throw new ServerFehler(t("auth.fehler"), 0);
}

// spajanje, adresa ima svoj račun – korak 1: kod na tu adresu (prijava na drugi račun u zasebnom klijentu; ova prijava ostaje)
let kontenKlient: ReturnType<typeof nebenKlient> | null = null;
export async function kontenCodeSenden(email: string): Promise<void> {
  kontenKlient = nebenKlient();
  const { error } = await kontenKlient.auth.signInWithOtp({ email, options: { shouldCreateUser: false, emailRedirectTo: codeZiel(), ...(await captcha("code")) } });
  if (error) throw authFehler(error);
}

// korak 2: kod dokazuje drugi račun → sve s njega prelazi na ovaj, drugi se briše
export async function kontenCodeBestaetigen(email: string, code: string): Promise<Verbunden> {
  if (!kontenKlient) throw new ServerFehler(t("auth.otp_expired"), 0);
  const { data, error } = await kontenKlient.auth.verifyOtp({ email, token: code.replace(/\s/g, ""), type: "email" });
  if (error || !data.session) throw authFehler(error ?? { message: "invalid token" });
  const { data: ich } = await sb().auth.getSession();
  if (ich.session) lernUmschreiben(data.session.user.id, ich.session.user.id);
  const erg = await rufen<Verbunden>({ aktion: "konten_verbinden", anderes_token: data.session.access_token, bleibt: "ich" });
  kontenKlient = null;
  await sb().auth.refreshSession(); // adresa i načini prijave ovog računa su se promijenili
  return erg;
}

// Google / Apple: sesija računa koji OSTAJE čeka ovdje dok se igrač prijavljuje na drugi račun (povratak je novo učitavanje stranice)
const KONTEN_KEY = "wieweit-konten-sitzung";
type KontenWartet = { refresh_token: string; uid: string };
function kontenLesen(): KontenWartet | null {
  try {
    const k = JSON.parse(localStorage.getItem(KONTEN_KEY) ?? "null") as KontenWartet | null;
    return k?.refresh_token && k.uid ? k : null;
  } catch {
    return null;
  }
}
function kontenVergessen() {
  try {
    localStorage.removeItem(KONTEN_KEY);
  } catch {}
}

// prijavljeni račun dodaje Google / Apple (preglednik odlazi pružatelju; ishod javlja oauthRueckkehr: „verbunden“ ili „vorhanden“)
export async function oauthZusatz(anbieter: OAuthAnbieter): Promise<void> {
  await sitzung();
  oauthMerken({ art: "zusatz", anbieter, zeit: Date.now() });
  const { error } = await sb().auth.linkIdentity({ provider: anbieter, options: { redirectTo: oauthZiel() } });
  if (error) {
    oauthMerken(null);
    throw authFehler(error);
  }
}

// igrač je potvrdio spajanje: prijava na drugi račun njegovim Googleom / Appleom; nakon povratka spaja oauthRueckkehr
export async function kontenStarten(anbieter: OAuthAnbieter): Promise<void> {
  await sitzung();
  const { data } = await sb().auth.getSession();
  const s = data.session;
  if (!s || s.user.is_anonymous) throw new ServerFehler(t("auth.fehler"), 0);
  try {
    localStorage.setItem(KONTEN_KEY, JSON.stringify({ refresh_token: s.refresh_token, uid: s.user.id } satisfies KontenWartet));
  } catch {
    throw new ServerFehler(t("auth.fehler"), 0);
  }
  oauthMerken({ art: "konten", anbieter, zeit: Date.now() });
  const { error } = await sb().auth.signInWithOAuth({ provider: anbieter, options: { redirectTo: oauthZiel() } });
  if (error) {
    oauthMerken(null);
    kontenVergessen();
    throw authFehler(error);
  }
}

// povratak s drugog računa: spoji ga na polazni i vrati prijavu na polazni račun (i kad spajanje ne uspije)
async function kontenAbschliessen(andere: { user: { id: string } } | null, fehler: boolean): Promise<OAuthStand> {
  const k = kontenLesen();
  kontenVergessen();
  // odustao kod pružatelja, greška ili isti račun: prijava je i dalje na polaznom računu
  if (!k || !andere || andere.user.id === k.uid) return fehler ? "fehler" : null;
  const { data: r, error } = await nebenKlient().auth.refreshSession({ refresh_token: k.refresh_token });
  if (error || !r.session) return "konten_fehler"; // sesija polaznog računa više ne vrijedi – ostaje prijava na drugi račun, ništa nije spojeno
  let stand: OAuthStand = "zusammengelegt";
  try {
    lernUmschreiben(andere.user.id, k.uid);
    await rufen<Verbunden>({ aktion: "konten_verbinden", anderes_token: r.session.access_token, bleibt: "anderes" });
  } catch (e) {
    stand = e instanceof ServerFehler && e.code === "zwei_abos" ? "zwei_abos" : "konten_fehler";
  }
  await sb().auth.setSession({ access_token: r.session.access_token, refresh_token: r.session.refresh_token });
  return stand;
}

// ---------- Sprint 25-0: prijava Googleom (odluka Kresimira 23. 11. 2026) ----------
// Isti tok kao e-pošta, samo bez koda:
// - gost → linkIdentity: isti identitet postaje račun (povijest ostaje); traži „Allow manual linking“ u Supabaseu;
// - Google-račun (ili ista e-pošta) već ima račun → signInWithOAuth → vožnje ovog uređaja spaja zusammenfuehren()
//   pri sljedećem otvaranju igre (Spiel.tsx), kao kod prijave kodom.
// Povratak s Googlea je novo učitavanje stranice; što se čekalo, piše u localStorage (OAUTH_KEY, vrijedi 15 min).
export type OAuthAnbieter = "google" | "apple"; // Apple: 24. 12. 2026 (Services ID com.wieweit.web, tajna u Supabaseu vrijedi 6 mjeseci)
// vorhanden = taj Google / Apple već ima svoj račun (igrač odlučuje o spajanju) · zusammengelegt · zwei_abos / konten_fehler = spajanje nije uspjelo
export type OAuthStand = "verbunden" | "angemeldet" | "fehler" | "unterwegs" | "vorhanden" | "zusammengelegt" | "zwei_abos" | "konten_fehler" | null;
// zusatz = prijavljeni račun dodaje način prijave · konten = prijava na drugi račun radi spajanja (C5b)
type OAuthWartet = { art: CodeArt | "zusatz" | "konten"; anbieter: OAuthAnbieter; zeit: number };
const OAUTH_KEY = "wieweit-oauth";
// s kojeg se pružatelja igrač upravo vratio (za poruku u KontoHinweis); postavlja oauthRueckkehr
let oauthZuletzt: OAuthAnbieter = "google";
export const oauthAnbieter = (): OAuthAnbieter => oauthZuletzt;

// greška u adresi pri učitavanju stranice (Supabase je šalje u upitu i u hashu) – pročitati prije nego što je klijent obradi
const START_FEHLER = (() => {
  if (typeof window === "undefined") return null;
  const q = new URLSearchParams(window.location.search);
  const h = new URLSearchParams(window.location.hash.replace(/^#/, ""));
  const lies = (k: string) => q.get(k) ?? h.get(k);
  const error = lies("error");
  if (!error) return null;
  return { error, code: lies("error_code") ?? "", text: lies("error_description") ?? "" };
})();

function oauthMerken(w: OAuthWartet | null) {
  try {
    if (w) localStorage.setItem(OAUTH_KEY, JSON.stringify(w));
    else localStorage.removeItem(OAUTH_KEY);
  } catch {}
}
function oauthLesen(): OAuthWartet | null {
  try {
    const w = JSON.parse(localStorage.getItem(OAUTH_KEY) ?? "null") as OAuthWartet | null;
    if (w && Date.now() - w.zeit < 15 * 60 * 1000) return w;
  } catch {}
  oauthMerken(null);
  return null;
}
// povratak na istu stranicu, bez upita (adresa mora biti u Supabase → URL Configuration → Redirect URLs)
const oauthZiel = () => window.location.origin + window.location.pathname;

function altMerken(s: { refresh_token: string; user: { id: string } }) {
  try {
    localStorage.setItem(ALT_KEY, JSON.stringify({ refresh_token: s.refresh_token, uid: s.user.id }));
  } catch {}
}

// dodir na „Mit Google anmelden“: preglednik odlazi na Google (funkcija se pri uspjehu ne vraća na ovu stranicu)
export async function oauthStarten(anbieter: OAuthAnbieter): Promise<void> {
  await sitzung();
  const { data } = await sb().auth.getSession();
  const s = data.session;
  const redirectTo = oauthZiel();
  if (s?.user.is_anonymous) {
    oauthMerken({ art: "verbinden", anbieter, zeit: Date.now() });
    const { error } = await sb().auth.linkIdentity({ provider: anbieter, options: { redirectTo } });
    if (!error) return;
    // povezivanje nije moguće (npr. isključeno u Supabaseu): obična prijava, vožnje gosta spajaju se nakon povratka
    altMerken(s);
  }
  oauthMerken({ art: "anmelden", anbieter, zeit: Date.now() });
  const { error } = await sb().auth.signInWithOAuth({ provider: anbieter, options: { redirectTo } });
  if (error) {
    oauthMerken(null);
    throw authFehler(error);
  }
}

// pri otvaranju igre (KontoHinweis): je li ovo povratak s Googlea i kako je završio
// verbunden = gost je postao račun · angemeldet = prijava na postojeći račun bez vožnji za spajanje ·
// unterwegs = račun već postoji, preglednik ide još jednom na Google (prijava) · fehler · null = ništa za javiti
export async function oauthRueckkehr(): Promise<OAuthStand> {
  const w = oauthLesen();
  if (!w) return null;
  oauthZuletzt = w.anbieter === "apple" ? "apple" : "google";
  await sitzung();
  const { data } = await sb().auth.getSession();
  const s = data.session;
  // adresa bez ostataka prijave
  try {
    const url = new URL(window.location.href);
    ["error", "error_code", "error_description"].forEach((k) => url.searchParams.delete(k));
    if (/(^#|&)(error|access_token)=/.test(url.hash)) url.hash = "";
    window.history.replaceState(window.history.state, "", url.toString());
  } catch {}
  const f = START_FEHLER;
  if (w.art === "konten") {
    oauthMerken(null);
    return kontenAbschliessen(!f && s && !s.user.is_anonymous ? s : null, !!f && f.error !== "access_denied");
  }
  if (!f) {
    oauthMerken(null);
    if (!s || s.user.is_anonymous) return null; // odustao prije Googlea (tipka „natrag“)
    if (w.art === "verbinden") return "verbunden";
    if (w.art === "zusatz") {
      // novi način prijave je na računu tek ako ga server pokazuje (tipka „natrag“ kod pružatelja ne ostavlja grešku)
      const wege = await anmeldewegeLaden().catch(() => [] as Anmeldeweg[]);
      return wege.includes(w.anbieter) ? "verbunden" : null;
    }
    // spajanje vožnji, poruku i osvježavanje preuzima Spiel.tsx (zusammenfuehren), ako ima što spojiti
    let alt = false;
    try {
      alt = !!localStorage.getItem(ALT_KEY);
    } catch {}
    return alt ? null : "angemeldet";
  }
  const vorhanden = f.code === "identity_already_exists" || /already|exists|registered/i.test(`${f.code} ${f.text}`);
  if (w.art === "verbinden" && vorhanden && s?.user.is_anonymous) {
    // Google-račun već ima račun u igri → prijava na njega; vožnje gosta spajaju se nakon povratka
    altMerken(s);
    oauthMerken({ art: "anmelden", anbieter: w.anbieter, zeit: Date.now() });
    const { error } = await sb().auth.signInWithOAuth({ provider: w.anbieter, options: { redirectTo: oauthZiel() } });
    if (!error) return "unterwegs";
    try {
      localStorage.removeItem(ALT_KEY);
    } catch {}
  }
  oauthMerken(null);
  if (w.art === "zusatz" && vorhanden && s && !s.user.is_anonymous) return "vorhanden"; // pitanje o spajanju postavlja KontoHinweis
  return f.error === "access_denied" ? null : "fehler"; // access_denied = igrač je na Googleu odustao
}

// odjava: na ovom uređaju igra dalje anonimno (nova anonimna sesija pri sljedećem pozivu)
export async function abmelden(): Promise<void> {
  await sb().auth.signOut();
  sitzungP = null;
  testerFuer = null;
  testmodusSetzen(false);
}

// ---------- Fahrgast (Sprint 02e, odluke Kresimira 18. 11. 2026) ----------
// Skriveni ID je UUID korisnika (nikad se ne prikazuje); javno ime je Spitzname ili „Fahrgast-“ + 8 znamenki.
// Profil igrač samo čita (RLS); mijenja ga Edge Function (provjera imena i mjesta).
export type Profil = {
  fahrgast_nr: string;
  spitzname: string | null;
  heimat_station: string | null;
  heimat_ort: string | null;
  heimat_region: string | null; // „DE|BW“
  online_zeigen?: boolean; // Sprint 18 (L4): oznaka „online“ za Mitspieler, zadano isključeno
  statistik_privat?: boolean; // Sprint 37-03: detaljna statistika skrivena od drugih
  ui_sprache?: string | null; // 44-05: jezik sučelja (null = jezik igre)
  igra?: string | null; // 77-08: izabrana igra (Fahrgast)
  spiele?: string[] | null; // 44-05: glavne igre igrača redom, do 3 (null = zadana igra)
};
// Sprint 29 (odluka Kresimira 24. 11. 2026): zadano ime „Gast-“ + zadnjih 6 znamenki (u bazi ostaje 8)
export const zadanoIme = (nr: string) => `Gast-${nr.slice(-6)}`;
export const anzeigeName = (p: Pick<Profil, "fahrgast_nr" | "spitzname">) => p.spitzname || zadanoIme(p.fahrgast_nr);

export async function profilLaden(): Promise<Profil | null> {
  await sitzung();
  const { data: s } = await sb().auth.getSession();
  const uid = s.session?.user.id;
  if (!uid) return null;
  const { data, error } = await sb()
    .from("profiles")
    .select("*") // Sprint 37-03: i statistik_privat (bez migracije stupca nema – zato *)
    .eq("id", uid)
    .maybeSingle();
  if (error) throw dbFehler(error, 0); // 65-01: bez sirovog teksta
  if (data) onlineMerken(!!(data as Profil).online_zeigen);
  return (data as Profil | null) ?? null;
}

// šalju se samo polja koja se mijenjaju; null vraća na zadano (Fahrgast-broj, Zuhause)
export const profilSpeichern = (p: Partial<Omit<Profil, "fahrgast_nr">>) => rufen<Profil>({ aktion: "profil", ...p });

export type MeineFahrt = {
  spiel: string; // Sprint 12 / 77-08: igra vožnje (journeys.igra)
  datum: string;
  origin: string;
  destination: string;
  hin_completed_at: string;
  superseded_at: string | null;
  hin_result: Ende;
};

// vlastite vožnje sa servera (RLS: samo svoje) – za bilancu putnika i Fahrtenbuch (06a).
// Sprint 12: vožnje SVIH liga (polje spiel); bilanca filtrira na aktivnu ligu, Fahrtenbuch pokazuje sve.
export async function meineFahrten(): Promise<MeineFahrt[]> {
  await sitzung();
  const { data, error } = await sb()
    .from("journeys")
    .select("origin, destination, hin_completed_at, superseded_at, hin_result, igra, daily_offers(game_date)") // 77-08: vožnja pamti igru
    .order("hin_completed_at");
  if (error) throw dbFehler(error, 0);
  // ugniježđeni redak (daily_offers) dolazi kao objekt ili niz
  type Of = { game_date: string };
  const angebot = (r: Record<string, unknown>): Of | null => {
    const d = r.daily_offers as Of | Of[] | null;
    return Array.isArray(d) ? (d[0] ?? null) : d;
  };
  return (data ?? []).map((r: Record<string, unknown>) => {
    const datum = angebot(r)?.game_date ?? "";
    return {
      spiel: (r.igra as string | undefined) ?? SPIEL_ID,
      datum,
      origin: r.origin as string,
      destination: r.destination as string,
      hin_completed_at: r.hin_completed_at as string,
      superseded_at: (r.superseded_at as string | null) ?? null,
      hin_result: r.hin_result as Ende,
    };
  });
}

// 06a: ima li igrač pravo na detalje starijih vožnji (samo prikaz; server provjerava sam)
export async function meinArchiv(): Promise<boolean> {
  await sitzung();
  const { data, error } = await sb().rpc("mein_archiv");
  if (error) return false; // migracija 06a još nije pokrenuta → kao bez prava
  return data === true;
}

// ---------- 06b: Abo i proba (odluke Kresimira 20. 11. 2026) – samo prikaz; prava provjeravaju baza i server ----------
export type AboStatus = {
  angemeldet: boolean;
  abo: { status: string; plan: "monat" | "jahr" | null; bis: string | null; gekuendigt_zum: string | null; aktiv: boolean; quelle: string; widerruf_bis?: string | null; bezahlt_bis?: string | null } | null; // 105-02: pun povrat do (14 dana)
  probe: { regio: string | null; seit: string; bis: string | null; aktiv: boolean } | null;
  probe_moeglich: boolean;
  heimat: string | null;
  heimat_regio: string | null;
  fahrtenbuch: boolean;
  premium: boolean;
  spiele: string[]; // stari premium popis igara (Regio, ukinut u Sprintu 60) – baza ga još vraća
  familie?: Familie | null; // Sprint 104: Family Abo (null = igrač nije u obitelji)
  umfang?: { fahrscheine: number; gruppe: number; ligen: number }; // 105-02: što pretplata daje (brojevi iz postavki)
};

// Sprint 104 (23. 12. 2026): Family Abo – do 4 računa, 2 × Solo; svatko svoje (Fahrscheini, napredak, lige)
export type Familie = {
  id: string; // samo za preuzimanje plaćanja (Paddle custom_data) – nikad se ne pokazuje
  ja_platitelj: boolean;
  kod: string | null; // pozivni kod (samo platitelj)
  platitelj: string | null; // nadimak platitelja
  aktiv: boolean;
  plan: "monat" | "jahr" | null;
  bis: string | null;
  gekuendigt_zum: string | null;
  status: string | null;
  max: number;
  clanovi: { nr: number; ime: string | null; platitelj: boolean; ja: boolean }[];
};
export type FamilieEinladung = { platitelj: string | null; clanova: number; max: number; aktiv: boolean; vec_clan: boolean; druga: boolean } | { fehler: string };
export const familieMoja = () => rpc<Familie | null>("familie_moja");
export const familieEinladungInfo = (kod: string) =>
  rpc<FamilieEinladung>("familie_einladung_info", { p_kod: kod }).then((i) => ("fehler" in i ? { fehler: dbText(i.fehler) } : i));
export const familieBeitreten = (kod: string, ab16: boolean) => rpc<Familie>("familie_beitreten", { p_kod: kod, p_ab16: ab16 }); // 105-06: potvrda 16+
export const familieVerlassen = () => rpc<null>("familie_verlassen");
export const familieEntfernen = (nr: number) => rpc<Familie>("familie_entfernen", { p_nr: nr });
export const familieKodNeu = () => rpc<Familie>("familie_kod_neu");
// poziv u obitelj: karta pošiljatelja s ?familie=KOD (24. 12. 2026: ne „/“, preusmjeravanje kvari pregled poveznice)
export const familieLink = (kod: string) => `${window.location.origin}${startPfad()}?familie=${kod}`;

// null = migracija 06b još nije pokrenuta (ili nema veze)
export async function meinStatus(): Promise<AboStatus | null> {
  await sitzung();
  const { data, error } = await sb().rpc("mein_status");
  if (error) return null;
  return data as AboStatus;
}

// Sprint 37-05: proba (7 dana, postavka probe_tage)
export async function probeStarten(): Promise<AboStatus> {
  await sitzung();
  const { data, error } = await sb().rpc("probe_starten", {});
  if (error) throw dbFehler(error); // 44-02: kod probe:…
  return data as AboStatus;
}

// ID i e-pošta prijavljenog igrača (za Paddle checkout: custom_data.user_id)
export async function kaeufer(): Promise<{ uid: string; email: string } | null> {
  await sitzung();
  const { data } = await sb().auth.getSession();
  const u = data.session?.user;
  return u && !u.is_anonymous && u.email ? { uid: u.id, email: u.email } : null;
}

// privremene poveznice Paddle portala (otkaz jednim klikom, način plaćanja, pregled) – ne spremati
export const aboVerwalten = () => rufen<{ uebersicht: string; kuendigen: string | null; zahlungsart: string | null }>({ aktion: "abo_verwalten" });

// DSGVO: sve što server o igraču zna (profil, vožnje, odgovori, događaji) kao jedna JSON datoteka
// 105-03: sve što server čuva o igraču slaže baza (daten_export → spieler_daten); ovdje se dodaje samo ono što postoji jedino na uređaju
// (postavke, današnja igra). Prijava (wieweit-auth i sl.) ne ulazi u datoteku.
export async function datenExport(): Promise<Record<string, unknown>> {
  await sitzung();
  const { data, error } = await sb().rpc("daten_export");
  if (error) throw dbFehler(error, 0);
  const geraet: Record<string, unknown> = {};
  try {
    for (const k of Object.keys(localStorage).sort()) {
      // „daten“ = kopija podataka igre, isto za sve; Učenje je već u podacima s poslužitelja (105-04), a na uređaju može biti i od drugog igrača
      if (!k.startsWith("wieweit:") || k.startsWith("wieweit:daten:") || k.startsWith("wieweit:lernen")) continue;
      const v = localStorage.getItem(k) ?? "";
      try {
        geraet[k] = JSON.parse(v);
      } catch {
        geraet[k] = v;
      }
    }
  } catch {}
  return {
    spiel: "WieWeit? – Quiz (wieweit.com) – ein Spiel von dabrory.games", // texte:ignore – oznaka u izvozu podataka (DSGVO)
    ...((data ?? {}) as Record<string, unknown>),
    geraet,
  };
}

// briše korisnika i sve njegove podatke na serveru; uređaj zatim kreće kao novi anonimni putnik
// Test 24. 11. 2026: samo u Testmodusu (server provjerava WIEWEIT_TESTMODUS) – današnje vožnje svih liga i današnji bodovi
export const heuteLoeschen = () => rufen<{ geloescht: number }>({ aktion: "heute_loeschen" });

export async function kontoLoeschen(): Promise<void> {
  await rufen<{ geloescht: boolean }>({ aktion: "konto_loeschen" });
  try {
    await sb().auth.signOut({ scope: "local" });
  } catch {}
  sitzungP = null;
}

// ---------- Sprint 13: privatne lige i pozivnice (odluke Kresimira 20. 11. 2026) – sve preko funkcija baze ----------
async function rpc<T>(ime: string, args: Record<string, unknown> = {}): Promise<T> {
  await sitzung();
  const { data, error } = await sb().rpc(ime, args);
  // Sprint 37-04/05/06: kodovi fs:/gruppe:/bp:; 44-02: sve poruke baze za igrača su kodovi (dbText)
  if (error) throw dbFehler(error);
  return data as T;
}
// 45-02c2c: vlastita blokada (admin). 105-07: vidi je i gost; isti poziv donosi i nepročitane mjere (uklonjen nadimak, preimenovana liga)
export type Sperre = { stufe: "still" | "hart"; grund: string; bis: string | null };
export type Massnahme = { id: number; art: "spitzname" | "liga"; alt: string; neu: string | null };
export const meineMassnahmen = () => rpc<{ sperre: Sperre | null; neu: Massnahme[] }>("meine_massnahmen");
export const massnahmenGelesen = (ids: number[]) => rpc<null>("massnahmen_gelesen", { p_ids: ids });
export type LigaGrenzen = { erstellen: number; mitglied: number; mitglieder_pro_liga: number; premium: boolean };
export type MeineLiga = { id: string; name: string; basis: string; rolle: "besitzer" | "mitglied"; mitglieder: number; besitzer: string | null; code: string | null };
export type MeineLigen = { angemeldet: boolean; grenzen: LigaGrenzen; erstellt: number; ligen: MeineLiga[] };
export type EinladungInfo =
  | { fehler: string }
  | { art: "liga"; code: string; liga_id: string; name: string; von: string; mitglieder: number; voll: boolean; schon_dabei: boolean }
  | { art: "duell"; code: string };
export type LigaZeile = {
  user: string;
  name: string;
  ich: boolean;
  besitzer: boolean;
  gast: boolean;
  gefahren: boolean;
  radar: boolean;
  proz: number | null;
  km2: number | null;
  km: number | null;
  station: string | null;
  von: string | null;
  nach: string | null;
  fahrten?: number | null; // 87-09b: broj vožnji (zajednička / Interrail / ukupno)
};
export type LigaTabelle = {
  liga: { id: string; name: string; basis: string };
  datum: string;
  heute: string;
  premium: boolean;
  ich_besitzer: boolean;
  zeilen: LigaZeile[];
  spiel?: string; // Sprint 37-02 (dopuna): igra prikazanog dana
  spiele?: string[]; // igre toga dana (prvo glavna igra lige)
};
export const meineLigen = () => rpc<MeineLigen>("meine_ligen");
export const ligaErstellen = (name: string) => rpc<{ id: string; code: string }>("liga_erstellen", { p_name: name });
// 44-02: einladung_info vraća grešku kao podatak ({ fehler: "einladung:…" }) – i ona kroz dbText
export const einladungInfo = (code: string) =>
  rpc<EinladungInfo>("einladung_info", { p_code: code }).then((i) => ("fehler" in i ? { fehler: dbText(i.fehler) } : i));
export const ligaBeitreten = (code: string) => rpc<{ liga_id: string; neu: boolean }>("liga_beitreten", { p_code: code });
export const ligaVerlassen = (liga: string) => rpc<null>("liga_verlassen", { p_liga: liga });
export const ligaVerwalten = (liga: string, aktion: "umbenennen" | "link_neu" | "entfernen" | "zulassen", wert?: string) =>
  rpc<{ name?: string; code?: string }>("liga_verwalten", { p_liga: liga, p_aktion: aktion, p_wert: wert ?? null });
// 25. 12. 2026: uklonjeni članovi (samo organizator) – povratak poveznicom tek nakon „zulassen“
export const ligaEntfernte = (liga: string) => rpc<{ user: string; name: string }[]>("liga_entfernte", { p_liga: liga });
export const ligaTabelle = (liga: string, datum?: string, spiel?: string | null) =>
  rpc<LigaTabelle>("liga_tabelle", { p_liga: liga, p_datum: datum ?? null, ...(spiel ? { p_spiel: spiel } : {}) });
// Sprint 37-02 (odluka Kresimira 25. 11. 2026): stanje dana po ligi i statistika lige (server reže po razini)
export type LigaHeute = Record<
  string,
  {
    gefahren: number;
    mitglieder: number;
    ich_gefahren: boolean;
    ich_platz: number | null;
    // dopuna 4 (redak lige): tvoj % danas, mjesto jučer, mjesto u mjesecu, tko vodi danas
    ich_proz?: number | null;
    platz_gestern?: number | null;
    monat_platz?: number | null;
    vorne?: { name: string; proz: number; ich: boolean } | null;
  }
>;
export type LigaStatZeile = {
  user: string;
  name: string;
  ich: boolean;
  tage: number;
  schnitt: number | null;
  beste: number | null;
  siege: number;
  serie: number;
  serie_max: number;
};
export type LigaStatistik = {
  zeitraum: "monat" | "alle";
  von: string | null;
  tage: number;
  mitglieder: LigaStatZeile[];
  rekord: { name: string; proz: number; tag: string } | null;
  spiel?: string; // dopuna 37-02: igra statistike
  spiele?: string[]; // igre koje su članovi vozili u razdoblju (prvo Bundesliga)
  heute?: string;
  fahrten?: [string, string, string, string, number][]; // dopuna 3: [igrač, dan, od, do, km] – karta lige
};
export const meineLigenHeute = () => rpc<LigaHeute>("meine_ligen_heute");
// dopuna 5 (odluke Kresimira 25. 11. 2026): odgovori člana u tablici dana – samo Konto; Konto samo danas, Abo svi dani;
// danas tek nakon vlastite vožnje (server provodi pravila i javlja kod: liga_antworten_konto / _nur_heute / _erst_fahren)
export type LigaAntwort = {
  pos: number;
  frage: string;
  eingabe: string;
  antwort: string | null;
  fahrzeug: string | null;
  km: number;
  anteil: number | null;
  gleich: boolean;
  // dopuna 6 (25. 11. 2026): usporedba na istom pitanju – bez migracije 20261125235000 nema ih
  liga_platz?: number;
  liga_n?: number;
  liga_beste?: { antwort: string; km: number } | null;
  haeufigste?: { antwort: string; anteil: number } | null;
  ohne?: number | null;
};
export type LigaAntworten = { von: string; nach: string; antworten: LigaAntwort[] };
export const ligaAntworten = (liga: string, user: string, datum: string, spiel?: string | null) =>
  rpc<LigaAntworten>("liga_antworten", { p_liga: liga, p_user: user, p_datum: datum, ...(spiel ? { p_spiel: spiel } : {}) });
export const ligaStatistik = (liga: string, spiel?: string | null) =>
  rpc<LigaStatistik>("liga_statistik", { p_liga: liga, ...(spiel ? { p_spiel: spiel } : {}) });
// ---------- Sprint 18: Freundesligen – Mitspieler, blokiranje, online (odluke Kresimira 22. 11. 2026, L2–L5) ----------
export type Mitspieler = {
  user: string;
  name: string;
  gast: boolean;
  heimat_station: string | null;
  heimat_ort: string | null;
  ligen: { id: string; name: string }[]; // zajedničke lige (prazno: blokiran, više nije u mojim ligama)
  blockiert: boolean;
  online: boolean; // samo ako je igrač to uključio i bio aktivan zadnjih 5 minuta
};
export type MeineMitspieler = { online_zeigen: boolean | null; mitspieler: Mitspieler[] };
export const meineMitspieler = () => rpc<MeineMitspieler>("meine_mitspieler");
export const spielerBlockieren = (user: string) => rpc<null>("spieler_blockieren", { p_user: user });
export const spielerEntblocken = (user: string) => rpc<null>("spieler_entblocken", { p_user: user });
// Sprint 37-03 (odluke Kresimira 25. 11. 2026): kartica igrača – server reže po razini (gast/konto/abo), blizini i privatnosti
export type SpielerKarteDaten = {
  user: string;
  name: string;
  ich: boolean;
  gast: boolean;
  sicht: "gast" | "konto" | "abo";
  stufe: BahnStufe | null;
  abzeichen: AbzeichenInfo[];
  duell: DuellWertung;
  ligen: { id: string; name: string }[];
  blockiert: boolean;
  duell_offen: string | null;
  bahnpunkte?: number | null;
  heimat?: string | null;
  heimat_station?: string | null;
  h2h?: { s: number; r: number; n: number } | null;
  heute?: { von: string; nach: string; station: string | null; km: number | null; radar: boolean; proz: number | null } | null;
  privat: boolean;
  details?: { fahrten: number; schnitt: number | null; beste: number | null; treffer: number | null; thema: { bereich: string; n: number; r: number } | null } | null;
};
export const spielerKarte = (user: string) => rpc<SpielerKarteDaten>("spieler_karte", { p_user: user });
export const statistikPrivatEinstellen = (an: boolean) => rpc<boolean>("statistik_privat_einstellen", { p_an: an });
// 44-05: jezik sučelja i igre igrača (Fahrgast → Sprache); baza provjerava (najviše 3, samo postojeće glavne igre)
// 68-05: jezik pitanja u profil (duel, grupe, statistika u bazi ga čitaju preko anzeige_sprache)
// 16. 12. 2026: samo tri igre u profil (jezik sučelja ostaje) – otvorena nacionalna igra promijenila trojku
export const spieleSetzen = (spiele: string[]) => rpc<string[]>("spiele_setzen", { p_spiele: spiele });
export const sprachenEinstellen = (ui: string | null, spiele: string[]) =>
  rpc<{ ui_sprache: string | null; spiele: string[] }>("sprachen_einstellen", { p_ui: ui, p_spiele: spiele });
export const SPIELER_GEAENDERT = "wieweit:spieler-geaendert"; // blokada iz kartice – popis Mitspieler se osvježi
// online: igra javlja „tu sam“ samo ako je igrač oznaku uključio (oznaka zapamćena na uređaju – bez nepotrebnih poziva)
const ONLINE_KEY = "wieweit:online";
function onlineMerken(an: boolean) {
  try {
    localStorage.setItem(ONLINE_KEY, an ? "1" : "0");
  } catch {}
}
export async function onlineEinstellen(an: boolean): Promise<boolean> {
  const r = await rpc<boolean | null>("online_einstellen", { p_an: an });
  onlineMerken(!!r);
  return !!r;
}
export function onlineMelden(): void {
  try {
    if (localStorage.getItem(ONLINE_KEY) !== "1") return;
  } catch {
    return;
  }
  rpc<null>("online_melden").catch(() => {});
}

// poveznica pozivnice (radi lokalno, u kućnoj mreži i online; kasnije ljepše /liga/<kod> preko Workera)
// 44-04: poveznica vodi u igru lige (/de/?einladung=…); stare poveznice /?einladung=… preusmjerava Worker (upit ostaje)
export const einladungsLink = (code: string) => `${window.location.origin}${startPfad()}?einladung=${code}`;


// ---------- Sprint 19: Duell (odluke Kresimira 20. i 22. 11. 2026) – sve preko funkcija baze duell_* ----------
// Rješenje pitanja ne stiže prije odgovora (duell_frage bez „richtig“); vrijeme (20 s) mjeri server.
// Sprint 30: tema duela = grupa Kataloga „01“…„24“ (stara područja ostaju za stara/testna pitanja)
export type DuellBereich = string;
export type DuellStatus = "angefragt" | "angebot" | "offen" | "laeuft" | "beendet" | "abgelaufen" | "abgelehnt" | "zurueckgezogen" | "abgebrochen";
export type DuellErgebnis = "sieg" | "niederlage" | "remis" | null;
export type DuellSchritt =
  | { schritt: "annehmen" | "bestaetigen" | "warten" | "fertig" }
  | { schritt: "waehlen"; runde: number; angebot: DuellBereich[]; weiche?: boolean } // 85: weiche = izazivač smije izabrati Skretnicu
  // 91-03: vorab = vrsta i sve teme na početku (themen = teme jezika duela, anzahl = koliko ih se bira)
  | { schritt: "waehlen"; runde: number; vorab: true; themen: DuellBereich[]; anzahl: number; weiche?: boolean; angebot?: undefined }
  | { schritt: "frage"; runde: number; pos: number; bereich: DuellBereich }
  | { schritt: "weiche" }; // 85: igrač igra Skretnicu
// variante (106-09): u pregledu Duella ocjena vrste koju je igrač zadnju završio (Skretnica ima svoju)
export type DuellWertung = { rating: number; duelle: number; siege: number; remis: number; niederlagen: number; variante?: "klassisch" | "weiche" };
export type DuellListeZeile = {
  id: string;
  art: "liga" | "zufall" | "offen";
  status: DuellStatus;
  runde: number;
  liga: string | null;
  gegner: { user: string; name: string } | null;
  dran: boolean;
  schritt: DuellSchritt["schritt"];
  frist: string | null;
  punkte_ich: number;
  punkte_gegner: number | null;
  ergebnis: DuellErgebnis;
  elo_diff: number | null;
  erstellt: string;
  beendet: string | null;
  variante?: "klassisch" | "weiche"; // 85
};
export type MeineDuelle = {
  grenzen: { gleichzeitig: number; aktiv: number; premium: boolean };
  wertung: DuellWertung;
  dran: number;
  suche: boolean;
  duelle: DuellListeZeile[];
};
export type DuellRundeFrage = {
  frage: string;
  typ: "dazu" | "nicht_dazu";
  antworten: { text: string; richtig: boolean; erklaerung: string }[];
  meine: number | null;
  gegner: number | null;
};
export type DuellRunde = {
  nr: number;
  bereich: DuellBereich;
  n?: number; // 91-03: pitanja u rundi (stari dueli 3)
  eroeffner_ich: boolean;
  ich: boolean[];
  gegner: boolean[] | null; // null = skriveno dok ne odigram tu rundu
  fragen: DuellRundeFrage[] | null; // pregled tek kad sam odigrao rundu
};
export type DuellDetail = {
  id: string;
  art: "liga" | "zufall" | "offen";
  status: DuellStatus;
  modus?: "ganz" | "runden"; // Sprint 30: „runden“ = oba online, izmjena po rundama
  runde?: number;
  runden_n?: number; // 91-03: broj rundi (stari dueli 5)
  liga: string | null;
  ich: { name: string; rating: number };
  gegner: { user: string; name: string; rating: number } | null;
  ich_eroeffne_runde_1: boolean;
  schritt: DuellSchritt;
  frist: string | null;
  angebot_bis: string | null;
  punkte_ich: number;
  punkte_gegner: number | null; // null = skriveno dok oba ne završe
  ergebnis: DuellErgebnis;
  elo_vorher: number | null;
  elo_nachher: number | null;
  erstellt: string;
  beendet: string | null;
  runden: DuellRunde[];
  variante?: "klassisch" | "weiche"; // 85
  weiche_bereiche?: string[] | null;
};
export type DuellFrage =
  | {
      schritt: DuellSchritt;
      runde: number;
      pos: number;
      bereich: DuellBereich;
      frage: string;
      typ: "dazu" | "nicht_dazu";
      schwierigkeit: string | null;
      antworten: string[];
      sekunden: number | null; // null = bez vremenskog ograničenja (odluka 23. 11. 2026)
    }
  | { schritt: DuellSchritt; duell: DuellDetail };
export type DuellAntwort = {
  runde: number;
  pos: number;
  richtig: boolean;
  zu_spaet: boolean;
  deine: number | null;
  richtige: number;
  erklaerungen: string[];
  schritt: DuellSchritt;
  punkte_ich: number;
};
export type DuellTag = { id: string; tag: string; gegner: string; punkte_ich: number; punkte_gegner: number; ergebnis: Exclude<DuellErgebnis, null> };

// nakon svake radnje u duelu: oznaka „Du bist dran“ u navigaciji se osvježi
export const DUELL_EVENT = "wieweit:duell";
const duellGeaendert = <T,>(p: Promise<T>) =>
  p.then((r) => {
    if (typeof window !== "undefined") window.dispatchEvent(new Event(DUELL_EVENT));
    return r;
  });

// Varijanta C (25. 11. 2026): otvoriti prikaz Duell – određeni duel (id) ili odmah traženje protivnika (suchen).
// Sprint 37-03: ovdje (ne u Duell.tsx), da ga kartica igrača može koristiti bez kružnog uvoza
export type DuellOeffnen = { id?: string; suchen?: boolean };
export const DUELL_OEFFNEN = "wieweit:duell-oeffnen";
export const duellOeffnen = (o: DuellOeffnen) => window.dispatchEvent(new CustomEvent<DuellOeffnen>(DUELL_OEFFNEN, { detail: o }));
export const meineDuelle = () => rpc<MeineDuelle>("meine_duelle");
// 90-09: jezik duela igrača (jezik sučelja → osnovni jezik izvora duela) – redak „Duel: {zastava} {jezik}“
export const meinDuellJezik = () => rpc<{ jezik: string; ui: string | null } | null>("mein_duell_jezik");
// Sprint 37-01 (odluka Kresimira 25. 11. 2026): profil, statistika i ljestvica – server vraća samo ono što razina (gast/konto/abo) smije
export type DuellStufe = "gast" | "konto" | "abo";
export type DuellThemaStat = { bereich: string; n: number; r: number };
export type DuellGegnerStat = { user: string; name: string; s: number; r: number; n: number; rolle: "lieblings" | "angst" | null };
export type DuellProfil = {
  stufe: DuellStufe;
  wertung: DuellWertung;
  platz?: number | null;
  rangliste_fehlt?: number;
  quote?: number | null; // 0…1
  zeit_ms?: number | null;
  serie?: number;
  serie_max?: number;
  rating_max?: number;
  perfekt?: number;
  perfekt_duelle?: number;
  verlauf?: number[];
  themen?: DuellThemaStat[];
  gegner?: DuellGegnerStat[];
};
export type DuellGegnerProfil = { fremd: true; wertung: DuellWertung; thema: DuellThemaStat | null; h2h: { s: number; r: number; n: number } };
export type DuellRangZeile = { platz: number; user?: string; name: string; rating: number; ich: boolean };
export type DuellRangliste = {
  gast?: boolean;
  liste?: DuellRangZeile[];
  ich?: { platz: number; rating: number } | null;
  gesamt?: number;
  min?: number;
  ligen?: { id: string; name: string }[];
  suche?: boolean; // lista su pogoci traženja (do 20), ne top 10
};
export const duellProfil = () => rpc<DuellProfil>("duell_profil");
export const duellGegnerProfil = (user: string) => rpc<DuellGegnerProfil>("duell_profil", { p_user: user });
export const duellRangliste = (liga: string | null, suche?: string) =>
  rpc<DuellRangliste>("duell_rangliste", { ...(liga ? { p_liga: liga } : {}), ...(suche && suche.trim().length >= 2 ? { p_suche: suche.trim() } : {}) });
export const duellDetail = (duell: string) => rpc<DuellDetail>("duell_detail", { p_duell: duell });
export const duellHerausfordern = (user: string) => duellGeaendert(rpc<string>("duell_herausfordern", { p_user: user }));
export const duellAnnehmen = (duell: string) => duellGeaendert(rpc<DuellDetail>("duell_annehmen", { p_duell: duell }));
export const duellAblehnen = (duell: string) => duellGeaendert(rpc<null>("duell_ablehnen", { p_duell: duell }));
// 91-04: traženje protivnika (duell_suchen, duell_bestaetigen, duell_suche_beenden) uklonjeno – red čekanja (duellRed)
export const duellOffenErstellen = () => duellGeaendert(rpc<string>("duell_offen_erstellen"));
// 91-02 (Kresimir 15. 12. 2026): red čekanja – do 3 najstarija završena duela drugih igrača (ime autora, vrsta; bez tema i rezultata)
export type DuellRedZeile = { id: string; name: string; variante: "klassisch" | "weiche" };
export const duellRed = () => rpc<DuellRedZeile[]>("duell_red");
export const duellRedPrihvatiti = (duell: string) => duellGeaendert(rpc<string>("duell_red_prihvatiti", { p_duell: duell }));
// 91-03: klasični duel – sve teme na početku
export const duellThemenWaehlen = (duell: string, themen: DuellBereich[]) =>
  duellGeaendert(rpc<DuellFrage>("duell_themen_waehlen", { p_duell: duell, p_themen: themen }));
// Sprint 28 (E3): izazov poveznicom (…/?duell=KOD)
export const duellLinkErstellen = () => duellGeaendert(rpc<{ duell: string; code: string }>("duell_link_erstellen"));
export const duellLinkCode = (duell: string) => rpc<string | null>("duell_link_code", { p_duell: duell });
export const duellLinkAnnehmen = (code: string) => duellGeaendert(rpc<string>("duell_link_annehmen", { p_code: code }));
export const duellLinkUrl = (code: string) => `${typeof window !== "undefined" ? window.location.origin : "https://wieweit.com"}${startPfad()}?duell=${code}`; // 44-04
export const duellRundeWaehlen = (duell: string, bereich: DuellBereich) =>
  rpc<DuellFrage>("duell_runde_waehlen", { p_duell: duell, p_bereich: bereich });
export const duellFrage = (duell: string) => rpc<DuellFrage>("duell_frage", { p_duell: duell });
export const duellAntworten = async (duell: string, runde: number, pos: number, antwort: number | null) => {
  const r = await rpc<DuellAntwort>("duell_antworten", { p_duell: duell, p_runde: runde, p_pos: pos, p_antwort: antwort });
  return r.schritt.schritt === "frage" ? r : duellGeaendert(Promise.resolve(r)); // 106-09: tek kad više nema pitanja
};
export const duellDran = () => rpc<number>("duell_dran");
// ---------- Sprint 85 (Kresimir 12. 12. 2026): Skretnica (Weiche) – tvrdnja točno / netočno, 90 s, netočno −5 s; vrijeme i provjera na serveru ----------
export type WeicheLetzte = { richtig: boolean; aussage_richtig: boolean; richtige: string | null } | null;
export type WeicheZug =
  | {
      ende: false;
      letzte: WeicheLetzte;
      pos: number;
      bereich: DuellBereich;
      frage: string;
      antwort: string;
      sekunden: number;
      strafe_s: number;
      richtig_n: number;
      fehler_n: number;
    }
  | { ende: true; letzte?: WeicheLetzte; richtig_n?: number; fehler_n?: number; duell: DuellDetail };
export type WeicheAussage = {
  pos: number;
  bereich: DuellBereich;
  frage: string;
  antwort: string;
  aussage_richtig: boolean;
  richtige: string | null;
  erklaerung: string | null;
  ich: boolean | null;
  gegner: boolean | null;
};
export type WeicheDetail = {
  bereiche: string[];
  ich?: { richtig: number; fehler: number };
  gegner?: { richtig: number; fehler: number } | null;
  aussagen: WeicheAussage[];
};
export const weicheStarten = (duell: string, bereiche: string[]) =>
  duellGeaendert(rpc<WeicheZug>("weiche_starten", { p_duell: duell, p_bereiche: bereiche }));
// 106-09: oznake i popis se osvježavaju tek na kraju igre, ne nakon svake tvrdnje
export const weicheZug = async (duell: string, antwort: boolean | null) => {
  const r = await rpc<WeicheZug>("weiche_zug", { p_duell: duell, p_antwort: antwort });
  return r.ende ? duellGeaendert(Promise.resolve(r)) : r;
};
export type WeicheProfil = {
  wertung: DuellWertung;
  best: number | null;
  schnitt: number | null;
  quote: number | null;
  rangliste: { platz: number; name: string; rating: number; ich: boolean }[];
  rangliste_min: number;
};
export const weicheProfil = () => rpc<WeicheProfil>("weiche_profil");
export const weicheDetail = (duell: string) => rpc<WeicheDetail>("weiche_detail", { p_duell: duell });
export const duellFahrtenbuch = (von: string, bis: string) => rpc<DuellTag[]>("duell_fahrtenbuch", { p_von: von, p_bis: bis });
// ---------- Sprint 19c: nakon duela (odluka Kresimira 23. 11. 2026) – Revanche, poziv u Freundesligu iz duela ----------
export type EinladbareLigen = { angemeldet: boolean; gemeinsam: boolean; ligen: { id: string; name: string; eingeladen: boolean }[] };
export type LigaDirektEinladung = { id: string; liga: string; von: string; mitglieder: number; aus_duell: boolean };
// ---------- Sprint 37-04: Fahrscheine (odluke Kresimira 24./25. 11. 2026) – dodjela, trošenje i povrat računa baza ----------
export type FahrscheinPosten = { art: "frei" | "abo" | "paket"; gruppe?: boolean; anzahl: number; bis: string | null };
// Sprint 37-05: vremenski prozori (vrijeme u zoni igrača; „bis“ isključivo)
export type FensterId = "fruehzug" | "pendlerzug" | "mittagszug" | "feierabendzug";
export type Fenster = { id: FensterId; von: string; bis: string; art: "fahrten" | "gruppe"; wert: number };
export type FahrscheineStand =
  | { angemeldet: false }
  | {
      angemeldet: true;
      gesamt: number;
      frei: number;
      abo: number;
      paket: number;
      frei_max: number;
      start: number;
      frei_tage: number;
      ist_abo: boolean;
      posten: FahrscheinPosten[];
      // Sprint 37-05: osnova za vožnje (fenster = uhvaćen jutarnji prozor), grupni prozori
      heute: { fahrten: boolean; fenster?: FensterId | null; plus: number; mittagszug?: boolean; feierabendzug?: boolean; duell?: boolean };
      paket_menge: number;
      paket_kaufbar: boolean;
      // Sprint 37-05 (bez migracije 37-05 polja nema)
      gruppe?: { gesamt: number; frei: number; abo: number; paket: number; max: number; start: number; pro_karte: number };
      abo_monat?: number;
      abo_gruppe?: number;
      zone?: string;
      fenster?: Fenster[];
      monat?: { erhalten: number; verbraucht: number; gruppe_erhalten: number; gruppe_verbraucht: number };
      paket_gruppe?: number;
    };
export const fahrscheineStand = () => {
  void zoneMelden();
  return rpc<FahrscheineStand>("fahrscheine_stand");
};

// Sprint 37-05: vremenska zona prema IP adresi – Worker (/api/zone) je upisuje uz token igrača, jednom po učitavanju stranice.
// Lokalno (npm run mobil) Workera nema: zahtjev ne uspije i vrijedi Europe/Berlin.
let zoneGemeldet = false;
async function zoneMelden(): Promise<void> {
  if (zoneGemeldet || typeof window === "undefined" || !SERVER_AKTIV) return;
  zoneGemeldet = true;
  try {
    const { data } = await sb().auth.getSession();
    const token = data.session?.access_token;
    if (!token || data.session?.user?.is_anonymous) return;
    await fetch("/api/zone", { method: "POST", headers: { Authorization: `Bearer ${token}` } }); // texte:ignore – HTTP zaglavlje
  } catch {}
}

// ---------- Sprint 37-05: grupni izazov u Freundeslizi (odluke Kresimira 26. 11. 2026) – 1 karta = do 5 protivnika, bez povrata, bez Elo ----------
export type GruppeAngebot = {
  angemeldet: boolean;
  themen: string[];
  anzahl_themen: number;
  fragen_pro_thema: number;
  pro_karte: number;
  frist_h: number;
  gruppenfahrscheine: number;
  mitglieder: { user: string; name: string }[];
};
export type GruppeStatus = "wartet" | "offen" | "spielt" | "fertig" | "abgelehnt" | "abgelaufen";
export type GruppeZeile = {
  id: string;
  erstellt: string;
  status: "laeuft" | "beendet" | "abgelaufen";
  themen: string[];
  total: number;
  von: string;
  ich_herausforderer: boolean;
  n: number;
  fertig_n: number;
  mein_status: GruppeStatus;
  meine_frist: string | null;
  meine_punkte: number | null;
  mein_platz: number | null;
  dran: boolean;
};
export type GruppeTeilnehmer = {
  user: string;
  name: string;
  ich: boolean;
  rolle: "herausforderer" | "gast";
  status: GruppeStatus;
  punkte: number | null;
  zeit_ms: number | null;
  platz: number | null;
};
export type GruppeDetail = {
  id: string;
  liga_id: string;
  liga: string;
  von: string;
  ich_herausforderer: boolean;
  status: GruppeZeile["status"];
  erstellt: string;
  themen: string[];
  total: number;
  kosten: number | null;
  mein_status: GruppeStatus;
  meine_frist: string | null;
  beantwortet: number;
  teilnehmer: GruppeTeilnehmer[];
  fragen: // texte:ignore – naziv polja
    | {
        pos: number;
        thema: string;
        frage: string;
        richtige: string;
        meine: string | null;
        ergebnisse: { user: string; richtig: boolean | null; zeit_ms: number | null }[];
      }[]
    | null;
};
export type GruppeFrage =
  | { fertig: true; gruppe: GruppeDetail }
  | { fertig: false; pos: number; total: number; thema: string; frage: string; typ: "dazu" | "nicht_dazu"; antworten: string[]; sekunden: number | null };
export type GruppeAntwort = {
  pos: number;
  total: number;
  richtig: boolean;
  zu_spaet: boolean;
  deine: number | null;
  richtige: number;
  fertig: boolean;
  erklaerungen: string[];
};
export type GruppeStatistik = {
  premium: boolean;
  anzahl: number;
  zeilen: { user: string; name: string; ich: boolean; spiele: number; siege: number; treffer: number | null; zeit_s: number | null }[];
  themen: { thema: string; n: number; treffer: number }[];
};
export const gruppeAngebot = (liga: string) => rpc<GruppeAngebot>("gruppe_angebot", { p_liga: liga });
export const gruppeErstellen = (liga: string, gegner: string[], themen: string[]) =>
  duellGeaendert(rpc<string>("gruppe_erstellen", { p_liga: liga, p_gegner: gegner, p_themen: themen }));
export const gruppeFrage = (gruppe: string) => rpc<GruppeFrage>("gruppe_frage", { p_gruppe: gruppe });
export const gruppeAntworten = (gruppe: string, pos: number, antwort: number | null) =>
  rpc<GruppeAntwort>("gruppe_antworten", { p_gruppe: gruppe, p_pos: pos, p_antwort: antwort }).then((r) => {
    if (r.fertig && typeof window !== "undefined") window.dispatchEvent(new Event(DUELL_EVENT));
    return r;
  });
export const gruppeDetail = (gruppe: string) => rpc<GruppeDetail>("gruppe_detail", { p_gruppe: gruppe });
export const gruppeAblehnen = (gruppe: string) => duellGeaendert(rpc<null>("gruppe_ablehnen", { p_gruppe: gruppe }));
export const ligaGruppen = (liga: string) => rpc<{ premium: boolean; liste: GruppeZeile[] }>("liga_gruppen", { p_liga: liga });
export const ligaGruppenStatistik = (liga: string) => rpc<GruppeStatistik>("liga_gruppen_statistik", { p_liga: liga });
export const gruppeDran = () => rpc<number>("gruppe_dran");
export const duellRevanche = (duell: string) => duellGeaendert(rpc<string>("duell_revanche", { p_duell: duell }));
export const duellEinladbareLigen = (duell: string) => rpc<EinladbareLigen>("duell_einladbare_ligen", { p_duell: duell });
export const duellLigaEinladen = (duell: string, liga: string) => rpc<null>("duell_liga_einladen", { p_duell: duell, p_liga: liga });
export const meineLigaEinladungen = () => rpc<LigaDirektEinladung[]>("meine_liga_einladungen");
export const ligaEinladungAntworten = (id: string, ja: boolean) => rpc<{ liga_id: string | null }>("liga_einladung_antworten", { p_id: id, p_ja: ja });

// ---------- Sprint 20 / 37-06: Bahnpunkte i Erfolge (odluke Kresimira 26. 11. 2026) – računa baza, ovdje samo čitanje ----------
// razina igrača = „Stufe“ + broj; Erfolg = obitelj s razinama 1–8 (materijali Holz … Diamant), boja skupine, ikona
export type BahnStufe = { nr: number; ab: number; naechste?: { nr: number; ab: number } | null };
export type ErfolgGruppe = "fahren" | "wissen" | "karte" | "duell" | "gemeinsam" | "zuege" | "geheim";
export type AbzeichenInfo = { ikona: string; gruppe: string; stufe: number | null; name: string };
export type ErfolgFamilie = {
  id: string;
  gruppe: ErfolgGruppe;
  ikona: string;
  scope: "global" | "liga";
  spiel: string; // 'global' ili liga (Karte)
  geheim: boolean;
  verdeckt: boolean; // tajni, još nije otkriven
  name: string | null;
  text: string | null; // {n} = prag razine
  text_eins: string | null; // 37-07: tekst kad je prag 1
  hinweis: string | null;
  stufen: number[] | null;
  punkte: number[] | null;
  wert: number | null;
  stufe: number; // dosegnuta razina (0 = još nijedna)
  erreicht: { stufe: number; am: string }[];
  selten: Record<string, number> | null; // razina → % igrača
  teile?: AndenkenTeil[] | null; // 37-07: stavke zbirke (Andenken)
};
export type AndenkenTeil = { id: string; ikona: string; geheim: boolean; verdeckt: boolean; name: string | null; text: string | null; hinweis: string | null; anzahl: number | null; erreicht: string | null }; // anzahl: koliko puta (37-07b)
export type MeinFortschritt = {
  summe: number;
  guthaben: number;
  getauscht: number;
  stufe: BahnStufe;
  monat: number;
  pro_spiel: Record<string, number>;
  letzte: { spiel: string; quelle: string; punkte: number; am: string; erfolg: string | null; stufe: number | null }[];
  verlauf: { tag: string; quelle: string; punkte: number }[];
  tausch_liste: { art: "fahrschein" | "gruppe"; anzahl: number; punkte: number; am: string }[];
  familien: ErfolgFamilie[];
  spieler: number;
  abzeichen: string[];
  tausch: { fahrschein: number; gruppe: number; platz: number; platz_gruppe: number; tage: number; konto: boolean };
};
export type SpielerInfo = Record<string, { summe: number; stufe: BahnStufe; abzeichen: AbzeichenInfo[] }>;
export type LigaMonat = { monat: string; zeilen: { user: string; name: string; ich: boolean; punkte: number; stufe: BahnStufe }[] };
export type FahrtPunkte = {
  punkte: number;
  posten: { quelle: string; punkte: number }[];
  neue_erfolge: { id: string; ikona: string; gruppe: string; name: string; stufe: number | null; teil: boolean; punkte: number }[];
  summe: number;
  stufe: BahnStufe;
};
export const FORTSCHRITT_EVENT = "wieweit:fortschritt";
export const meinFortschritt = () => rpc<MeinFortschritt | null>("mein_fortschritt");
export const abzeichenSetzen = (liste: string[]) =>
  rpc<string[]>("abzeichen_setzen", { p_liste: liste }).then((r) => {
    if (typeof window !== "undefined") window.dispatchEvent(new Event(FORTSCHRITT_EVENT));
    return r;
  });
export const spielerInfo = (users: string[]) => rpc<SpielerInfo>("spieler_info", { p_users: users });
export const ligaMonat = (liga: string, monat?: string) => rpc<LigaMonat>("liga_monat", { p_liga: liga, p_monat: monat ?? null });
export const fahrtPunkte = (spiel: string, datum: string) => rpc<FahrtPunkte>("fahrt_punkte", { p_spiel: spiel, p_datum: datum });
// 37-06: Guthaben → besplatne karte (200 = 1 Fahrschein, 500 = 1 Gruppenfahrschein; iznosi iz admina)
// Sprint 37-08 (odluke Kresimira 26. 11. 2026): proslava – najviše jedna dnevno (najviša nova razina + „weitere“)
export type ErfolgNeuZeile = { id: string; name: string; gruppe: string; ikona: string; teil: boolean; seite: string; stufe: number | null; prag: number | null; text: string };
export type ErfolgeNeu = {
  feiern: boolean;
  anzahl: number; // 37-08b: broj novih Erfolga i stavki (po jedan redak)
  bis?: string;
  haupt?: ErfolgNeuZeile;
  liste?: ErfolgNeuZeile[]; // 37-08b: svi novi (najviša nova razina po Erfolgu), haupt je prvi
};
// Sprint 37-10 (odluke Kresimira 27. 11. 2026): statistika igrača – sve brojke iz baze; Konto dobiva samo pregled i Wissen ukratko
export type MeineStatistik = {
  stufe: "gast" | "konto" | "voll";
  probe_moeglich: boolean;
  spiel: string | null;
  spiele: string[];
  uebersicht: { fahrten: number; gesamt_km?: number; weiteste_d?: StatTag | null; bester_d?: StatTag | null; weiteste: number; erobert: number; karte: string; serie: number; laengste: number; geblitzt: number; schnitt: number; bester: number };
  wissen_kurz: { stark: string | null; schwach: string | null };
  kalender?: { d: string; proz: number; n: number }[];
  ligen?: { spiel: string; n: number; schnitt: number }[];
  tageszeit?: { morgen: number; mittag: number; abend: number; nacht: number };
  dauer_s?: number | null;
  beste?: { d: string; spiel: string; von: string; nach: string; km: number; proz: number }[];
  karte_info?: { spiel: string; proz: number; bahnhoefe: number; bahnhoefe_alle: number; laender: { bl: string; name?: string | null; proz: number }[]; /* 96-10: name = službena regija (IR karte) */ von: { id: string; n: number }[]; nach: { id: string; n: number }[] };
  serien?: { von: string; bis: string; tage: number }[];
  blitz?: { d: string; spiel: string; von: string; nach: string }[];
  verlauf?: { woche: string; ich: number; alle: number | null }[];
  besser_als?: number | null;
  wissen?: {
    bereiche: { bereich: string; n: number; anteil: number; leer: number; richtig?: number; gruppen?: { gruppe: string; n: number; anteil: number; richtig?: number }[] }[]; // 37-10b: grupe Kataloga; 37-12b: richtig = % točnih
    seltenste: { d: string; frage: string; antwort: string; share: number }[];
    fahrzeuge: Record<string, number>;
    zeit_s: number | null;
    gesamt: number;
    leer: number;
    verziehen: number;
  };
  // 37-12: Statistik v2
  vergleich?: { ueber: number; von: number; top10: number; top_von: number };
  fahrten_mehr?: { median: number; kuerzeste: number; ziel: number; median_proz?: number; schwaechste?: number };
  halt?: number[]; // 11 stupaca: 0–10 % … 90–100 % duljine rute, [10] = cilj
  wochentage?: { tag: number; km: number; proz?: number; n: number }[];
  antworten?: {
    gesamt: number; richtig: number; erste: number; versuche: number | null; einzig: number; gleich_schnitt: number | null;
    falsch?: number; ohne?: number; anerkannt?: number; // 37-12b
    meiste_km: { antwort: string; frage: string; km: number; d: string } | null;
    laengste: { antwort: string; frage: string; d: string } | null;
    schnellste: { antwort: string; frage: string; s: number; d: string } | null;
    fehler: { d: string; frage: string; text: string }[];
    buchstaben: { b: string; n: number }[];
  };
  positionen?: { pos: number; km: number; proz?: number; n: number }[]; // proz = % od najviše mogućih km
  // 37-12b
  tage14?: { d: string; ich: number; alle: number | null }[];
  stunden?: number[]; // 24 sata (zona igrača)
  raketen?: { n: number; letzte: { d: string; antwort: string; frage: string } | null; liste?: { d: string; antwort: string; frage: string }[] };
  einzig_liste?: { d: string; antwort: string; frage: string }[]; // 12:58: odgovori „nur du“
};
export type StatTag = { d: string; nr: number; spiel: string };
// 37-13: favoriti dana (Fahrtenbuch)
export type Favorit = { spiel: string; d: string };
export async function meineFavoriten(): Promise<Favorit[]> {
  const { data } = await sb().auth.getSession();
  if (!data.session) return [];
  return (await rpc<Favorit[] | null>("meine_favoriten")) ?? [];
}
export const favoritSetzen = (spiel: string, d: string, an: boolean) => rpc<boolean>("favorit_setzen", { p_spiel: spiel, p_d: d, p_an: an });
// 37-12b: Fahrtenbuch – udio igrača s istim odgovorom po pitanju (vlastita vožnja)
export async function meineFahrtGleich(datum: string, spiel: string): Promise<{ pos: number; share: number | null; final: boolean | null }[]> {
  const { data } = await sb().auth.getSession();
  if (!data.session) return [];
  return (await rpc<{ pos: number; share: number | null; final: boolean | null }[] | null>("meine_fahrt_gleich", { p_datum: datum, p_spiel: spiel })) ?? [];
}
// 37-12: moje prijave odgovora (kandidati u moderaciji, zadnjih 14 dana)
export type Meldung = { d: string; spiel: string; frage: string; text: string; status: "pending" | "heute" | "dauerhaft" | "alias" | "falsch"; antwort: string | null; grund: string | null };
export async function meineMeldungen(): Promise<Meldung[]> {
  const { data } = await sb().auth.getSession();
  if (!data.session) return [];
  return (await rpc<Meldung[] | null>("meine_meldungen")) ?? [];
}
export async function meineStatistik(spiel: string | null): Promise<MeineStatistik | null> {
  const { data } = await sb().auth.getSession();
  if (!data.session) return { stufe: "gast" } as MeineStatistik; // gost bez sesije: ne stvara se gost samo zbog statistike
  return rpc<MeineStatistik | null>("meine_statistik", { p_spiel: spiel });
}
export const ERFOLGE_PRUEFEN = "wieweit:erfolge-pruefen"; // nakon vožnje, duela … – proslava provjeri nove razine
// bez postojeće sesije ništa (ne stvara gosta samo zbog provjere)
export async function erfolgeNeu(): Promise<ErfolgeNeu | null> {
  const { data } = await sb().auth.getSession();
  if (!data.session) return null;
  return rpc<ErfolgeNeu | null>("erfolge_neu");
}
export const erfolgeGefeiert = (bis: string | undefined) => rpc<null>("erfolge_gefeiert", { p_bis: bis ?? null });
export const bahnpunkteTauschen = (art: "fahrschein" | "gruppe", anzahl: number) =>
  rpc<{ guthaben: number; anzahl: number; punkte: number }>("bahnpunkte_tauschen", { p_art: art, p_anzahl: anzahl }).then((r) => {
    if (typeof window !== "undefined") {
      window.dispatchEvent(new Event(FORTSCHRITT_EVENT));
      window.dispatchEvent(new Event(DUELL_EVENT)); // osvježi prikaz karata
    }
    return r;
  });

// ---------- Sprint 23: sponzori na vozilima (lib/sponsoren.ts) ----------
export type SponsorBuchung = { id: string; fahrzeug: string; name: string; url: string | null; logo: string; logo_url?: string | null; von: string; bis: string }; // 37-09: logo_url = Storage
// Sprint 37-09: prikaz naslovnice (jednom po igraču, danu i ligi; vrsta uređaja mobil/desktop) – samo uz postojeću sesiju
export async function startseiteGesehen(spiel: string, geraet: "mobil" | "desktop"): Promise<void> {
  const { data } = await sb().auth.getSession();
  if (!data.session) return;
  await rpc<null>("startseite_gesehen", { p_spiel: spiel, p_geraet: geraet });
}
export type SponsorDaten = { frei_hinweis: boolean; kontakt_url: string | null; buchungen: SponsorBuchung[] };
// 75-06d: zakupi ciljne skupine igrača (sponzori se prodaju po skupini)
export const sponsorenLaden = async (spiel: string) =>
  rpc<SponsorDaten>("sponsoren", { p_spiel: spiel }); // 77-08: sponzor po igri
export const sponsorKlickMelden = (id: string) => rpc<null>("sponsor_klick", { p_id: id });

// ---------- 105-06 (Kresimir 25. 12. 2026): uvjeti koje je igrač vidio, pristanak, potvrda 16+ ----------
export type RechtHinweisDaten = { verzija: number; vrijedi_od: string; pristanak: boolean; aenderung: boolean };
export const rechtMerken = (art: "gezeigt" | "zustimmung" | "ablehnung", verzija?: number, sprache = aktuelleSprache()) =>
  sitzung().then(() => rpc<null>("recht_merken", { p_art: art, p_verzija: verzija ?? null, p_sprache: sprache }));
// 109-05: pri izboru zemlje računa još nema – jezik prikazanih uvjeta čeka u pregledniku i upisuje se čim gost nastane
const RECHT_OFFEN = "wieweit:recht_offen";
export function rechtVormerken() {
  try {
    localStorage.setItem(RECHT_OFFEN, aktuelleSprache());
  } catch {}
}
export async function rechtNachholen(): Promise<void> {
  const sprache = localStorage.getItem(RECHT_OFFEN);
  if (!sprache) return;
  await rechtMerken("gezeigt", undefined, sprache);
  localStorage.removeItem(RECHT_OFFEN);
}
/** Potvrda „imam najmanje 16 godina“ prije otvaranja računa – pozvati i pričekati prije slanja koda i prije odlaska na Google / Apple. */
export const ab16Merken = () => sitzung().then(() => rpc<null>("recht_merken", { p_art: "ab16_konto" }));
const RECHT_TAG = "wieweit:recht_geprueft"; // igrač + dan: baza se pita najviše jednom dnevno
export async function rechtHinweis(): Promise<RechtHinweisDaten | null> {
  try {
    await sitzung();
    const { data } = await sb().auth.getSession();
    const marke = `${data.session?.user.id} ${new Date().toISOString().slice(0, 10)}`;
    if (localStorage.getItem(RECHT_TAG) === marke) return null;
    const h = await rpc<RechtHinweisDaten | null>("recht_hinweis");
    if (!h) localStorage.setItem(RECHT_TAG, marke);
    return h;
  } catch {
    return null; // bez veze: sljedeći put
  }
}

// 105-04 (Kresimir 24. 12. 2026): napredak u Učenju na računu – jedan upis po vožnji; null = na uređaju se ništa nije promijenilo
export async function lernenAbgleichen(ziel: string): Promise<LernStand | null> {
  if (!SERVER_AKTIV) return null;
  try {
    await sitzung();
    const { data } = await sb().auth.getSession();
    const uid = data.session?.user.id;
    return uid ? await lernSync(ziel, uid, (p) => rpc<LernAntwort>("lern_sync", p)) : null;
  } catch {
    return null; // bez veze: ostaje na uređaju, šalje se sljedeći put
  }
}

// Sprint 52 (odluka Kresimira 2. 12. 2026): sadržaj „Lernen“ iz baze (lern_version / lern_struktur / lern_paket) – čitanje bez sesije
// 73-08b: lern_paket_basis = paket jezika bez rečenica, lern_saetze = rečenice jedne linije
type LernFunktion = "lern_sprachen" | "lern_sprachen_ui" | "lern_version" | "lern_struktur" | "lern_paket" | "lern_paket_basis" | "lern_saetze" | "lern_karta_lesen"; // 94-05: karta jezika
export async function lernRpc<T>(name: LernFunktion, args?: Record<string, unknown>): Promise<T> {
  const { data, error } = await sb().rpc(name, args);
  if (error) throw dbFehler(error); // 65-01: i ovdje kod → tekst na jeziku igrača
  return data as T;
}
