// AUTOMATSKI KOPIRANO iz web/lib/ (npm run supabase:sync) – ne uređivati ovdje.
// Prepoznavanje odgovora (bez DOM-a – kasnije prelazi na server). Pravila: B_App/CLAUDE.md.
// Odluke 17. 11. 2026:
// 1) male pogreške se prihvaćaju ODMAH, bez pitanja; „Meinst du X?“ samo kad igra nije sigurna
// 2) kratke riječi (do 4 slova) samo točno, uz varijante umlauta (ä = ae = a, ö = oe = o, ü = ue = u, ß = ss = s)
// 3) ispravak nikad ne smije jedan točan odgovor pretvoriti u drugi: točan zapis uvijek pobjeđuje,
//    a kad je unos blizu dvaju odgovora, igra pita.
//
// Razine (redom):
//   exakt          normalizirano isto (velika/mala slova, ä→ae, naglasci, interpunkcija, članovi)
//   Schreibweise   isto uz umlaut u svim zapisima i bez razmaka (Munchen = München, Apfel Kuchen = Apfelkuchen)
//   Schreibvariante isti „kostur“: udvojena slova, ck/k, tz/z, dt/t, th/t, ph/f, ie/i, y/i, c/k, v/f,
//                  rastezni h, jednina/množina i padežni nastavci (Erdbeeren = Erdbeere, Kafee = Kaffee)
//   Tippfehler     1 slovo (od 5 slova) ili 2 slova (od 9 slova) razlike u kosturu, uključivo zamijenjena susjedna slova
//   → sve gore = prihvaćeno odmah (ako vodi na točno jedan odgovor)
//   Meinst du      jedno slovo više od dopuštenog (od 7 slova), isti zvuk (Kölner Phonetik), dio višedijelnog naziva
import type { Frage } from "./typen.ts";

const ARTIKEL = /^(der|die|das|den|dem|des|ein|eine|einen|einem|einer) /;

export function normalisieren(s: string): string {
  let t = s.toLowerCase().trim();
  t = t.replace(/ä/g, "ae").replace(/ö/g, "oe").replace(/ü/g, "ue").replace(/ß/g, "ss");
  t = t.normalize("NFD").replace(/[̀-ͯ]/g, "");
  t = t.replace(/[-–—_/.,;:!?'"„“”‚‘’()[\]{}&*]/g, " "); // + i # ostaju (C, C++, C#)
  t = t.replace(/\s+/g, " ").trim();
  t = t.replace(ARTIKEL, "");
  return t;
}

// umlaut i ß u svim zapisima, bez razmaka
export function leicht(s: string): string {
  return normalisieren(s).replace(/ae/g, "a").replace(/oe/g, "o").replace(/ue/g, "u").replace(/ss/g, "s").replace(/ /g, "");
}

// „kostur“ riječi: tipične njemačke zamjene i udvojena slova
export function skelett(s: string): string {
  let t = leicht(s);
  t = t.replace(/sch/g, "§").replace(/ch/g, "χ"); // zaštita prije c → k
  t = t.replace(/ck/g, "k").replace(/tz/g, "z").replace(/dt/g, "t").replace(/th/g, "t").replace(/ph/g, "f").replace(/qu/g, "kw");
  t = t.replace(/ie/g, "i").replace(/y/g, "i").replace(/c/g, "k").replace(/v/g, "f");
  t = t.replace(/([aeiou])h(?![aeiou])/g, "$1"); // rastezni h: Kohl = Kol
  t = t.replace(/(.)\1+/g, "$1"); // udvojena slova
  return t;
}

// bez nastavka množine / padeža (ostaje barem 4 slova)
export function stamm(sk: string): string {
  const m = sk.match(/^(.{4,}?)(en|er|es|n|e|s)$/);
  return m ? m[1] : sk;
}

// Damerau-Levenshtein (zamjena susjednih slova = 1), s gornjom granicom
export function abstand(a: string, b: string, max = 2): number {
  if (Math.abs(a.length - b.length) > max) return max + 1;
  const n = a.length, m = b.length;
  let pp: number[] = [];
  let p = Array.from({ length: m + 1 }, (_, j) => j);
  for (let i = 1; i <= n; i++) {
    const c = [i];
    let zeileMin = i;
    for (let j = 1; j <= m; j++) {
      let v = Math.min(p[j] + 1, c[j - 1] + 1, p[j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1));
      if (i > 1 && j > 1 && a[i - 1] === b[j - 2] && a[i - 2] === b[j - 1]) v = Math.min(v, pp[j - 2] + 1);
      c.push(v);
      if (v < zeileMin) zeileMin = v;
    }
    if (zeileMin > max) return max + 1;
    pp = p;
    p = c;
  }
  return p[m];
}

// Kölner Phonetik (zvuk riječi), za „Meinst du?“ kod jače pogrešnog zapisa
export function koelnerPhonetik(s: string): string {
  const w = normalisieren(s).replace(/[^a-z]/g, "").toUpperCase();
  let code = "";
  for (let i = 0; i < w.length; i++) {
    const c = w[i], v = w[i - 1] ?? "", n = w[i + 1] ?? "";
    let z = "";
    if ("AEIJOUY".includes(c)) z = "0";
    else if (c === "H") z = "";
    else if (c === "B") z = "1";
    else if (c === "P") z = n === "H" ? "3" : "1";
    else if (c === "D" || c === "T") z = "CSZ".includes(n) && n ? "8" : "2";
    else if ("FVW".includes(c)) z = "3";
    else if ("GKQ".includes(c)) z = "4";
    else if (c === "C") {
      if (i === 0) z = "AHKLOQRUX".includes(n) && n ? "4" : "8";
      else z = "SZ".includes(v) || !("AHKOQUX".includes(n) && n) ? "8" : "4";
    } else if (c === "X") z = "CKQ".includes(v) && v ? "8" : "48";
    else if (c === "L") z = "5";
    else if (c === "M" || c === "N") z = "6";
    else if (c === "R") z = "7";
    else if (c === "S" || c === "Z") z = "8";
    code += z;
  }
  let out = "";
  for (const ch of code) if (ch !== out[out.length - 1]) out += ch;
  if (!out) return "";
  return out[0] + out.slice(1).replace(/0/g, "");
}

type Eintrag = { roh: string; norm: string; leicht: string; stamm: string; phon: string; kurz: boolean; idxs: number[] };
export type Index = { schluessel: Map<string, number[]>; eintraege: Eintrag[] };

export function indexBauen(frage: Frage): Index {
  const schluessel = new Map<string, number[]>();
  const proRoh = new Map<string, Eintrag>();
  frage.antworten.forEach((a, i) => {
    // Sprint 25 (O1): prije ponoći server vraća samo vlastiti odgovor, ostala mjesta su null
    if (!a) return;
    for (const roh of [a.n, ...(a.a ?? [])]) {
      const k = normalisieren(roh);
      if (!k) continue;
      const liste = schluessel.get(k) || [];
      if (!liste.includes(i)) liste.push(i);
      schluessel.set(k, liste);
      const e = proRoh.get(k);
      if (e) {
        if (!e.idxs.includes(i)) e.idxs.push(i);
      } else {
        const l = leicht(roh);
        proRoh.set(k, { roh, norm: k, leicht: l, stamm: stamm(skelett(roh)), phon: koelnerPhonetik(roh), kurz: l.length <= 4, idxs: [i] });
      }
    }
  });
  return { schluessel, eintraege: [...proRoh.values()] };
}

export type Erkennung =
  | { typ: "treffer"; idx: number; korrigiert: boolean; grund: string }
  | { typ: "mehrdeutig"; idxs: number[]; grund: string }
  | { typ: "vorschlag"; idx: number; grund: string }
  | { typ: "nichts"; grund: string };

const ersterIdx = (idxs: Iterable<number>) => Math.min(...idxs); // odgovori su poredani po rijetkosti: manji indeks = češći

function eindeutig(idxs: Set<number>, grund: string): Erkennung | null {
  if (idxs.size === 1) return { typ: "treffer", idx: [...idxs][0], korrigiert: true, grund };
  if (idxs.size > 1) return { typ: "mehrdeutig", idxs: [...idxs].sort((a, b) => a - b), grund: `${grund}, passt zu mehreren` };
  return null;
}

export function erkennen(eingabe: string, index: Index): Erkennung {
  const k = normalisieren(eingabe);
  if (!k) return { typ: "nichts", grund: "leer" };

  // 1) točan zapis
  const exakt = index.schluessel.get(k);
  if (exakt) return exakt.length === 1 ? { typ: "treffer", idx: exakt[0], korrigiert: false, grund: "exakt" } : { typ: "mehrdeutig", idxs: exakt, grund: "exakt, mehrere" };

  // 2) umlaut / ß u bilo kojem zapisu, razmaci u složenicama (vrijedi i za kratke riječi)
  const l = leicht(eingabe);
  const r2 = eindeutig(new Set(index.eintraege.filter((e) => e.leicht === l).flatMap((e) => e.idxs)), "Schreibweise");
  if (r2) return r2;

  // kratke riječi: samo točno
  if (l.length <= 4) return { typ: "nichts", grund: "kurzes Wort – nur exakt" };

  const lang = index.eintraege.filter((e) => !e.kurz);

  // 3) isti kostur (udvojena slova, tipične zamjene, množina/nastavci)
  const st = stamm(skelett(eingabe));
  const r3 = eindeutig(new Set(lang.filter((e) => e.stamm === st).flatMap((e) => e.idxs)), "Schreibvariante");
  if (r3) return r3;

  // 4) tipfeler: 1 slovo od 5 slova, 2 od 9 slova
  const tol = l.length >= 9 ? 2 : 1;
  const najblizi = new Map<number, number>(); // idx → najmanji abstand
  for (const e of lang) {
    const d = abstand(st, e.stamm, tol + 1);
    if (d > tol + 1) continue;
    for (const i of e.idxs) if (d < (najblizi.get(i) ?? 99)) najblizi.set(i, d);
  }
  const unutar = [...najblizi].filter(([, d]) => d <= tol);
  if (unutar.length === 1) return { typ: "treffer", idx: unutar[0][0], korrigiert: true, grund: `Tippfehler (${unutar[0][1]})` };
  if (unutar.length > 1) {
    const dMin = Math.min(...unutar.map(([, d]) => d));
    const kand = unutar.filter(([, d]) => d === dMin).map(([i]) => i);
    if (kand.length === 1) return { typ: "vorschlag", idx: kand[0], grund: `nah an mehreren Antworten (${dMin})` };
    return { typ: "mehrdeutig", idxs: kand.sort((a, b) => a - b), grund: `gleich nah an mehreren (${dMin})` };
  }

  // 5) „Meinst du?“: jedno slovo više od dopuštenog (od 7 slova)
  if (l.length >= 7) {
    const knapp = [...najblizi].filter(([, d]) => d === tol + 1).map(([i]) => i);
    if (knapp.length) return { typ: "vorschlag", idx: ersterIdx(knapp), grund: `knapp daneben (${tol + 1})` };
  }

  // 6) „Meinst du?“: isti zvuk
  const ph = koelnerPhonetik(eingabe);
  if (ph.length >= 3) {
    const klang = lang.filter((e) => e.phon === ph).flatMap((e) => e.idxs);
    if (klang.length) return { typ: "vorschlag", idx: ersterIdx(klang), grund: `klingt gleich (${ph})` };
  }

  // 7) „Meinst du?“: jedna riječ iz višedijelnog naziva → najčešći takav odgovor
  if (!k.includes(" ") && k.length >= 4) {
    const teil = index.eintraege.filter((e) => e.norm.includes(" ") && e.norm.split(" ").includes(k)).flatMap((e) => e.idxs);
    if (teil.length) return { typ: "vorschlag", idx: ersterIdx(teil), grund: "Teil eines Namens" };
  }

  // za Testmodus: najbliži odgovor
  let bestRoh = "", bestD = 99;
  for (const e of lang) {
    const d = abstand(st, e.stamm, 6);
    if (d < bestD) {
      bestD = d;
      bestRoh = e.roh;
    }
  }
  return { typ: "nichts", grund: bestRoh ? `nicht gefunden – am nächsten: ${bestRoh} (Abstand ${bestD > 6 ? ">6" : bestD})` : "nicht gefunden" };
}
