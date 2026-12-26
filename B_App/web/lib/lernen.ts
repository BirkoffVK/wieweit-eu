// Sprint 52 (razrada 1. 12. 2026, odjeljak 10): mod učenja jezika – logika bez DOM-a (kao fahrt.ts).
// Podaci: public/daten/lernen.json (npm run lernen ← content/lernen). Napredak u pregledniku: wieweit:lernen:<ciljni jezik>.
// Pet stupnjeva riječi (odluka Kresimira 2. 12. 2026, Sprint 52 › 10.14) = kutije (Leitner, razmaci 0/1/3/7/16 dana):
// 1 prepoznavanje (cilj → materinji) · 2 opis pojma (dok ga nema i kod funkcijskih riječi: prva rečenica) · 3 obrnuto (materinji → cilj) ·
// 4 pravopis · 5 cloze (druga rečenica) · zatim savladano (ponavlja se mješovito). Točno = stupanj gore, krivo = natrag na stupanj 2.
// Kontrolni kolodvor na kraju zone: 20 pitanja iz cijele zone, uz ≥ 80 % pečat (stand.k); ne mijenja stupnjeve riječi.

// 79 (Kresimir 11. 12. 2026): jezici Lernena iz baze (jezici.lernen, lern_sprachen – uključuje admin); ovo je samo rezerva bez baze
export type Sprache = string;
export const LERN_SPRACHEN: Sprache[] = ["de", "hr", "en"];

export type LernWort = { anzeige: string; lemma: string; falsch: string[] };
export type LernSatz = { satz: string; loesung: string; ablenker: string[] };
export type LernBegriff = {
  kod: string;
  vrsta: string;
  meaning: string;
  gleich: string[]; // šifre s istim značenjem / vidski par – nikad zajedno u istom pitanju
  w: Partial<Record<Sprache, LernWort>>;
  s: Partial<Record<Sprache, LernSatz[]>>;
  b?: Partial<Record<Sprache, { text: string; ablenker: string[] }>>; // opis pojma (Sprint 55): tekst + 3 šifre distraktora
};
export type LernStation = { id: string; linie: string; zone: string; nr: number; kods: string[] }; // 94-07: bez grada (ime stanice s karte jezika)
export type LernDaten = { linien: { id: string }[]; stationen: LernStation[]; begriffe: LernBegriff[] }; // ime linije: lernen.linie_<id>

export type WortStand = { k: number; f: string; r: number; x: number }; // kutija, na redu (YYYY-MM-DD), točno, krivo
export type LernStand = {
  w: Record<string, WortStand>;
  tage: Record<string, number>; // datum → broj odgovora
  z?: Record<string, { r: number; x: number }>; // linija „Brojevi“ po stanici
  k?: Record<string, number>; // Kontrolni kolodvor: „<linija>-<zona>“ → najbolji postotak
  zug?: Record<string, number>; // DEKORACIJA (odluka Kresimira 2. 12. 2026): položaj vlaka po liniji = broj uspješnih vožnji (≥ 70 %)
  fahrten?: number; // broj odvoženih vožnji (statistika)
};

export const INTERVALL = [0, 1, 3, 7, 16, 35]; // dana do ponavljanja po kutiji
export const STUFEN = 5;
export const SAVLADANO = STUFEN; // kutija 5 = nakon pet točnih odgovora
export const KONTROLLE = { laenge: 20, quote: 0.8 };
export const FAHRT_ERFOLG = 0.7; // vožnja je uspješna (vlak ide stanicu naprijed, proslava) od 70 % točnih

/** kraj vožnje: brojač vožnji; uspješna vožnja pomakne vlak na liniji jednu stanicu naprijed (samo dekoracija) */
export function fahrtAbschliessen(st: LernStand, linie: string, richtig: number, von: number, stationen: number): LernStand {
  const erfolg = von > 0 && richtig / von >= FAHRT_ERFOLG;
  const alt = st.zug?.[linie] ?? 0;
  const neu = erfolg ? Math.min(alt + 1, Math.max(0, stationen - 1)) : alt;
  return { ...st, fahrten: (st.fahrten ?? 0) + 1, zug: { ...st.zug, [linie]: neu } };
}
export const zugPosition = (st: LernStand, linie: string) => st.zug?.[linie] ?? 0;
const FUNKTIONSWORT = new Set(["veznik", "prijedlog", "cestica", "zamjenica", "uzvik"]); // bez opisa pojma – stupanj 2 = rečenica
// bez Aboa: samo prva stanica na prve tri linije izbornika (Kresimir 25. 12. 2026; prije: prve 3 stanice na svakoj liniji)
export const FREIE_LINIEN = 3;
export const stationFrei = (linien: string[], linie: string, nr: number) => nr === 1 && linien.slice(0, FREIE_LINIEN).includes(linie);
const FAHRT_LAENGE = 10;
const NEU_PRO_FAHRT = 5; // nova riječ dolazi dvaput u istoj vožnji: prepoznavanje, a pri kraju stupanj 2

export const heute = (d = new Date()) =>
  `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}-${String(d.getDate()).padStart(2, "0")}`;
const plusTage = (iso: string, n: number) => {
  const d = new Date(`${iso}T12:00:00`);
  d.setDate(d.getDate() + n);
  return heute(d);
};

// ---------- pohrana (try/catch: privatni prozor, blokirana pohrana) ----------
const KLJUC = (ziel: Sprache) => `wieweit:lernen:${ziel}`;
export function standLaden(ziel: Sprache): LernStand {
  try {
    const roh = localStorage.getItem(KLJUC(ziel));
    if (roh) return JSON.parse(roh) as LernStand;
  } catch {}
  return { w: {}, tage: {} };
}
export function standSpeichern(ziel: Sprache, st: LernStand) {
  try {
    localStorage.setItem(KLJUC(ziel), JSON.stringify(st));
  } catch {}
}

// ---------- napredak ----------
export function antworten(st: LernStand, kod: string, richtig: boolean, tag = heute()): LernStand {
  const alt = st.w[kod] ?? { k: 0, f: tag, r: 0, x: 0 };
  const k = richtig ? Math.min(alt.k + 1, INTERVALL.length - 1) : Math.min(alt.k, 1);
  const neu: WortStand = { k, f: plusTage(tag, richtig ? INTERVALL[k] : 0), r: alt.r + (richtig ? 1 : 0), x: alt.x + (richtig ? 0 : 1) };
  return { ...st, w: { ...st.w, [kod]: neu }, tage: { ...st.tage, [tag]: (st.tage[tag] ?? 0) + 1 } };
}
/** stupanj riječi za prikaz: 1–5, 6 = savladano */
export const stufeVon = (st: LernStand, kod: string) => Math.min((st.w[kod]?.k ?? 0) + 1, STUFEN + 1);
export const zoneKey = (linie: string, zone: string) => `${linie}-${zone}`;
export const zoneStationen = (d: LernDaten, linie: string, zone: string) => d.stationen.filter((s) => s.linie === linie && s.zone === zone);
export const zoneFertig = (d: LernDaten, st: LernStand, linie: string, zone: string) => zoneStationen(d, linie, zone).every((s) => stationFertig(st, s));
export const kontrolleBestanden = (st: LernStand, linie: string, zone: string) => (st.k?.[zoneKey(linie, zone)] ?? 0) >= KONTROLLE.quote * 100;
export function kontrolleSpeichern(st: LernStand, linie: string, zone: string, richtig: number, von: number, tag = heute()): LernStand {
  const key = zoneKey(linie, zone);
  const proz = Math.round((richtig / Math.max(1, von)) * 100);
  return { ...st, k: { ...st.k, [key]: Math.max(st.k?.[key] ?? 0, proz) }, tage: { ...st.tage, [tag]: (st.tage[tag] ?? 0) + von } };
}

export const savladano = (st: LernStand, kod: string) => (st.w[kod]?.k ?? 0) >= SAVLADANO;
/** cijeli postotak iz udjela 0–1: započeto je barem 1, 100 tek kad je sve gotovo */
export const prozentAus = (udio: number) => (udio <= 0 ? 0 : udio >= 1 ? 100 : Math.min(99, Math.max(1, Math.floor(udio * 100))));
/** napredak riječi u postotku: svaki osvojeni stupanj se broji, ne samo naučene riječi */
export const fortschritt = (st: LernStand, kods: string[]) =>
  prozentAus(kods.reduce((z, k) => z + Math.min(st.w[k]?.k ?? 0, SAVLADANO), 0) / Math.max(1, kods.length * SAVLADANO));
export const stationFertig = (st: LernStand, s: LernStation) => s.kods.every((k) => savladano(st, k));
/** prva stanica koja još nije osvojena (redom po liniji) */
export function aktuelleStation(d: LernDaten, st: LernStand, linie: string): LernStation | null {
  return d.stationen.find((s) => s.linie === linie && !stationFertig(st, s)) ?? null;
}
/** dnevni niz: uzastopni dani s barem jednim odgovorom, zaključno s danas ili jučer */
export function serie(st: LernStand, tag = heute()): number {
  let n = 0;
  let d = st.tage[tag] ? tag : plusTage(tag, -1);
  while (st.tage[d]) {
    n++;
    d = plusTage(d, -1);
  }
  return n;
}

// ---------- pitanja ----------
export type LernFrage = {
  kod: string;
  stufe?: number; // 1–5 stupanj riječi, 6 = ponavljanje savladane (prikaz „Stufe 2/5“)
  typ: "erkennen" | "beschreibung" | "umgekehrt" | "schreibweise" | "luecke" | "zahlwort" | "wortzahl" | "rechnen" | "zahlschreib" | "ordinal" | "uhr" | "preis"; // zadnjih 7: linija „Brojevi“ (lib/zahlen.ts)
  frage: string; // tekst pitanja (riječ, značenje ili rečenica s ___)
  hinweis?: string; // kod clozea: riječ na materinjem jeziku (ⓘ)
  optionen: string[];
  richtige: number;
  // paralelni prikaz (dokument 01, odluka Kresimira 2. 12. 2026): isto pitanje na materinjem jeziku, iste četiri pojmovne opcije,
  // drugi redoslijed – točan odgovor nikad pod istim slovom (samo opis pojma i rečenica; kod ostalih bi otkrio odgovor)
  parallel?: { frage: string; optionen: string[]; richtige: number };
};

function mischen<T>(a: T[], zufall: () => number): T[] {
  const b = [...a];
  for (let i = b.length - 1; i > 0; i--) {
    const j = Math.floor(zufall() * (i + 1));
    [b[i], b[j]] = [b[j], b[i]];
  }
  return b;
}

/** paralelni prikaz (materinji jezik) bez slova: iste opcije po abecedi (Kresimir 2. 12. 2026) – nema veze s mjestom u glavnom prikazu */
function parallelOrdnen(richtig: string, falsch: string[], sprache: Sprache): { optionen: string[]; richtige: number } {
  const o = [richtig, ...falsch.slice(0, 3)].sort((a, b) => a.localeCompare(b, sprache, { sensitivity: "base" }));
  return { optionen: o, richtige: o.indexOf(richtig) };
}

/** tri kriva izbora za značenje/riječ: iste vrste, iz iste linije, nikad isto značenje ni isti zapis */
function ablenker(d: LernDaten, b: LernBegriff, sp: Sprache, zufall: () => number): string[] {
  const linie = d.stationen.find((s) => s.kods.includes(b.kod))?.linie;
  const kodsLinie = new Set(d.stationen.filter((s) => s.linie === linie).flatMap((s) => s.kods));
  const richtig = b.w[sp]?.anzeige;
  const kandidaten = d.begriffe.filter(
    (x) => x.kod !== b.kod && !b.gleich.includes(x.kod) && !x.gleich.includes(b.kod) && x.w[sp] && x.w[sp]!.anzeige !== richtig
  );
  const gut = kandidaten.filter((x) => kodsLinie.has(x.kod) && x.vrsta === b.vrsta);
  const izbor = mischen(gut.length >= 3 ? gut : kandidaten, zufall);
  const out: string[] = [];
  for (const x of izbor) {
    const a = x.w[sp]!.anzeige;
    if (!out.includes(a)) out.push(a);
    if (out.length === 3) break;
  }
  return out;
}

export function frageBauen(d: LernDaten, b: LernBegriff, k: number, mutter: Sprache, ziel: Sprache, zufall: () => number = Math.random): LernFrage | null {
  const wz = b.w[ziel];
  const wm = b.w[mutter];
  if (!wz || !wm) return null;
  const saetze = b.s[ziel] ?? [];
  const opis = !FUNKTIONSWORT.has(b.vrsta) ? b.b?.[ziel] : undefined;
  const nachKod = (k2: string) => d.begriffe.find((x) => x.kod === k2)?.w[ziel]?.anzeige;
  const fertig = (typ: LernFrage["typ"], frage: string, richtig: string, falsch: string[], hinweis?: string): LernFrage | null => {
    if (falsch.length < 3) return null;
    const optionen = mischen([richtig, ...falsch.slice(0, 3)], zufall);
    return { kod: b.kod, stufe: Math.min(k + 1, STUFEN + 1), typ, frage, hinweis, optionen, richtige: optionen.indexOf(richtig) };
  };
  const luecke = (nr: number) => {
    const i = Math.min(nr, saetze.length - 1);
    const s = saetze[i];
    if (!s) return null;
    const q = fertig("luecke", s.satz.replace(/\{[^}]*\}/, "___"), s.loesung, s.ablenker, wm.anzeige);
    const m = (b.s[mutter] ?? [])[i]; // ista rečenica (ista šifra -S1/-S2) na materinjem jeziku, distraktori istim redom
    if (q && m && m.ablenker.length >= 3 && mutter !== ziel)
      q.parallel = { frage: m.satz.replace(/\{[^}]*\}/, "___"), ...parallelOrdnen(m.loesung, m.ablenker, mutter) };
    return q;
  };
  const beschreibung = () => {
    if (!opis) return null;
    const falsch = opis.ablenker.map(nachKod).filter((x): x is string => !!x);
    const q = fertig("beschreibung", opis.text, wz.anzeige, falsch);
    const mo = b.b?.[mutter];
    if (q && mo && mutter !== ziel) {
      const mKod = (k2: string) => d.begriffe.find((x) => x.kod === k2)?.w[mutter]?.anzeige;
      const mFalsch = opis.ablenker.map(mKod).filter((x): x is string => !!x);
      if (mFalsch.length >= 3) q.parallel = { frage: mo.text, ...parallelOrdnen(wm.anzeige, mFalsch, mutter) };
    }
    return q;
  };
  const erkennen = () => fertig("erkennen", wz.anzeige, wm.anzeige, ablenker(d, b, mutter, zufall));
  const umgekehrt = () => fertig("umgekehrt", wm.anzeige, wz.anzeige, ablenker(d, b, ziel, zufall));
  const schreib = () => (wz.falsch.length >= 3 ? fertig("schreibweise", wm.anzeige, wz.lemma, wz.falsch) : null);
  // stupanj → vrsta pitanja (s rezervom kad sadržaja nema)
  if (k <= 0) return erkennen();
  if (k === 1) return beschreibung() ?? luecke(0) ?? umgekehrt();
  if (k === 2) return umgekehrt();
  if (k === 3) return schreib() ?? umgekehrt();
  if (k === 4) return luecke(1) ?? schreib() ?? umgekehrt();
  // savladano: mješovito opis / pravopis / rečenica
  const izbor = mischen([beschreibung, schreib, () => luecke(Math.floor(zufall() * 2))], zufall);
  for (const f of izbor) {
    const q = f();
    if (q) return q;
  }
  return umgekehrt();
}

/** Kontrolni kolodvor: 20 pitanja iz cijele zone na liniji, mješovito stupnjevi 2–5 (ne mijenja napredak riječi) */
export function kontrolleBauen(d: LernDaten, linie: string, zone: string, mutter: Sprache, ziel: Sprache, zufall: () => number = Math.random): LernFrage[] {
  const kods = mischen(zoneStationen(d, linie, zone).flatMap((s) => s.kods), zufall).slice(0, KONTROLLE.laenge);
  const nachKod = new Map(d.begriffe.map((b) => [b.kod, b]));
  const out: LernFrage[] = [];
  for (const k of kods) {
    const b = nachKod.get(k);
    const f = b && frageBauen(d, b, 1 + Math.floor(zufall() * 4), mutter, ziel, zufall);
    if (f) out.push({ ...f, kod: `K:${zoneKey(linie, zone)}:${k}`, stufe: undefined });
  }
  return out;
}

/** vožnja: riječi na redu (već viđene, f ≤ danas) iz otključanih stanica, pa nove iz aktualne stanice */
export function fahrtBauen(
  d: LernDaten,
  st: LernStand,
  linie: string,
  mutter: Sprache,
  ziel: Sprache,
  offen: (s: LernStation) => boolean,
  zufall: () => number = Math.random,
  tag = heute()
): LernFrage[] {
  const stationen = d.stationen.filter((s) => s.linie === linie && offen(s));
  const kods = stationen.flatMap((s) => s.kods);
  const faellig = mischen(
    kods.filter((k) => st.w[k] && st.w[k].f <= tag),
    zufall
  ).sort((a, b) => st.w[a].k - st.w[b].k);
  const akt = stationen.find((s) => !stationFertig(st, s));
  // nove riječi iz aktualne stanice; ako je ona pri kraju, i iz sljedećih otključanih
  const neu = kods.filter((k) => !st.w[k]).sort((a, b) => Number(!akt?.kods.includes(a)) - Number(!akt?.kods.includes(b)));
  const nNeu = Math.min(NEU_PRO_FAHRT, neu.length, Math.max(0, Math.ceil((FAHRT_LAENGE - Math.min(faellig.length, FAHRT_LAENGE)) / 2)));
  const neuJetzt = neu.slice(0, nNeu);
  const wiederholen = faellig.slice(0, FAHRT_LAENGE - 2 * neuJetzt.length);
  const nachKod = new Map(d.begriffe.map((b) => [b.kod, b]));
  const bau = (k: string, kiste: number) => {
    const b = nachKod.get(k);
    return b ? frageBauen(d, b, kiste, mutter, ziel, zufall) : null;
  };
  const vorne = mischen([...wiederholen.map((k) => bau(k, st.w[k].k)), ...neuJetzt.map((k) => bau(k, 0))], zufall);
  const hinten = mischen(neuJetzt.map((k) => bau(k, 1)), zufall); // ista nova riječ još jednom, obrnuto
  return [...vorne, ...hinten].filter((f): f is LernFrage => !!f);
}

// materinji jezik igrača (odluka Kresimira 2. 12. 2026): posebna postavka u Fahrgastu, zadano = jezik sučelja; uvijek promjenjiv
const MUTTER_KLJUC = "wieweit:muttersprache";
export function muttersprache(): string {
  try {
    const m = localStorage.getItem(MUTTER_KLJUC);
    if (m) return m;
  } catch {}
  try {
    return localStorage.getItem("wieweit:ui_sprache") || navigator.language || "de-DE";
  } catch {
    return "de-DE";
  }
}
export function mutterspracheSetzen(code: string) {
  try {
    if (code) localStorage.setItem(MUTTER_KLJUC, code);
    else localStorage.removeItem(MUTTER_KLJUC);
  } catch {}
}
export const mutterspracheGesetzt = () => {
  try {
    return localStorage.getItem(MUTTER_KLJUC) ?? "";
  } catch {
    return "";
  }
};

/** materinji jezik iz jezika sučelja: isti jezik ako ga Lernen ima (sr-RS → sr), inače srodni (bs/sr → hr, de-AT → de), ostalo → en */
export function mutterAus(ui: string, sprachen: Sprache[] = LERN_SPRACHEN): Sprache {
  const s = ui.slice(0, 2).toLowerCase();
  if (sprachen.includes(s)) return s;
  const srodni = ["hr", "sr", "bs"].includes(s) ? ["hr", "sr", "bs"].find((x) => sprachen.includes(x)) : undefined;
  return srodni ?? (sprachen.includes("en") ? "en" : (sprachen[0] ?? "en"));
}
