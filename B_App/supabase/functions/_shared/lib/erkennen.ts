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
//
// 65-03a (odluke Kresimira 5. i 6. 12. 2026): ovo je ZAJEDNIČKA JEZGRA (razine, kratke riječi, udaljenost, „Meinst du?“) –
// pravila jezika (članovi, dijakritika, kostur, nastavci, zvuk) su u modulu lib/erkennen/<jezik>.ts. Modul se bira po jeziku
// popisa (Frage.sprache; bez jezika njemački). Jezik bez modula → opći modul (lib/erkennen/allgemein.ts).
// Razlog prepoznavanja (grund) je KOD, ne tekst: exakt, schreibweise, variante, tippfehler:<d>, nah:<d>, gleich_nah:<d>, knapp:<d>,
// klang:<zvuk>, teil, kurz, leer, nichts[:<najbliži>:<d>]; „:mehrere“ = vodi na više odgovora; prihvaćen „Meinst du?“ = ja:<kod>.
import type { Frage } from "./typen.ts";
import { ALLGEMEIN } from "./erkennen/allgemein.ts";
import { BS } from "./erkennen/bs.ts";
import { DE } from "./erkennen/de.ts";
import { EN } from "./erkennen/en.ts";
import { HR } from "./erkennen/hr.ts";
import { SL } from "./erkennen/sl.ts";
import { SR } from "./erkennen/sr.ts";
import type { SprachModul } from "./erkennen/modul.ts";

export type { SprachModul };

// jezici s vlastitim modulom (ostali: opći modul)
const MODULE: Record<string, SprachModul> = { de: DE, hr: HR, sr: SR, bs: BS, sl: SL, en: EN }; // 65-03b: hr, sr, bs, sl; 65-03c: en

export function modulFuer(sprache?: string | null): SprachModul {
  if (!sprache) return DE; // bez jezika: njemački (dosadašnje ponašanje)
  return MODULE[sprache.slice(0, 2).toLowerCase()] ?? ALLGEMEIN;
}

// njemačka pravila pod dosadašnjim imenima (ključ `normalized` u bazi; po jeziku upisa tek 65-03d)
export const normalisieren = (s: string): string => DE.normalisieren(s);
export const leicht = (s: string): string => DE.leicht(s);
export const skelett = (s: string): string => DE.skelett(s);
export const stamm = (sk: string): string => DE.stamm(sk);
export const koelnerPhonetik = (s: string): string => DE.klang(s);

// 65-03d: ključ moderacije po jeziku upisa (answer_reviews / answer_rules / journey_answers.normalized); njemački = normalisieren
export function schluessel(s: string, sprache?: string | null): string {
  const M = modulFuer(sprache);
  return (M.schluessel ?? M.normalisieren)(s);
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

type Eintrag = { roh: string; norm: string; leicht: string; stamm: string; phon: string; kurz: boolean; idxs: number[] };
export type Index = { schluessel: Map<string, number[]>; eintraege: Eintrag[]; modul: SprachModul };

// sprache: jezik popisa (zadano Frage.sprache, inače njemački)
export function indexBauen(frage: Frage, sprache: string | null = frage.sprache ?? null): Index {
  const M = modulFuer(sprache);
  const schluessel = new Map<string, number[]>();
  const proRoh = new Map<string, Eintrag>();
  frage.antworten.forEach((a, i) => {
    // Sprint 25 (O1): prije ponoći server vraća samo vlastiti odgovor, ostala mjesta su null
    if (!a) return;
    for (const roh of [a.n, ...(a.a ?? [])]) {
      const k = M.normalisieren(roh);
      if (!k) continue;
      const liste = schluessel.get(k) || [];
      if (!liste.includes(i)) liste.push(i);
      schluessel.set(k, liste);
      const e = proRoh.get(k);
      if (e) {
        if (!e.idxs.includes(i)) e.idxs.push(i);
      } else {
        const l = M.leicht(roh);
        proRoh.set(k, { roh, norm: k, leicht: l, stamm: M.stamm(M.skelett(roh)), phon: M.klang(roh), kurz: l.length <= 4, idxs: [i] });
      }
    }
  });
  return { schluessel, eintraege: [...proRoh.values()], modul: M };
}

export type Erkennung =
  | { typ: "treffer"; idx: number; korrigiert: boolean; grund: string }
  | { typ: "mehrdeutig"; idxs: number[]; grund: string }
  | { typ: "vorschlag"; idx: number; grund: string }
  | { typ: "nichts"; grund: string };

const ersterIdx = (idxs: Iterable<number>) => Math.min(...idxs); // odgovori su poredani po rijetkosti: manji indeks = češći

function eindeutig(idxs: Set<number>, grund: string): Erkennung | null {
  if (idxs.size === 1) return { typ: "treffer", idx: [...idxs][0], korrigiert: true, grund };
  if (idxs.size > 1) return { typ: "mehrdeutig", idxs: [...idxs].sort((a, b) => a - b), grund: `${grund}:mehrere` };
  return null;
}

export function erkennen(eingabe: string, index: Index): Erkennung {
  const M = index.modul;
  const k = M.normalisieren(eingabe);
  if (!k) return { typ: "nichts", grund: "leer" };

  // 1) točan zapis
  const exakt = index.schluessel.get(k);
  if (exakt) return exakt.length === 1 ? { typ: "treffer", idx: exakt[0], korrigiert: false, grund: "exakt" } : { typ: "mehrdeutig", idxs: exakt, grund: "exakt:mehrere" };

  // 2) umlaut / ß u bilo kojem zapisu, razmaci u složenicama (vrijedi i za kratke riječi)
  const l = M.leicht(eingabe);
  const r2 = eindeutig(new Set(index.eintraege.filter((e) => e.leicht === l).flatMap((e) => e.idxs)), "schreibweise");
  if (r2) return r2;

  // kratke riječi: samo točno (65-03b: modul s kurzVariante dopušta i kostur / nastavke – razina 3)
  const kurz = l.length <= 4;
  if (kurz && !M.kurzVariante) return { typ: "nichts", grund: "kurz" };

  const lang = index.eintraege.filter((e) => !e.kurz);

  // 3) isti kostur (udvojena slova, tipične zamjene, množina/nastavci)
  const st = M.stamm(M.skelett(eingabe));
  const r3 = eindeutig(new Set((M.kurzVariante ? index.eintraege : lang).filter((e) => e.stamm === st).flatMap((e) => e.idxs)), "variante");
  if (r3) return r3;
  if (kurz) return { typ: "nichts", grund: "kurz" };

  // 4) tipfeler: 1 slovo od 5 slova, 2 od 9 slova
  const tol = l.length >= 9 ? 2 : 1;
  const najblizi = new Map<number, number>(); // idx → najmanji abstand
  for (const e of lang) {
    const d = abstand(st, e.stamm, tol + 1);
    if (d > tol + 1) continue;
    for (const i of e.idxs) if (d < (najblizi.get(i) ?? 99)) najblizi.set(i, d);
  }
  const unutar = [...najblizi].filter(([, d]) => d <= tol);
  if (unutar.length === 1) return { typ: "treffer", idx: unutar[0][0], korrigiert: true, grund: `tippfehler:${unutar[0][1]}` };
  if (unutar.length > 1) {
    const dMin = Math.min(...unutar.map(([, d]) => d));
    const kand = unutar.filter(([, d]) => d === dMin).map(([i]) => i);
    if (kand.length === 1) return { typ: "vorschlag", idx: kand[0], grund: `nah:${dMin}` };
    return { typ: "mehrdeutig", idxs: kand.sort((a, b) => a - b), grund: `gleich_nah:${dMin}` };
  }

  // 5) „Meinst du?“: jedno slovo više od dopuštenog (od 7 slova)
  if (l.length >= 7) {
    const knapp = [...najblizi].filter(([, d]) => d === tol + 1).map(([i]) => i);
    if (knapp.length) return { typ: "vorschlag", idx: ersterIdx(knapp), grund: `knapp:${tol + 1}` };
  }

  // 6) „Meinst du?“: isti zvuk
  const ph = M.klang(eingabe);
  if (ph.length >= 3) {
    const klang = lang.filter((e) => e.phon === ph).flatMap((e) => e.idxs);
    if (klang.length) return { typ: "vorschlag", idx: ersterIdx(klang), grund: `klang:${ph}` };
  }

  // 7) „Meinst du?“: jedna riječ iz višedijelnog naziva → najčešći takav odgovor
  if (!k.includes(" ") && k.length >= 4) {
    const teil = index.eintraege.filter((e) => e.norm.includes(" ") && e.norm.split(" ").includes(k)).flatMap((e) => e.idxs);
    if (teil.length) return { typ: "vorschlag", idx: ersterIdx(teil), grund: "teil" };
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
  return { typ: "nichts", grund: bestRoh ? `nichts:${bestRoh}:${bestD > 6 ? ">6" : bestD}` : "nichts" };
}
