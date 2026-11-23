// Veza s Supabaseom (Sprint 02c): anonimna sesija i Edge Function „fahrt“.
// Prekidač: Supabase način je uključen kad u .env.local postoje NEXT_PUBLIC_SUPABASE_URL i
// NEXT_PUBLIC_SUPABASE_PUBLISHABLE_KEY, a NEXT_PUBLIC_WIEWEIT_LOKAL nije "1" (isto pravilo u scripts/build-data.mjs).
// U lokalnom načinu igra radi kao prototip (popisi odgovora u pregledniku, ništa se ne šalje).
import { createClient, type SupabaseClient } from "@supabase/supabase-js";
import type { Antwort, Ergebnis, Frage } from "./typen";
import type { Ende } from "./fahrt";
import { D, SPIEL_ID } from "./spieldaten";

const URL_ = process.env.NEXT_PUBLIC_SUPABASE_URL ?? "";
const KEY = process.env.NEXT_PUBLIC_SUPABASE_PUBLISHABLE_KEY ?? "";
export const SERVER_AKTIV = !!URL_ && !!KEY && process.env.NEXT_PUBLIC_WIEWEIT_LOKAL !== "1";

// isto kao START_DATUM u Spiel.tsx i scripts/supabase-tage.mjs: Tag 1 = start igre (glavna igra 16. 11. 2026;
// Sprint 10b: po igri iz content/spiele.yaml)
// Sprint 12: Tag 1 aktivne lige (ne konstanta modula – liga se mijenja u igri)
const tag1 = () => {
  const [j, m, d] = (D.spiel?.start ?? "2026-11-16").split("-").map(Number);
  return Date.UTC(j, m - 1, d);
};
export const datumFuerTag = (n: number) => new Date(tag1() + (n - 1) * 86400000).toISOString().slice(0, 10);

let client: SupabaseClient | null = null;
function sb(): SupabaseClient {
  if (!client) client = createClient(URL_, KEY, { auth: { persistSession: true, autoRefreshToken: true, storageKey: "wieweit-auth" } });
  return client;
}

// sesija: postojeća ili nova anonimna (bez e-pošte; povezivanje s računom kasnije)
let sitzungP: Promise<void> | null = null;
export function sitzung(): Promise<void> {
  if (!sitzungP)
    sitzungP = (async () => {
      const { data } = await sb().auth.getSession();
      if (data.session) return;
      const { error } = await sb().auth.signInAnonymously();
      if (error) throw new ServerFehler(`Anmeldung fehlgeschlagen: ${error.message}`, 0);
    })().catch((e) => {
      sitzungP = null;
      throw e;
    });
  return sitzungP;
}

export class ServerFehler extends Error {
  constructor(msg: string, public status: number) {
    super(msg);
  }
}

// Sprint 10a: izdanje igre (spiele.id) – "de" je zadano na serveru. Sprint 12: aktivna liga u trenutku poziva;
// poziv može navesti i drugu ligu (body.spiel, npr. Fahrtenbuch svih liga).
async function rufen<T>(body: Record<string, unknown>): Promise<T> {
  await sitzung();
  const spiel = typeof body.spiel === "string" ? body.spiel : SPIEL_ID;
  const { spiel: _s, ...rest } = body;
  void _s;
  const { data, error } = await sb().functions.invoke("fahrt", { body: spiel === "de" ? rest : { ...rest, spiel } });
  if (error) {
    let msg = "Keine Verbindung zum Server";
    let status = 0;
    const ctx = (error as { context?: Response }).context;
    if (ctx && typeof ctx.json === "function") {
      status = ctx.status;
      try {
        const j = await ctx.json();
        if (j?.fehler) msg = j.fehler;
      } catch {
        // tijelo nije JSON
      }
    }
    throw new ServerFehler(msg, status);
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
  | { typ: "treffer"; idx: number; name: string; antwort: Antwort; fahrzeug: string; korrigiert: boolean; grund?: string }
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
  rueck_fenster: { ab: number; bis: number | null };
  hin: ServerTeil;
  rueck: ServerTeil | null;
  nachberechnet?: string | null; // 03d: vrijeme zadnjeg preračuna (obavijest u igri)
};
// official = ova predaja je službena; repeat = već primljeno; other_device = drugi uređaj je bio brži;
// completed / already_completed = Rückfahrt
export type ServerStatus = "official" | "repeat" | "other_device" | "completed" | "already_completed";

// versuche s vremenom upisa (Sprint 03b): server iz njih puni red za pregled i bira prvi priznati pokušaj pri preračunu
export type Eingabe = { eingabe: string | null; ja?: boolean; versuche: { text: string; zeit?: string }[]; zeit?: string };
export const eingabeAus = (e: Ergebnis | undefined): Eingabe => ({
  eingabe: e?.eingabe ?? null,
  ...(e?.ja ? { ja: true } : {}),
  versuche: (e?.versuche ?? []).map((v) => ({ text: v.text, ...(v.zeit ? { zeit: v.zeit } : {}) })),
  ...(e?.zeit ? { zeit: e.zeit } : {}),
});

export type HinPaket = { datum: string; von: string; nach: string; request_id: string; gestartet: string | null; antworten: Eingabe[] };
export type RueckPaket = { datum: string; request_id: string; gestartet: string | null; antworten: Eingabe[] };

export const serverAntwort = (b: {
  datum: string;
  richtung: "hin" | "rueck";
  von: string;
  nach: string;
  position: number;
  frage_id: string;
  eingabe: string;
  ja?: boolean;
  hin_ende?: Pick<Ende, "station" | "km" | "ids" | "radar"> | null;
}) => rufen<ServerErkennung>({ aktion: "antwort", ...b });

export const serverHin = (p: HinPaket) => rufen<{ status: ServerStatus; fahrt: ServerFahrt }>({ aktion: "hin", ...p });
export const serverRueck = (p: RueckPaket) => rufen<{ status: ServerStatus; fahrt: ServerFahrt }>({ aktion: "rueck", ...p });
export const serverFahrt = (datum: string, spiel?: string) => rufen<{ fahrt: ServerFahrt | null }>({ aktion: "fahrt", datum, ...(spiel ? { spiel } : {}) });
// 04c: Tagesstand – uživo nakon vožnje; hin/rueck = null dok nema min (20) službenih vožnji dana
export type Histogramm = { n: number; radar: number; avg: number | null; max: number | null; bins: number[]; hinter?: number; vor?: number; gleich?: number };
export type Tagesstand = {
  fahrten: number;
  min: number;
  hin: Histogramm | null;
  rueck: Histogramm | { n: number } | null;
  stand: string;
  offiziell: boolean;
};
export const serverTagesstand = (b: { datum: string; hin?: number; hin_radar?: boolean; rueck?: number; rueck_radar?: boolean }) =>
  rufen<Tagesstand>({ aktion: "tagesstand", ...b });

// 04a: jedan nepriznati upis po pitanju kandidira se za popis (nr iz Ergebnis.kandidatur.upisi); vraća osvježenu vožnju
export const serverKandidat = (b: { datum: string; richtung: "hin" | "rueck"; position: number; nr: number }) =>
  rufen<{ fahrt: ServerFahrt }>({ aktion: "kandidat", ...b });

// ---------- račun: prijava e-poštom (6-znamenkasti kod), odluka 17. 11. 2026 ----------
// Anonimni igrač → updateUser({ email }) → kod (email_change) → isti identitet postaje račun (povijest ostaje).
// E-pošta već ima račun (npr. s drugog uređaja) → prijava kodom (signInWithOtp) → vožnje ovog uređaja se spajaju
// na račun (merge_accounts; isti dan: ranija vožnja ostaje službena, mlađa „nicht offiziell“).
export type Konto = { anonym: boolean; email: string | null };
const ALT_KEY = "wieweit-alt-sitzung"; // anonimna sesija ovog uređaja dok traje prijava na postojeći račun

export async function kontoLaden(): Promise<Konto> {
  await sitzung();
  const { data } = await sb().auth.getSession();
  const u = data.session?.user;
  return { anonym: !u || !!u.is_anonymous || !u.email, email: u?.email ?? null };
}

export type CodeArt = "verbinden" | "anmelden";

// korak 1: pošalji kod; vraća koja se vrsta potvrde očekuje
export async function codeSenden(email: string): Promise<CodeArt> {
  await sitzung();
  const { data } = await sb().auth.getSession();
  const s = data.session;
  if (s?.user.is_anonymous) {
    const { error } = await sb().auth.updateUser({ email });
    if (!error) return "verbinden";
    const vorhanden = error.code === "email_exists" || /already|registered|exists/i.test(error.message);
    if (!vorhanden) throw new ServerFehler(error.message, error.status ?? 0);
    // e-pošta već ima račun: zapamti anonimnu sesiju ovog uređaja za spajanje nakon prijave
    try {
      localStorage.setItem(ALT_KEY, JSON.stringify({ refresh_token: s.refresh_token, uid: s.user.id }));
    } catch {}
  }
  const { error } = await sb().auth.signInWithOtp({ email, options: { shouldCreateUser: false } });
  if (error) throw new ServerFehler(error.message, error.status ?? 0);
  return "anmelden";
}

// korak 2: potvrdi kod; nakon prijave na postojeći račun spoji vožnje ovog uređaja
export async function codeBestaetigen(email: string, code: string, art: CodeArt): Promise<{ verschoben: number; nicht_offiziell: number } | null> {
  const token = code.replace(/\s/g, "");
  const { error } = await sb().auth.verifyOtp({ email, token, type: art === "verbinden" ? "email_change" : "email" });
  if (error) throw new ServerFehler(error.message.includes("expired") ? "Der Code ist abgelaufen oder falsch." : error.message, error.status ?? 0);
  if (art === "verbinden") return null;
  return zusammenfuehren();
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

// odjava: na ovom uređaju igra dalje anonimno (nova anonimna sesija pri sljedećem pozivu)
export async function abmelden(): Promise<void> {
  await sb().auth.signOut();
  sitzungP = null;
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
};
export const anzeigeName = (p: Pick<Profil, "fahrgast_nr" | "spitzname">) => p.spitzname || `Fahrgast-${p.fahrgast_nr}`;

export async function profilLaden(): Promise<Profil | null> {
  await sitzung();
  const { data: s } = await sb().auth.getSession();
  const uid = s.session?.user.id;
  if (!uid) return null;
  const { data, error } = await sb()
    .from("profiles")
    .select("fahrgast_nr, spitzname, heimat_station, heimat_ort, heimat_region, online_zeigen")
    .eq("id", uid)
    .maybeSingle();
  if (error) throw new ServerFehler(error.message, 0);
  if (data) onlineMerken(!!(data as Profil).online_zeigen);
  return (data as Profil | null) ?? null;
}

// šalju se samo polja koja se mijenjaju; null vraća na zadano (Fahrgast-broj, Zuhause)
export const profilSpeichern = (p: Partial<Omit<Profil, "fahrgast_nr">>) => rufen<Profil>({ aktion: "profil", ...p });

export type MeineFahrt = {
  spiel: string; // Sprint 12: liga vožnje (daily_offers.country)
  datum: string;
  origin: string;
  destination: string;
  hin_completed_at: string;
  superseded_at: string | null;
  hin_result: Ende;
  rueck_result: Ende | null;
};

// vlastite vožnje sa servera (RLS: samo svoje) – za bilancu putnika i Fahrtenbuch (06a).
// Sprint 12: vožnje SVIH liga (polje spiel); bilanca filtrira na aktivnu ligu, Fahrtenbuch pokazuje sve.
export async function meineFahrten(): Promise<MeineFahrt[]> {
  await sitzung();
  const { data, error } = await sb()
    .from("journeys")
    .select("origin, destination, hin_completed_at, superseded_at, hin_result, rueck_result, daily_offers(game_date, country)")
    .order("hin_completed_at");
  if (error) throw new ServerFehler(error.message, 0);
  // ugniježđeni redak (daily_offers) dolazi kao objekt ili niz
  type Of = { game_date: string; country?: string };
  const angebot = (r: Record<string, unknown>): Of | null => {
    const d = r.daily_offers as Of | Of[] | null;
    return Array.isArray(d) ? (d[0] ?? null) : d;
  };
  return (data ?? []).map((r: Record<string, unknown>) => {
    const datum = angebot(r)?.game_date ?? "";
    return {
      spiel: angebot(r)?.country ?? "de",
      datum,
      origin: r.origin as string,
      destination: r.destination as string,
      hin_completed_at: r.hin_completed_at as string,
      superseded_at: (r.superseded_at as string | null) ?? null,
      hin_result: r.hin_result as Ende,
      rueck_result: (r.rueck_result as Ende | null) ?? null,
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
  abo: { status: string; plan: "monat" | "jahr" | null; bis: string | null; gekuendigt_zum: string | null; aktiv: boolean; quelle: string } | null;
  probe: { regio: string | null; seit: string; bis: string | null; aktiv: boolean } | null;
  probe_moeglich: boolean;
  heimat: string | null;
  heimat_regio: string | null;
  fahrtenbuch: boolean;
  premium: boolean;
  spiele: string[]; // premium igre (Regio) koje smije igrati
};

// null = migracija 06b još nije pokrenuta (ili nema veze)
export async function meinStatus(): Promise<AboStatus | null> {
  await sitzung();
  const { data, error } = await sb().rpc("mein_status");
  if (error) return null;
  return data as AboStatus;
}

export async function probeStarten(regio: string): Promise<AboStatus> {
  await sitzung();
  const { data, error } = await sb().rpc("probe_starten", { p_regio: regio });
  if (error) throw new ServerFehler(error.message, 400);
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
export async function datenExport(): Promise<Record<string, unknown>> {
  await sitzung();
  const { data: s } = await sb().auth.getSession();
  const u = s.session?.user;
  // 06a: odgovori i događaji starijih vožnji su u tablicama zaključani (Fahrtenbuch) – izvoz ide preko daten_export,
  // koji uvijek vraća sve vlastito (DSGVO)
  const [profil, fahrten, ex] = await Promise.all([
    sb().from("profiles").select("*").maybeSingle(),
    sb().from("journeys").select("*, daily_offers(game_date, country)").order("hin_completed_at"),
    sb().rpc("daten_export"),
  ]);
  const fehler = profil.error ?? fahrten.error ?? ex.error;
  if (fehler) throw new ServerFehler(fehler.message, 0);
  const x = (ex.data ?? {}) as { antworten?: unknown[]; ereignisse?: unknown[]; rechte?: unknown[]; freundesligen?: unknown[]; blockiert?: unknown[] };
  const antworten = { data: x.antworten ?? [] };
  const ereignisse = { data: x.ereignisse ?? [] };
  return {
    erstellt: new Date().toISOString(),
    spiel: "Wie weit? (wieweit.com) – ein Spiel von dabrory.games",
    konto: { email: u?.email ?? null, anonym: !!u?.is_anonymous, erstellt: u?.created_at ?? null },
    profil: profil.data,
    fahrten: fahrten.data,
    antworten: antworten.data,
    ereignisse: ereignisse.data,
    rechte: x.rechte ?? [],
    freundesligen: x.freundesligen ?? [], // Sprint 18
    blockiert: x.blockiert ?? [],
  };
}

// briše korisnika i sve njegove podatke na serveru; uređaj zatim kreće kao novi anonimni putnik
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
  if (error) throw new ServerFehler(error.message, 400);
  return data as T;
}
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
};
export type LigaTabelle = {
  liga: { id: string; name: string; basis: string };
  datum: string;
  heute: string;
  premium: boolean;
  ich_besitzer: boolean;
  zeilen: LigaZeile[];
};
export const meineLigen = () => rpc<MeineLigen>("meine_ligen");
export const ligaErstellen = (name: string) => rpc<{ id: string; code: string }>("liga_erstellen", { p_name: name });
export const einladungInfo = (code: string) => rpc<EinladungInfo>("einladung_info", { p_code: code });
export const ligaBeitreten = (code: string) => rpc<{ liga_id: string; neu: boolean }>("liga_beitreten", { p_code: code });
export const ligaVerlassen = (liga: string) => rpc<null>("liga_verlassen", { p_liga: liga });
export const ligaVerwalten = (liga: string, aktion: "umbenennen" | "link_neu" | "entfernen", wert?: string) =>
  rpc<{ name?: string; code?: string }>("liga_verwalten", { p_liga: liga, p_aktion: aktion, p_wert: wert ?? null });
export const ligaTabelle = (liga: string, datum?: string) => rpc<LigaTabelle>("liga_tabelle", { p_liga: liga, p_datum: datum ?? null });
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
export const einladungsLink = (code: string) => `${window.location.origin}/?einladung=${code}`;

