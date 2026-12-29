// Sprint 37 (odluka Kresimira 25. 11. 2026): svi tekstovi sučelja su u datotekama po jeziku (web/texte/<jezik>.json),
// nikad izravno u komponentama. Komponenta zna samo ključ: t("duell.starten").
// Sprint 44-01 (odluka Kresimira 28. 11. 2026): **jezik sučelja ≠ jezik igre**.
// - Jezik igre dolazi iz aktivne igre (content/spiele.yaml → sprache); liga.ts ga postavlja preko spracheSetzen().
// - Jezik sučelja bira igrač (uiSpracheSetzen; prazno = jezik igre). Pamti se u pregledniku i u kolačiću `wieweit_ui`
//   (Worker po njemu slaže javne stranice na istom jeziku).
// - de-DE je ugrađen (osnova i rezerva za ključ koji nedostaje); ostali jezici se učitavaju po odabiru iz /daten/texte/<jezik>.json
//   (78-00c: Worker iz baze, ui_texte) – novi jezik = upis u bazi (admin), bez izmjene koda.
// - de-AT i de-CH sadrže samo razlike – što nema, uzima se iz de-DE (BASIS); druga datoteka „samo razlika“ to piše u `_basis`.
// - Pseudo-jezik `xx` (samo Testmodus): svaki tekst u [zagradama], slaže se iz jezika igre – nikad se ne uređuje ručno.
//   Što je na ekranu bez zagrada, nije izvučeno u datoteku jezika.
// - Vrijednost je tekst ili objekt množine { one, other, … } (pravila jezika zna preglednik: Intl.PluralRules).
// - {ime} u tekstu = zamjena: t("duell.gegen", { name }) ; {n} kod množine = broj kako je predan (formatirati s fmtZahl po potrebi).
// - 45-03j (odluka Kresimira 1. 12. 2026: admin odvojen od igre): ključevi admin.* su u web/texte-admin/<jezik>.json (de-DE, en-GB, hr-HR),
//   ne u datotekama igre. Admin ih registrira s adminTexte() – tada spracheLaden() uz jezik igre učitava i /daten/texte-admin/<jezik>.json.
//   Igra ih ne učitava ni ne ugrađuje (samo tip ključa).
// Samo za igru u pregledniku: ne uvoziti u lib/ datoteke koje se kopiraju na server (erkennen, felder, netz, fahrt, typen).
import type { ReactNode } from "react";
import deDE from "../texte/de-DE.json";
import type deAdmin from "../texte-admin/de-DE.json";

type Mnozina = Partial<Record<Intl.LDMLPluralRule, string>> & { other: string };
type Wert = string | Mnozina;
type Vars = Record<string, string | number | null | undefined>;
export type TextKey = keyof typeof deDE | keyof typeof deAdmin;

export const PSEUDO = "xx";
const UI_SPEICHER = "wieweit:ui_sprache";
const UI_COOKIE = "wieweit_ui";
const BASISPFAD = process.env.NEXT_PUBLIC_WIEWEIT_BASEPATH ?? "";

const SPRACHEN: Record<string, Record<string, Wert>> = { "de-DE": { ...(deDE as Record<string, Wert>) } };
const DE = SPRACHEN["de-DE"]; // osnova i rezerva (uz admin i ključevi admin.*)
let ZUSATZ = ""; // 45-03j: mapa dodatnog paketa u /daten/ (admin: "texte-admin")

/** 45-03j: admin dodaje svoje tekstove (de-DE ugrađen, ostali jezici iz /daten/<ordner>/<jezik>.json). Pozvati prije spracheBereit(). */
export function adminTexte(de: Record<string, unknown>, ordner = "texte-admin") {
  Object.assign(DE, de as Record<string, Wert>);
  ZUSATZ = ordner;
}
const BASIS: Record<string, string> = { "de-AT": "de-DE", "de-CH": "de-DE" };

let SPIEL_SPRACHE = "de-DE"; // jezik aktivne igre
let UI = ""; // jezik sučelja koji je igrač izabrao ("" = jezik igre)
let SPRACHE = "de-DE"; // jezik tekstova
let FORMAT = "de-DE"; // jezik brojeva, datuma i množine (xx → jezik igre)
let ZONE = "Europe/Berlin";

const bekannt = (s: string) => !!(SPRACHEN[s] || BASIS[s]);
function neuBerechnen() {
  SPRACHE = UI && (UI === PSEUDO || bekannt(UI)) ? UI : SPIEL_SPRACHE;
  FORMAT = SPRACHE === PSEUDO ? SPIEL_SPRACHE : SPRACHE;
  // 16. 12. 2026 (Kresimir): Worker (kolodvori, Reisen) bira jezik po kolačiću – uvijek jezik koji igra stvarno pokazuje,
  // i kad je to jezik igre (slovenska igra bez izbora → sl-SI, ne stari ručni izbor de-DE); ručni izbor ostaje u pohrani preglednika
  if (typeof document === "undefined") return;
  document.cookie = `${UI_COOKIE}=${encodeURIComponent(SPRACHE)}; path=/; max-age=31536000; SameSite=Lax`;
  document.documentElement.lang = intlCode(FORMAT); // 106-17 e: i kad se jezik promijeni s igrom (bez izbora sučelja), ne samo pri pokretanju
}

export function spracheSetzen(sprache?: string, zeitzone?: string) {
  SPIEL_SPRACHE = sprache && bekannt(sprache) ? sprache : "de-DE";
  ZONE = zeitzone || "Europe/Berlin";
  neuBerechnen();
}
export const aktuelleSprache = () => FORMAT;
export const spielSprache = () => SPIEL_SPRACHE; // 72-05: jezik igre (zadani jezik sučelja) – za natpis „Kao igra (…)“
// 45-03e (odluka Kresimira 1. 12. 2026: srpski latinicom): preglednik za „sr-RS“ piše ćirilicom – za Intl (datumi, nazivi) latinica.
// Oznaka jezika (profil, datoteke, kolačić) ostaje „sr-RS“.
const INTL: Record<string, string> = { "sr-RS": "sr-Latn-RS", "sr-ME": "sr-Latn-ME" };
// 45-03i (odluka Kresimira 1. 12. 2026): crnogorski s tehničkom oznakom sr-ME (sustav prima samo xx-YY) – vlastiti naziv, skupina i kratica
const NAZIV: Record<string, string> = { "sr-ME": "crnogorski (Crna Gora)", "la-VA": "Latina" };
const SKUPINA: Record<string, [string, string]> = { "sr-ME": ["cnr", "Crnogorski"], "la-VA": ["la", "Latina"] };
const KRATICA: Record<string, string> = { "sr-ME": "CNR" };
/** Kratica jezika za gumb u zaglavlju (de-DE → DE, sr-ME → CNR). */
export const sprachKurz = (s: string) => KRATICA[s] ?? s.split("-")[0].toUpperCase();
export const intlCode = (s: string) => INTL[s] ?? s;
/** Jezik za Intl (toLocaleDateString, DateTimeFormat …) – kao aktuelleSprache, ali srpski latinicom. */
export const intlSprache = () => intlCode(FORMAT);
export const aktuelleZone = () => ZONE;
/** Jezik sučelja koji je igrač izabrao ("" = jezik igre). */
export const uiSprache = () => UI;
// 68-05 (Kresimir 6. 12. 2026): jezik pitanja za cijelu igru (vožnja, dani, duel) – posebno od jezika sučelja; "" = kao sučelje.
// U pregledniku i u profilu (inhalt_sprache); promjena iznova učita igru (dani i pitanja se učitavaju jednom).
const INHALT_SPEICHER = "wieweit:inhalt_sprache";
export function inhaltGewaehlt(): string {
  try {
    return localStorage.getItem(INHALT_SPEICHER) ?? "";
  } catch {
    return "";
  }
}
/** Jezik na kojem igrač dobiva pitanja i odgovore (izbor ili jezik sučelja). */
export const inhaltSprache = () => {
  const g = inhaltGewaehlt();
  return g && g !== PSEUDO ? g : FORMAT;
};
export function inhaltMerken(code: string) {
  try {
    if (code) localStorage.setItem(INHALT_SPEICHER, code);
    else localStorage.removeItem(INHALT_SPEICHER);
  } catch {}
}
// 45-03c: izbor jezika koji još nije u profilu (javne stranice Workera ili neuspjelo spremanje) – igra ga pri učitavanju upiše u profil
const UI_NEU = "wieweit:ui_neu";
export function uiNeu(): boolean {
  try {
    return localStorage.getItem(UI_NEU) === "1";
  } catch {
    return false;
  }
}
export function uiNeuMerken(an: boolean) {
  try {
    if (an) localStorage.setItem(UI_NEU, "1");
    else localStorage.removeItem(UI_NEU);
  } catch {}
}
/** Izbor spremljen u pregledniku (i prije spracheBereit) – za usklađivanje s profilom (44-05). */
export function uiGespeichert(): string {
  try {
    return localStorage.getItem(UI_SPEICHER) ?? "";
  } catch {
    return "";
  }
}

// ---------- učitavanje jezika po odabiru (44-01) ----------
// 78-00d: umjesto adrese (/daten/…) može se zadati učitavač iz baze – admin: tekstovi igre (ui_texte_sprache) i admina (admin_ui_texte, samo prijavljen)
type Lader = (s: string) => Promise<Record<string, Wert> | null>;
let TEXTE_LADER: Lader | null = null;
let ZUSATZ_LADER: Lader | null = null;
export function texteLader(spiel: Lader, zusatz?: Lader) {
  TEXTE_LADER = spiel;
  ZUSATZ_LADER = zusatz ?? null;
}
const holen = (url: string): Promise<Record<string, Wert> | null> =>
  fetch(url).then((r) => (r.ok ? (r.json() as Promise<Record<string, Wert>>) : null));
const LADEN = new Map<string, Promise<void>>();
/** Učita datoteku jezika (i njezinu osnovu). Bez datoteke vrijedi osnova (de-AT/de-CH) ili de-DE. */
export function spracheLaden(s?: string): Promise<void> {
  if (!s || s === PSEUDO || SPRACHEN[s]) return Promise.resolve();
  let p = LADEN.get(s);
  if (!p) {
    p = (async () => {
      const [d, z] = await Promise.all([
        TEXTE_LADER ? TEXTE_LADER(s) : holen(`${BASISPFAD}/daten/texte/${s}.json`),
        (ZUSATZ_LADER ? ZUSATZ_LADER(s) : ZUSATZ ? holen(`${BASISPFAD}/daten/${ZUSATZ}/${s}.json`) : Promise.resolve(null)).catch(() => null),
      ]);
      if (!d) return;
      const { _basis, ...rest } = d;
      if (typeof _basis === "string" && _basis !== s) {
        BASIS[s] = _basis;
        await spracheLaden(_basis);
      }
      const { _basis: _zb, ...zr } = z ?? {};
      void _zb;
      SPRACHEN[s] = z ? { ...rest, ...zr } : rest; // dodatni paket postoji samo za neke jezike
    })().catch(() => {
      LADEN.delete(s); // sljedeći pokušaj ponovno učitava
    });
    LADEN.set(s, p);
  }
  return p;
}

// 78-00c: i njemački iz baze (Worker /daten/texte/de-DE.json) – izmjena u adminu vidljiva bez builda; ugrađeni de-DE ostaje rezerva
let DE_FRISCH: Promise<void> | null = null;
function deFrisch(): Promise<void> {
  DE_FRISCH ??= Promise.all([
    TEXTE_LADER ? TEXTE_LADER("de-DE") : holen(`${BASISPFAD}/daten/texte/de-DE.json`),
    ZUSATZ_LADER ? ZUSATZ_LADER("de-DE").catch(() => null) : Promise.resolve(null),
  ])
    .then(([d, z]) => {
      const { _basis, ...rest } = { ...(d ?? {}), ...(z ?? {}) };
      void _basis;
      SPRACHEN["de-DE"] = { ...SPRACHEN["de-DE"], ...rest };
    })
    .catch(() => {});
  return DE_FRISCH;
}
/** 107-04: dopuna već učitanog jezika (admin: tekstovi admina nakon prijave, novija verzija nakon prikaza iz pamćenja). */
export function texteErgaenzen(s: string, paket: Record<string, Wert>) {
  const { _basis, ...rest } = paket;
  if (typeof _basis === "string" && _basis !== s) BASIS[s] = _basis;
  SPRACHEN[s] = { ...SPRACHEN[s], ...rest };
}
/** 78-00d: tekstovi admina nakon prijave (tek tada smiju iz baze). 107-04: samo dodatni paket – tekstovi igre su već učitani. */
export async function texteNeuLaden(): Promise<void> {
  const lader = ZUSATZ_LADER;
  if (!lader) return;
  await Promise.all(
    Object.keys(SPRACHEN).map(async (s) => {
      const z = await lader(s).catch(() => null);
      if (z) texteErgaenzen(s, z);
    }),
  );
}

// 84-01 (Kresimir 12. 12. 2026): jezik sučelja slijedi zemlju – igra dopušta samo svoje jezike sučelja (igre.json „sprachen“).
// Izbor iz preglednika vrijedi samo ako ga igra ima (Švicarska: de-CH / fr-CH / it-CH); inače jezik igre. Izbor ostaje spremljen
// (povratak u Švicarsku vraća francuski). Pseudo-jezik xx (Testmodus) uvijek.
let ERLAUBT: string[] = [];
const erlaubt = (s: string) => !s || s === PSEUDO || !ERLAUBT.length || ERLAUBT.includes(s);
/** 84-02: jezici sučelja aktivne igre (izbor jezika samo kad ih je više). */
export const spielSprachen = () => ERLAUBT;

/** Pri pokretanju igre: izabrani jezik sučelja iz preglednika (ako ga igra dopušta) + jezik igre (učitani prije prvog prikaza). */
export async function spracheBereit(spielSprache?: string, sprachen?: string[]): Promise<void> {
  ERLAUBT = sprachen ?? [];
  let gespeichert = "";
  try {
    gespeichert = localStorage.getItem(UI_SPEICHER) ?? "";
  } catch {}
  UI = erlaubt(gespeichert) ? gespeichert : "";
  await Promise.all([spracheLaden(UI), spracheLaden(spielSprache), deFrisch()]);
  neuBerechnen();
  // 73-03: statični export ima naslov na njemačkom (layout pri buildu) – naslov kartice preglednika na jeziku sučelja
  if (typeof document !== "undefined") {
    document.title = t("meta.titel");
  }
}

/** Igrač bira jezik sučelja ("" = jezik igre, "xx" = pseudo-jezik za testere). Igra se iznova učita. */
/** ziel: adresa koja se otvori umjesto osvježavanja (ekran dobrodošlice – igra i jezik odjednom) */
export function uiSpracheSetzen(s: string, ziel?: string) {
  try {
    if (s) localStorage.setItem(UI_SPEICHER, s);
    else localStorage.removeItem(UI_SPEICHER);
  } catch {}
  document.cookie = s
    ? `${UI_COOKIE}=${encodeURIComponent(s)}; path=/; max-age=31536000; SameSite=Lax`
    : `${UI_COOKIE}=; path=/; max-age=0; SameSite=Lax`;
  if (ziel && new URL(ziel, window.location.href).href !== window.location.href) window.location.assign(ziel);
  else window.location.reload(); // rijetka radnja: cijela igra iznova, svi tekstovi dosljedno na novom jeziku
}

// ---------- tekstovi ----------
function kette(s: string | undefined, key: string): Wert | undefined {
  while (s) {
    const w = SPRACHEN[s]?.[key];
    if (w !== undefined) return w;
    s = BASIS[s];
  }
  return undefined;
}
const klammern = (w: Wert): Wert =>
  typeof w === "string" ? `[${w}]` : (Object.fromEntries(Object.entries(w).map(([k, v]) => [k, `[${v}]`])) as Mnozina);

function wert(key: string): Wert | undefined {
  const pseudo = SPRACHE === PSEUDO;
  const w = kette(pseudo ? SPIEL_SPRACHE : SPRACHE, key) ?? DE[key];
  return w !== undefined && pseudo ? klammern(w) : w;
}

function ersetzen(text: string, vars?: Vars): string {
  if (!vars) return text;
  // datum u nekim jezicima već završava točkom (hr „2027.“, bg „г.“) – na kraju rečenice samo jedna
  return text.replace(/\{(\w+)\}(\.(?!\.))?/g, (m, k, tocka = "") => {
    if (!(k in vars)) return m;
    const v = String(vars[k] ?? "");
    return tocka && v.endsWith(".") ? v : v + tocka;
  });
}

/** Postoji li ključ (npr. kod greške sa servera: server.<kod>). */
export const textDa = (key: string): key is TextKey => wert(key) !== undefined;

/** Tekst na zadanom jeziku, neovisno o jeziku sučelja (45-01b2: prompt za KI uvijek u potpunosti na jeziku igre).
 *  Datoteku jezika prije učitati (`await spracheLaden(sprache)`); bez nje vrijedi osnova jezika ili de-DE. */
export function tIn(sprache: string, key: TextKey, vars?: Vars): string {
  const w = kette(sprache, key) ?? DE[key];
  if (w === undefined) return key;
  return ersetzen(typeof w === "string" ? w : w.other, vars);
}

/** Tekst za ključ, sa zamjenama {ime}. */
export function t(key: TextKey, vars?: Vars): string {
  const w = wert(key);
  if (w === undefined) return key;
  return ersetzen(typeof w === "string" ? w : w.other, vars);
}

/** Naziv iz sadržaja po id-u (vozila, stupnjevi, Erfolge): tekst iz datoteke jezika, inače naziv iz podataka. */
export function tId(praefix: string, id: string | null | undefined, ersatz: string): string {
  const k = `${praefix}${id ?? ""}`;
  return id && textDa(k) ? t(k) : ersatz;
}

/** Množina: tn("duell.fahrscheine", 3) → „3 Fahrscheine“. {n} = broj (za format jezika predati vars { n: fmtZahl(x) }). */
export function tn(key: TextKey, n: number, vars?: Vars): string {
  const w = wert(key);
  if (w === undefined) return key;
  if (typeof w === "string") return ersetzen(w, { n, ...vars });
  const oblik = w[new Intl.PluralRules(intlSprache()).select(n)] ?? w.other;
  return ersetzen(oblik, { n, ...vars });
}

/** Tekst s React elementima umjesto {ime}: tx("duell.dran_gegen", { name: <b>{n}</b> }). */
export function tx(key: TextKey, teile: Record<string, ReactNode>): ReactNode[] {
  const w = wert(key);
  const text = w === undefined ? key : typeof w === "string" ? w : w.other;
  return text.split(/(\{\w+\})/).map((dio) => {
    const m = /^\{(\w+)\}$/.exec(dio);
    return m && m[1] in teile ? teile[m[1]] : dio;
  });
}

// Sprint 106-03: izvorni nazivi jezika i zemalja iz baze (paket de-DE: eigen.sprache.<jezik>, eigen.land.<ZEMLJA>[_<jezik>] – slaže ih
// ui_eigennamen iz jezici i land.*); Intl samo rezerva – preglednik i Worker nemaju nazive za sve jezike („Mazedonisch“, „AM“, „Irish“)
const eigen = (k: string): string | undefined => {
  const w = SPRACHEN["de-DE"]?.[k];
  return typeof w === "string" ? w : undefined;
};
/** Naziv zemlje na jeziku te zemlje (Ελλάδα, Hrvatska); sprache = jezik u zemlji s više jezika (CH + fr-CH → Suisse). */
export const landEigenName = (land: string, sprache?: string): string | undefined => (sprache && eigen(`eigen.land.${land}_${sprache}`)) || eigen(`eigen.land.${land}`);
/** Naziv jezika na samom tom jeziku (de-DE → „Deutsch“, de-CH → „Deutsch (Schweiz)“) – za izbor jezika, bez prijevoda. */
export function sprachName(code: string): string {
  try {
    return eigen(`eigen.sprache.${code}`) ?? NAZIV[code] ?? new Intl.DisplayNames([intlCode(code)], { type: "language" }).of(code) ?? code;
  } catch {
    return code;
  }
}

// 72-11: naziv jezika NA JEZIKU SUČELJA (admin: „hrvatski (Hrvatska)“ u hrvatskom sučelju) – sprachName je izvorni naziv (izbornik jezika)
export function sprachNameIn(code: string): string {
  try {
    return new Intl.DisplayNames([intlSprache()], { type: "language" }).of(code) ?? code;
  } catch {
    return code;
  }
}

/** 81-07 (Kresimir 11. 12. 2026): izbornik jezika po ZEMLJI – zemlja s jednim jezikom = jedna stavka (titel = sprachName, npr. „Deutsch
 *  (Österreich)“), zemlja s više jezika = skupina (Švicarska: „Schweiz · Suisse · Svizzera“ – naziv zemlje na svakom od njezinih jezika;
 *  stavke sprachKurzName). Abecedno po naslovu, unutar skupine redoslijed popisa. (45-03f: prije po jeziku.) */
export function sprachGruppen(liste: string[]): { titel: string; sprachen: string[] }[] {
  const m = new Map<string, string[]>();
  for (const s of liste) {
    const land = s.split("-")[1] ?? s;
    m.set(land, [...(m.get(land) ?? []), s]);
  }
  const titel = (land: string, sprachen: string[]) => {
    if (sprachen.length === 1) return sprachName(sprachen[0]);
    const namen = sprachen.map((s) => {
      const e = landEigenName(land, s);
      if (e) return e;
      try {
        return new Intl.DisplayNames([intlCode(s)], { type: "region" }).of(land) ?? land;
      } catch {
        return land;
      }
    });
    return [...new Set(namen)].join(" · ");
  };
  return [...m.entries()].map(([land, sprachen]) => ({ titel: titel(land, sprachen), sprachen })).sort((a, b) => a.titel.localeCompare(b.titel));
}
/** 81-07: naziv jezika bez zemlje na samom tom jeziku („Français“) – stavka unutar skupine zemlje. */
export function sprachKurzName(code: string): string {
  const e = eigen(`eigen.sprache.${code}`);
  if (e) return e.replace(/\s*\([^)]*\)$/, ""); // „Deutsch (Schweiz)“ → „Deutsch“
  if (SKUPINA[code]) return SKUPINA[code][1];
  let n = code.split("-")[0];
  try {
    n = new Intl.DisplayNames([intlCode(code)], { type: "language" }).of(n) ?? n;
  } catch {}
  return n.charAt(0).toLocaleUpperCase(intlCode(code)) + n.slice(1);
}

// Sprint 106-03: jezici za koje Chrome nema datume (piše ih na jeziku preglednika: „So., 27.12.“ u makedonskom) – nazivi dana i mjeseci iz
// tekstova (format.*), brojevi po srodnom jeziku. Isto u web/lib/texte.ts i worker/src/texte.ts.
const OHNE_INTL: Record<string, string> = { az: "tr-TR", bs: "hr-HR", ga: "en-GB", hy: "ru-RU", is: "de-DE", ka: "ru-RU", la: "it-IT", lb: "de-DE", mk: "de-DE", mt: "en-GB", sq: "de-DE" };
/** Jezik za Intl.NumberFormat (brojevi, cijene). */
/** 106-08: preostali dani po kalendaru u zoni igrača, ne po satima (proba od 7 dana ne piše „8“) */
export function tageBis(iso: string | null | undefined): number {
  if (!iso) return 0;
  const tag = (ms: number) => Date.parse(`${new Intl.DateTimeFormat("en-CA", { timeZone: aktuelleZone() }).format(new Date(ms))}T12:00:00Z`) / 86400000;
  return Math.max(0, Math.round(tag(Date.parse(iso)) - tag(Date.now())));
}
export const intlZahl = () => OHNE_INTL[aktuelleSprache().split("-")[0]] ?? intlSprache();
function datumText(d: Date, o: Intl.DateTimeFormatOptions): string {
  const l = aktuelleSprache().split("-")[0];
  if (!(l in OHNE_INTL) || o.hour) return new Intl.DateTimeFormat(intlSprache(), o).format(d);
  const p = Object.fromEntries(
    new Intl.DateTimeFormat("en-GB", { timeZone: o.timeZone, weekday: "short", day: "numeric", month: "numeric", year: "numeric" }).formatToParts(d).map((x) => [x.type, x.value])
  );
  const iz = (k: TextKey, i: number) => t(k).split("|")[i] ?? "";
  const mj = Number(p.month) - 1;
  const godina = o.year ? (o.year === "2-digit" ? p.year.slice(2) : p.year) : "";
  const crta = l === "ga" || l === "mt" ? "/" : ".";
  let s: string;
  if (o.month === "long" || o.month === "short") s = o.day ? `${p.day}${["is", "lb", "bs"].includes(l) ? "." : ""} ${iz("format.monate_datum", mj)} ${godina}` : `${iz("format.monate", mj)} ${godina}`;
  else s = [p.day, p.month, godina].filter(Boolean).join(crta) + (crta === "." && !godina ? "." : "");
  const w = o.weekday ? iz(o.weekday === "long" ? "format.tage_lang" : "format.tage_kurz", ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"].indexOf(p.weekday)) : "";
  return (w ? `${w}, ` : "") + s.trim();
}
/** Broj u formatu jezika (1.234,5). */
export const fmtZahl = (n: number, opt?: Intl.NumberFormatOptions) => n.toLocaleString(intlZahl(), opt);

/** Datum/vrijeme u formatu jezika i zoni igre. */
export const fmtDatum = (d: Date | number | string, opt?: Intl.DateTimeFormatOptions) =>
  datumText(typeof d === "string" || typeof d === "number" ? new Date(d) : d, { timeZone: ZONE, ...opt });
