// Sprint 52 (odluka Kresimira 1. 12. 2026): linija „Brojevi“ u modu učenja – pitanja se NE spremaju, generiraju se ovdje
// (broj → riječ, riječ → broj, račun, pravopis, redni broj) do 1.000.000. Bez DOM-a. Napredak po stanici (lib/lernen.ts → stand.z).
// hr, de, en su ovdje; svi ostali jezici Učenja u lib/zahlenJezici.ts (novi jezik = novi zapis tamo).
import type { LernFrage, Sprache } from "./lernen";
import { BROJEVI } from "./zahlenJezici";
const iz = <T,>(f: (b: (typeof BROJEVI)[string]) => T) => Object.fromEntries(Object.entries(BROJEVI).map(([k, b]) => [k, f(b)])) as Record<Sprache, T>;

// ---------- hrvatski ----------
const HR_E = ["nula", "jedan", "dva", "tri", "četiri", "pet", "šest", "sedam", "osam", "devet"];
const HR_T = ["deset", "jedanaest", "dvanaest", "trinaest", "četrnaest", "petnaest", "šesnaest", "sedamnaest", "osamnaest", "devetnaest"];
const HR_Z = ["", "", "dvadeset", "trideset", "četrdeset", "pedeset", "šezdeset", "sedamdeset", "osamdeset", "devedeset"];
const HR_H = ["", "sto", "dvjesto", "tristo", "četiristo", "petsto", "šeststo", "sedamsto", "osamsto", "devetsto"];
function hrBis999(n: number, zensko = false): string {
  const h = Math.floor(n / 100), r = n % 100, z = Math.floor(r / 10), e = r % 10;
  const teile: string[] = [];
  if (h) teile.push(HR_H[h]);
  if (r >= 10 && r < 20) teile.push(HR_T[r - 10]);
  else {
    if (z) teile.push(HR_Z[z]);
    if (e) teile.push(zensko && e === 1 ? "jedna" : zensko && e === 2 ? "dvije" : HR_E[e]);
  }
  return teile.join(" ");
}
function hrWort(n: number): string {
  if (n === 0) return HR_E[0];
  if (n === 1_000_000) return "milijun";
  const t = Math.floor(n / 1000), r = n % 1000;
  const teile: string[] = [];
  if (t === 1) teile.push("tisuću");
  else if (t) {
    const zz = t % 100, e = t % 10;
    const tis = zz >= 11 && zz <= 14 ? "tisuća" : e >= 2 && e <= 4 ? "tisuće" : e === 1 ? "tisuća" : "tisuća";
    teile.push(`${hrBis999(t, true)} ${tis}`);
  }
  if (r) teile.push(hrBis999(r));
  return teile.join(" ");
}
const HR_O_E = ["", "prvi", "drugi", "treći", "četvrti", "peti", "šesti", "sedmi", "osmi", "deveti"];
const HR_O_T = ["deseti", "jedanaesti", "dvanaesti", "trinaesti", "četrnaesti", "petnaesti", "šesnaesti", "sedamnaesti", "osamnaesti", "devetnaesti"];
const HR_O_Z = ["", "", "dvadeseti", "trideseti", "četrdeseti", "pedeseti", "šezdeseti", "sedamdeseti", "osamdeseti", "devedeseti"];
function hrOrdinal(n: number): string {
  if (n === 1000) return "tisućiti";
  const h = Math.floor(n / 100), r = n % 100, z = Math.floor(r / 10), e = r % 10;
  const vorne = h ? HR_H[h] + " " : "";
  if (!r) return h === 1 ? "stoti" : `${HR_H[h]}ti`;
  if (r < 10) return vorne + HR_O_E[e];
  if (r < 20) return vorne + HR_O_T[r - 10];
  if (!e) return vorne + HR_O_Z[z];
  return `${vorne}${HR_Z[z]} ${HR_O_E[e]}`;
}

// ---------- njemački ----------
const DE_E = ["null", "eins", "zwei", "drei", "vier", "fünf", "sechs", "sieben", "acht", "neun"];
const DE_T = ["zehn", "elf", "zwölf", "dreizehn", "vierzehn", "fünfzehn", "sechzehn", "siebzehn", "achtzehn", "neunzehn"];
const DE_Z = ["", "", "zwanzig", "dreißig", "vierzig", "fünfzig", "sechzig", "siebzig", "achtzig", "neunzig"];
function deBis99(r: number): string {
  if (r < 10) return DE_E[r];
  if (r < 20) return DE_T[r - 10];
  const z = Math.floor(r / 10), e = r % 10;
  return e ? `${e === 1 ? "ein" : DE_E[e]}und${DE_Z[z]}` : DE_Z[z];
}
function deBis999(n: number): string {
  const h = Math.floor(n / 100), r = n % 100;
  return (h ? (h === 1 ? "hundert" : `${DE_E[h]}hundert`) : "") + (r ? deBis99(r) : "");
}
function deWort(n: number): string {
  if (n === 0) return "null";
  if (n === 1_000_000) return "eine Million";
  const t = Math.floor(n / 1000), r = n % 1000;
  return (t ? (t === 1 ? "tausend" : `${deBis999(t).replace(/eins$/, "ein")}tausend`) : "") + (r ? deBis999(r) : "");
}
function deOrdinal(n: number): string {
  const sonder: Record<number, string> = { 1: "erste", 3: "dritte", 7: "siebte", 8: "achte" };
  const r = n % 100;
  if (n < 20) return sonder[n] ?? `${deWort(n)}te`;
  if (r && r < 20) return deWort(n - r) + (sonder[r] ?? `${deWort(r)}te`);
  return `${deWort(n)}ste`;
}

// ---------- engleski (britanski, „and“ iza stotica) ----------
const EN_E = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine"];
const EN_T = ["ten", "eleven", "twelve", "thirteen", "fourteen", "fifteen", "sixteen", "seventeen", "eighteen", "nineteen"];
const EN_Z = ["", "", "twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety"];
function enBis99(r: number): string {
  if (r < 10) return EN_E[r];
  if (r < 20) return EN_T[r - 10];
  const z = Math.floor(r / 10), e = r % 10;
  return e ? `${EN_Z[z]}-${EN_E[e]}` : EN_Z[z];
}
function enBis999(n: number, und: boolean): string {
  const h = Math.floor(n / 100), r = n % 100;
  if (!h) return r ? (und ? "and " : "") + enBis99(r) : "";
  return `${EN_E[h]} hundred` + (r ? ` and ${enBis99(r)}` : "");
}
function enWort(n: number): string {
  if (n === 0) return "zero";
  if (n === 1_000_000) return "one million";
  const t = Math.floor(n / 1000), r = n % 1000;
  const teile: string[] = [];
  if (t) teile.push(`${enBis999(t, false)} thousand`);
  if (r) teile.push(enBis999(r, !!t));
  return teile.join(" ");
}
const EN_O: Record<string, string> = { one: "first", two: "second", three: "third", five: "fifth", eight: "eighth", nine: "ninth", twelve: "twelfth" };
function enOrdinal(n: number): string {
  const w = enWort(n);
  const m = w.match(/([a-z]+)$/)!;
  const letzt = m[1];
  const neu = EN_O[letzt] ?? (letzt.endsWith("y") ? `${letzt.slice(0, -1)}ieth` : `${letzt}th`);
  return w.slice(0, -letzt.length) + neu;
}

export const zahlWort: Record<Sprache, (n: number) => string> = { ...iz((b) => b.wort), hr: hrWort, de: deWort, en: enWort };
export const ordinalWort: Record<Sprache, (n: number) => string> = { ...iz((b) => b.ord), hr: hrOrdinal, de: deOrdinal, en: enOrdinal };

// ---------- sat (govorni oblik, 12 sati; min = 0 | 15 | 30 | 45) ----------
const sat12 = (h: number) => ((h - 1 + 12) % 12) + 1;
const hrSati = (h: number) => (h === 1 ? "jedan sat" : h >= 2 && h <= 4 ? `${hrWort(h)} sata` : `${hrWort(h)} sati`);
export const uhrWort: Record<Sprache, (h: number, m: number) => string> = {
  ...iz((b) => b.uhr),
  de: (h, m) => {
    const a = sat12(h), b = sat12(h + 1);
    const w = (x: number) => deWort(x);
    if (m === 0) return `${a === 1 ? "ein" : w(a)} Uhr`;
    if (m === 15) return `Viertel nach ${w(a)}`;
    if (m === 30) return `halb ${w(b)}`;
    return `Viertel vor ${w(b)}`;
  },
  hr: (h, m) => {
    const a = sat12(h), b = sat12(h + 1);
    if (m === 0) return hrSati(a);
    if (m === 15) return `${hrWort(a)} i petnaest`;
    if (m === 30) return `pola ${hrWort(b)}`;
    return `petnaest do ${hrWort(b)}`;
  },
  en: (h, m) => {
    const a = sat12(h), b = sat12(h + 1);
    if (m === 0) return `${enWort(a)} o'clock`;
    if (m === 15) return `quarter past ${enWort(a)}`;
    if (m === 30) return `half past ${enWort(a)}`;
    return `quarter to ${enWort(b)}`;
  },
};

// ---------- cijene (euro i cent) ----------
const hrEura = (n: number) => (n % 10 === 1 && n % 100 !== 11 ? "euro" : "eura");
const hrCenti = (n: number) => (n % 10 === 1 && n % 100 !== 11 ? "cent" : [2, 3, 4].includes(n % 10) && ![12, 13, 14].includes(n % 100) ? "centa" : "centi");
export const preisWort: Record<Sprache, (cent: number) => string> = {
  ...iz((b) => b.preis),
  de: (c) => {
    const e = Math.floor(c / 100), r = c % 100;
    if (!e) return `${deWort(r)} Cent`;
    const eu = `${e === 1 ? "ein" : deWort(e)} Euro`;
    return r ? `${eu} ${deWort(r)}` : eu;
  },
  hr: (c) => {
    const e = Math.floor(c / 100), r = c % 100;
    const eu = e ? `${hrWort(e)} ${hrEura(e)}` : "";
    const ce = r ? `${hrWort(r)} ${hrCenti(r)}` : "";
    return eu && ce ? `${eu} i ${ce}` : eu || ce;
  },
  en: (c) => {
    const e = Math.floor(c / 100), r = c % 100;
    if (!e) return `${enWort(r)} cent${r === 1 ? "" : "s"}`;
    const eu = `${enWort(e)} euro${e === 1 ? "" : "s"}`;
    return r ? `${eu} ${enWort(r)}` : eu;
  },
};

// ---------- stanice linije „Brojevi“ ----------
export type ZahlArt = "wort" | "zahl" | "rechnen" | "schreib" | "ordinal" | "uhr" | "preis";
export type ZahlStation = { id: string; nr: number; von: number; bis: number; arten: ZahlArt[]; schritt?: number };
export const ZAHLEN_LINIE = "Z";
export const ZAHLEN_STATIONEN: ZahlStation[] = [
  { id: "Z-1", nr: 1, von: 0, bis: 10, arten: ["wort", "zahl"] },
  { id: "Z-2", nr: 2, von: 11, bis: 20, arten: ["wort", "zahl", "schreib"] },
  { id: "Z-3", nr: 3, von: 10, bis: 100, schritt: 10, arten: ["wort", "zahl", "schreib"] },
  { id: "Z-4", nr: 4, von: 21, bis: 99, arten: ["wort", "zahl", "schreib"] },
  { id: "Z-5", nr: 5, von: 2, bis: 100, arten: ["rechnen"] },
  { id: "Z-6", nr: 6, von: 100, bis: 999, arten: ["wort", "zahl", "schreib"] },
  { id: "Z-7", nr: 7, von: 1000, bis: 9999, arten: ["wort", "zahl"] },
  { id: "Z-8", nr: 8, von: 10000, bis: 1_000_000, arten: ["wort", "zahl"] },
  { id: "Z-9", nr: 9, von: 1, bis: 31, arten: ["ordinal"] },
  { id: "Z-10", nr: 10, von: 32, bis: 1000, arten: ["ordinal"] },
  // odluka Kresimira 1. 12. 2026: na liniju „Brojevi“ i sat i cijene
  { id: "Z-11", nr: 11, von: 0, bis: 30, schritt: 30, arten: ["uhr"] }, // pune i pola sata
  { id: "Z-12", nr: 12, von: 0, bis: 45, schritt: 15, arten: ["uhr"] }, // i četvrti
  { id: "Z-13", nr: 13, von: 10, bis: 1000, arten: ["preis"] }, // do 10 €
  { id: "Z-14", nr: 14, von: 100, bis: 10000, arten: ["preis"] }, // do 100 €
];
export const ZAHL_FERTIG = { richtig: 20, quote: 0.8 }; // stanica osvojena: barem 20 točnih uz barem 80 %

function mischen<T>(a: T[], z: () => number): T[] {
  const b = [...a];
  for (let i = b.length - 1; i > 0; i--) {
    const j = Math.floor(z() * (i + 1));
    [b[i], b[j]] = [b[j], b[i]];
  }
  return b;
}
const rund = (n: number, s: ZahlStation) => {
  if (s.schritt) return Math.round(n / s.schritt) * s.schritt;
  if (s.von >= 10000) return Math.round(n / 1000) * 1000; // velike brojke „okrugle“ (npr. 345.000)
  return Math.round(n);
};
function zahlZiehen(s: ZahlStation, z: () => number): number {
  return Math.min(s.bis, Math.max(s.von, rund(s.von + z() * (s.bis - s.von), s)));
}
/** tri kriva broja: zamijenjene znamenke, susjedi, pogrešna desetica / tisućica */
function falscheZahlen(n: number, s: ZahlStation, z: () => number): number[] {
  const str = String(n);
  const kand = new Set<number>();
  if (str.length >= 2) kand.add(Number(str.slice(0, -2) + str.slice(-1) + str.slice(-2, -1))); // 57 → 75
  const korak = s.schritt ?? (n >= 10000 ? 1000 : 1);
  kand.add(n + korak);
  kand.add(n - korak);
  kand.add(n + 10 * korak);
  kand.add(n - 10 * korak);
  if (n >= 100) kand.add(n + 100 * korak);
  const ok = [...kand].filter((x) => x !== n && x >= 0 && x <= 1_000_000 && Number.isInteger(x));
  return mischen(ok, z).slice(0, 3);
}
/** tri kriva zapisa riječi: udvojeno/ispušteno slovo, zamjena susjednih slova, tipične zamjene jezika */
function falschGeschrieben(w: string, sp: Sprache, z: () => number): string[] {
  const out = new Set<string>();
  const regeln: [RegExp, string][] =
    sp === "de"
      ? [[/ß/, "ss"], [/ie/, "ei"], [/zehn/, "zen"], [/sieb/, "sieben"], [/ch/, "sch"], [/ö/, "o"], [/ü/, "u"]]
      : sp === "hr"
        ? [[/č/, "ć"], [/ć/, "č"], [/ije/, "je"], [/st/, "s"], [/naest/, "nest"], [/š/, "s"]]
        : sp === "en"
          ? [[/ty/, "tie"], [/for/, "four"], [/ou/, "o"], [/th/, "t"], [/ee/, "e"], [/ve/, "f"]]
          : [];
  // ostali jezici: jedno slovo bez kvačice ili naglaska (veintidós → veintidos)
  const kvacice = [...w].flatMap((c, i) => { const b = c.normalize("NFD").replace(/[\u0300-\u036f]/g, ""); return !regeln.length && b && b !== c ? [w.slice(0, i) + b + w.slice(i + 1)] : []; });
  for (const x of mischen(kvacice, z).slice(0, 2)) out.add(x);
  for (const [re, neu] of mischen(regeln, z)) if (re.test(w)) out.add(w.replace(re, neu));
  for (let i = 0; out.size < 6 && i < 20; i++) {
    const k = 1 + Math.floor(z() * (w.length - 2));
    if (/[ -]/.test(w[k]) || /[ -]/.test(w[k + 1] ?? "")) continue;
    out.add(i % 2 ? w.slice(0, k) + w[k] + w.slice(k) : w.slice(0, k) + w.slice(k + 1)); // udvojeno / ispušteno slovo
  }
  return mischen([...out].filter((x) => x !== w && x.length > 1), z).slice(0, 3);
}

/** jedno pitanje za stanicu linije „Brojevi“ na ciljnom jeziku */
export function zahlFrage(s: ZahlStation, ziel: Sprache, z: () => number = Math.random): LernFrage {
  const art = s.arten[Math.floor(z() * s.arten.length)];
  const W = zahlWort[ziel];
  const kod = `${ZAHLEN_LINIE}:${s.id}`;
  const fertig = (typ: LernFrage["typ"], frage: string, richtig: string, falsch: string[]): LernFrage => {
    const optionen = mischen([richtig, ...falsch.slice(0, 3)], z);
    return { kod, typ, frage, optionen, richtige: optionen.indexOf(richtig) };
  };
  const fmt = (n: number) => n.toLocaleString("de-DE");
  if (art === "rechnen") {
    const plus = z() < 0.6;
    const a = 2 + Math.floor(z() * 60), b = 2 + Math.floor(z() * 38);
    const [x, y] = plus ? [a, b] : [Math.max(a, b), Math.min(a, b)];
    const erg = plus ? x + y : x - y;
    const falsch = [...new Set([erg + 10, erg - 10, erg + 1, erg - 1, Number(String(erg).split("").reverse().join(""))])]
      .filter((v) => v !== erg && v >= 0);
    return fertig("rechnen", `${x} ${plus ? "+" : "−"} ${y} = ?`, W(erg), mischen(falsch, z).slice(0, 3).map(W));
  }
  if (art === "uhr") {
    const minute = (m: number) => (s.schritt === 30 ? [0, 30] : [0, 15, 30, 45])[m];
    const izbor = s.schritt === 30 ? 2 : 4;
    const h = 1 + Math.floor(z() * 12), m = minute(Math.floor(z() * izbor));
    const U = uhrWort[ziel];
    // krivi izbori: sat više/manje (halb vier ≠ 4:30), druga četvrt istog sata
    const kand = [[h + 1, m], [h - 1, m], [h, (m + 30) % 60], [h, (m + 15) % 60], [h, (m + 45) % 60]]
      .map(([a, b]) => U(((a - 1 + 12) % 12) + 1, b))
      .filter((x, i, arr) => x !== U(h, m) && arr.indexOf(x) === i);
    return fertig("uhr", `${h}:${String(m).padStart(2, "0")}`, U(h, m), mischen(kand, z).slice(0, 3));
  }
  if (art === "preis") {
    const c = Math.max(s.von, Math.round((s.von + z() * (s.bis - s.von)) / 10) * 10); // cijene na 10 centi
    const P = preisWort[ziel];
    const e = Math.floor(c / 100), rc = c % 100;
    // krivi izbori: zamijenjeni euro i cent, susjedni iznosi
    const kand = [rc * 100 + e, c + 100, c - 100, c + 10, c - 10, e * 100 + ((rc + 50) % 100)].filter((x) => x > 0 && x !== c);
    const fmtP = `${e},${String(rc).padStart(2, "0")} €`;
    return fertig("preis", fmtP, P(c), [...new Set(mischen(kand, z).map(P))].filter((x) => x !== P(c)).slice(0, 3));
  }
  if (art === "ordinal") {
    const bis = Math.min(s.bis, BROJEVI[ziel]?.ordBis ?? 1000); // irski i malteški: redni samo do 100
    const n = zahlZiehen({ ...s, bis }, z);
    const kand = falscheZahlen(n, s, z).filter((v) => v >= 1 && v <= bis);
    const falsch = [...new Set([...kand, n - 2, n - 20, n + 2])].filter((v) => v >= 1 && v <= bis && v !== n).slice(0, 3);
    return fertig("ordinal", `${n}.`, ordinalWort[ziel](n), falsch.map((v) => ordinalWort[ziel](v)));
  }
  const n = zahlZiehen(s, z);
  if (art === "zahl") return fertig("wortzahl", W(n), fmt(n), falscheZahlen(n, s, z).map(fmt));
  if (art === "schreib") {
    const f = falschGeschrieben(W(n), ziel, z);
    if (f.length >= 3) return fertig("zahlschreib", fmt(n), W(n), f);
  }
  return fertig("zahlwort", fmt(n), W(n), falscheZahlen(n, s, z).map(W));
}

export const zahlenFahrt = (s: ZahlStation, ziel: Sprache, z: () => number = Math.random, laenge = 10): LernFrage[] =>
  Array.from({ length: laenge }, () => zahlFrage(s, ziel, z));
