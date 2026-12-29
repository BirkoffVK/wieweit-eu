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
//   Meinst du      razlikovna riječ višedijelnog naziva (92-05: Garda → Lago di Garda), jedno slovo više od dopuštenog (od 7 slova), isti zvuk (Kölner Phonetik)
//
// 65-03a (odluke Kresimira 5. i 6. 12. 2026): ovo je ZAJEDNIČKA JEZGRA (razine, kratke riječi, udaljenost, „Meinst du?“) –
// pravila jezika (članovi, dijakritika, kostur, nastavci, zvuk) su u modulu lib/erkennen/<jezik>.ts. Modul se bira po jeziku
// popisa (Frage.sprache; bez jezika njemački). Jezik bez modula → opći modul (lib/erkennen/allgemein.ts).
// Razlog prepoznavanja (grund) je KOD, ne tekst: exakt, schreibweise, variante, tippfehler:<d>, nah:<d>, gleich_nah:<d>, knapp:<d>,
// klang:<zvuk>, teil, kurz, leer, nichts[:<najbliži>:<d>]; „:mehrere“ = vodi na više odgovora; prihvaćen „Meinst du?“ = ja:<kod>.
// 92-03: pismo, pismo:tippfehler:<d> – unos i naziv na različitom pismu (lib/erkennen/pismo.ts).
// 92-05: teil, teil:tippfehler:<d>, teil:mehrere, teil:gemeinsam – razlikovna riječ (umjesto starog „dio višedijelnog naziva“).
// 92-09: falsch – unos koji je moderacija već odbila (answer_rules kind = 'falsch'; Index.falsch puni server).
import type { Frage } from "./typen.ts";
import { ALLGEMEIN } from "./erkennen/allgemein.ts";
import { BS } from "./erkennen/bs.ts";
import { DE } from "./erkennen/de.ts";
import { EN } from "./erkennen/en.ts";
import { FUNKTIONSWOERTER, mitFunktionswoertern } from "./erkennen/funktionswoerter.ts";
import { latKostur, nichtLatein } from "./erkennen/pismo.ts";
import { ENDUNGEN, mitEndungen } from "./erkennen/endungen.ts";
import { HR } from "./erkennen/hr.ts";
import { SL } from "./erkennen/sl.ts";
import { SR } from "./erkennen/sr.ts";
import type { SprachModul } from "./erkennen/modul.ts";

export type { SprachModul };

// jezici s vlastitim modulom (ostali: opći modul)
const EIGENE: Record<string, SprachModul> = { de: DE, hr: HR, sr: SR, bs: BS, sl: SL, en: EN }; // 65-03b: hr, sr, bs, sl; 65-03c: en
// 92-02 / 92-04: jezik = njegov modul (ili opći) + nastavci (lib/erkennen/endungen.ts) + članovi i veznici (lib/erkennen/funktionswoerter.ts)
const MODULE: Record<string, SprachModul> = { ...EIGENE };
for (const j of new Set([...Object.keys(ENDUNGEN), ...Object.keys(FUNKTIONSWOERTER)])) {
  let M = EIGENE[j] ?? ALLGEMEIN;
  if (ENDUNGEN[j]) M = mitEndungen(M, ENDUNGEN[j]);
  if (FUNKTIONSWOERTER[j]) M = mitFunktionswoertern(M, FUNKTIONSWOERTER[j]);
  MODULE[j] = M;
}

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

type Eintrag = { roh: string; norm: string; leicht: string; stamm: string; phon: string; kurz: boolean; idxs: number[]; lat: string; fremd: boolean };
// 92-05: riječ odgovora (iz naziva i aliasa, bez članova i veznika); razl = razlikovna: samo u tom odgovoru pitanja, od 4 slova; geteilt = u više odgovora
type Wort = { k: string; lat: string; fremd: boolean; idx: number; razl: boolean; geteilt: boolean };
// falsch (92-09): ključevi moderacije odbijenih unosa tog pitanja – puni ga server, nikad ne ide u preglednik
export type Index = { schluessel: Map<string, number[]>; eintraege: Eintrag[]; modul: SprachModul; woerter: Wort[]; falsch?: Set<string> };

const wortKey = (M: SprachModul, w: string) => M.stamm(M.skelett(w));
// tolerancija tipfelera po duljini (kao za cijeli naziv): do 4 slova samo točno, 1 od 5, 2 od 9
const toleranz = (n: number) => (n >= 9 ? 2 : n >= 5 ? 1 : 0);

// 92-05: razlikovne riječi odgovora – iz baze (Antwort.r, `kurz`) ili izračunate iz popisa dana (isti kod puni bazu, 92-07)
function woerterBauen(frage: Frage, M: SprachModul, ohneBaza = false): Wort[] {
  const pro = new Map<number, Map<string, Wort & { n: number }>>();
  frage.antworten.forEach((a, i) => {
    if (!a) return;
    const m = new Map<string, Wort & { n: number }>();
    for (const roh of [a.n, ...(a.a ?? [])])
      for (const w of M.normalisieren(roh).split(" ")) {
        const k = wortKey(M, w);
        if (k && !m.has(k)) m.set(k, { k, lat: latKostur(w), fremd: nichtLatein(w), idx: i, razl: false, geteilt: false, n: M.leicht(w).length });
      }
    pro.set(i, m);
  });
  const zahl = new Map<string, number>();
  for (const m of pro.values()) for (const k of m.keys()) zahl.set(k, (zahl.get(k) ?? 0) + 1);
  const out: Wort[] = [];
  for (const [i, m] of pro) {
    const r = ohneBaza ? undefined : frage.antworten[i]?.r;
    const ausBaza = r ? new Set(r.flatMap((x) => M.normalisieren(x).split(" ").map((w) => wortKey(M, w)))) : null;
    for (const w of m.values()) out.push({ k: w.k, lat: w.lat, fremd: w.fremd, idx: i, razl: ausBaza ? ausBaza.has(w.k) : zahl.get(w.k) === 1 && w.n >= 4, geteilt: (zahl.get(w.k) ?? 0) > 1 });
  }
  return out;
}

/** 92-05: razlikovne riječi po odgovoru (indeks → riječi u zapisu naziva) – za generator liste `kurz` (92-07), isti izračun kao u igri */
export function razlikovneRijeci(frage: Frage, sprache: string | null = frage.sprache ?? null): Map<number, string[]> {
  const M = modulFuer(sprache);
  const razl = new Map<number, Set<string>>();
  for (const w of woerterBauen(frage, M, true)) if (w.razl) (razl.get(w.idx) ?? razl.set(w.idx, new Set()).get(w.idx)!).add(w.k);
  const out = new Map<number, string[]>();
  for (const [i, ks] of razl) {
    const a = frage.antworten[i]!;
    const rijeci: string[] = [], vec = new Set<string>();
    for (const roh of [a.n, ...(a.a ?? [])])
      for (const w of M.normalisieren(roh).split(" ")) {
        const k = wortKey(M, w);
        if (ks.has(k) && !vec.has(k)) { vec.add(k); rijeci.push(w); }
      }
    out.set(i, rijeci);
  }
  return out;
}

// sprache: jezik popisa (zadano Frage.sprache, inače njemački)
export function indexBauen(frage: Frage, sprache: string | null = frage.sprache ?? null): Index {
  const M = modulFuer(sprache);
  const schluessel = new Map<string, number[]>();
  const proRoh = new Map<string, Eintrag>();
  const namen = new Map<string, number>(); // 109-08 (A8): naziv → prvi odgovor s tim nazivom
  frage.antworten.forEach((a, i) => {
    // Sprint 25 (O1): prije ponoći server vraća samo vlastiti odgovor, ostala mjesta su null
    if (!a) return;
    for (const roh of [a.n, ...(a.a ?? [])]) {
      const k = M.normalisieren(roh);
      if (!k) continue;
      if (roh === a.n && !namen.has(k)) namen.set(k, i);
      const liste = schluessel.get(k) || [];
      if (!liste.includes(i)) liste.push(i);
      schluessel.set(k, liste);
      const e = proRoh.get(k);
      if (e) {
        if (!e.idxs.includes(i)) e.idxs.push(i);
      } else {
        const l = M.leicht(roh);
        proRoh.set(k, { roh, norm: k, leicht: l, stamm: M.stamm(M.skelett(roh)), phon: M.klang(roh), kurz: l.length <= 4, idxs: [i], lat: latKostur(M.normalisieren(roh)), fremd: nichtLatein(roh) });
      }
    }
  });
  // 109-08 (A8): naziv odgovora ima prednost pred istim aliasom drugog odgovora („Prokletije“ je i alias od „Bjeshkët e Nemuna“), a od dva
  // odgovora istog naziva vrijedi prvi – igrač ga ne može napisati točnije, pa pitanje „koji?“ nema smisla. Isti alias dvaju odgovora i dalje pita.
  for (const [k, i] of namen) {
    schluessel.set(k, [i]);
    proRoh.get(k)!.idxs = [i];
  }
  return { schluessel, eintraege: [...proRoh.values()], modul: M, woerter: woerterBauen(frage, M) };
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

// 92-05: svaka riječ unosa je riječ odgovora (točno ili s tipfelerom; drugo pismo preko latiničnog kostura), barem jedna je razlikovna
// → „Meinst du X?“. Samo zajedničke riječi (Lago, Museo, Karamazov) → ništa (O3). null = korak ne odlučuje.
function teilSuchen(eingabe: string, index: Index, nurExakt = false): Erkennung | null {
  const M = index.modul;
  const ein = M.normalisieren(eingabe).split(" ").filter(Boolean)
    .map((w) => ({ k: wortKey(M, w), lat: latKostur(w), fremd: nichtLatein(w), tol: nurExakt ? 0 : toleranz(M.leicht(w).length) }));
  if (!ein.length || !index.woerter.length) return null;
  const proIdx = new Map<number, Wort[]>();
  for (const w of index.woerter) (proIdx.get(w.idx) ?? proIdx.set(w.idx, []).get(w.idx)!).push(w);
  const kand: { idx: number; d: number; dMax: number }[] = [];
  let gemeinsam = false;
  for (const [idx, ws] of proIdx) {
    let d = 0, dMax = 0, razl = false, geteilt = false, alle = true;
    for (const e of ein) {
      let best = 99, bestRazl = false, bestGeteilt = false;
      for (const w of ws) {
        const x = e.fremd === w.fremd ? abstand(e.k, w.k, e.tol) : abstand(e.lat, w.lat, e.tol);
        if (x <= e.tol && (x < best || (x === best && w.razl))) { best = x; bestRazl = w.razl; bestGeteilt = w.geteilt; }
      }
      if (best > e.tol) { alle = false; break; }
      d += best; dMax = Math.max(dMax, best); razl ||= bestRazl; geteilt ||= bestGeteilt;
    }
    if (!alle) continue;
    if (razl) kand.push({ idx, d, dMax });
    else if (geteilt) gemeinsam = true; // kratka riječ samo jednog odgovora (Dom) nije zajednička – ostaje „kurz“
  }
  if (kand.length) {
    const dMin = Math.min(...kand.map((x) => x.d));
    const beste = kand.filter((x) => x.d === dMin);
    if (beste.length === 1) return { typ: "vorschlag", idx: beste[0].idx, grund: beste[0].dMax ? `teil:tippfehler:${beste[0].dMax}` : "teil" };
    return { typ: "mehrdeutig", idxs: beste.map((x) => x.idx).sort((a, b) => a - b), grund: "teil:mehrere" };
  }
  return gemeinsam && !nurExakt ? { typ: "nichts", grund: "teil:gemeinsam" } : null;
}

export function erkennen(eingabe: string, index: Index): Erkennung {
  const M = index.modul;
  const k = M.normalisieren(eingabe);
  if (!k) return { typ: "nichts", grund: "leer" };

  // 1) točan zapis
  const exakt = index.schluessel.get(k);
  if (exakt) return exakt.length === 1 ? { typ: "treffer", idx: exakt[0], korrigiert: false, grund: "exakt" } : { typ: "mehrdeutig", idxs: exakt, grund: "exakt:mehrere" };

  // 92-09 (O8): već odbijen unos – ni prijedlog ni prihvaćanje; točan naziv s popisa (gore) ipak vrijedi, da zastarjelo pravilo ne blokira odgovor
  if (index.falsch?.has((M.schluessel ?? M.normalisieren)(eingabe))) return { typ: "nichts", grund: "falsch" };

  // 2) umlaut / ß u bilo kojem zapisu, razmaci u složenicama (vrijedi i za kratke riječi)
  const l = M.leicht(eingabe);
  const r2 = eindeutig(new Set(index.eintraege.filter((e) => e.leicht === l).flatMap((e) => e.idxs)), "schreibweise");
  if (r2) return r2;

  // 2b) 92-03 (O12): drugo pismo – latinični kostur unosa = kostur naziva na drugom pismu (Moskva = Москва)
  const fremd = nichtLatein(eingabe);
  const drugo = index.eintraege.filter((e) => e.fremd !== fremd);
  const lk = drugo.length ? latKostur(M.normalisieren(eingabe)) : "";
  if (drugo.length) {
    const r2b = eindeutig(new Set(drugo.filter((e) => e.lat === lk).flatMap((e) => e.idxs)), "pismo");
    if (r2b) return r2b;
  }

  // 2c) 92-05: točna razlikovna riječ ima prednost pred kosturom i tipfelerom drugog naziva (domino → San Domino, ne Comino) – pita
  const rx = teilSuchen(eingabe, index, true);
  if (rx) return rx;

  // 2d) 92-03: drugo pismo s tipfelerom (Athena = Αθήνα) – kao razina 4, od 5 slova
  if (drugo.length && lk.length >= 5) {
    const tolP = lk.length >= 9 ? 2 : 1;
    const naj = new Map<number, number>();
    for (const e of drugo) {
      const d = abstand(lk, e.lat, tolP);
      if (d <= tolP) for (const i of e.idxs) if (d < (naj.get(i) ?? 99)) naj.set(i, d);
    }
    if (naj.size === 1) {
      const [[i, d]] = [...naj];
      return { typ: "treffer", idx: i, korrigiert: true, grund: `pismo:tippfehler:${d}` };
    }
  }

  // kratke riječi: samo točno (65-03b: modul s kurzVariante dopušta i kostur / nastavke – razina 3)
  const kurz = l.length <= 4;
  if (kurz && !M.kurzVariante) return teilSuchen(eingabe, index) ?? { typ: "nichts", grund: "kurz" };

  const lang = index.eintraege.filter((e) => !e.kurz);

  // 3) isti kostur (udvojena slova, tipične zamjene, množina/nastavci)
  const st = M.stamm(M.skelett(eingabe));
  const r3 = eindeutig(new Set((M.kurzVariante ? index.eintraege : lang).filter((e) => e.stamm === st).flatMap((e) => e.idxs)), "variante");
  if (r3) return r3;
  if (kurz) return teilSuchen(eingabe, index) ?? { typ: "nichts", grund: "kurz" };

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

  // 5) 92-05: razlikovna riječ (Garda → Lago di Garda; Lago sam → ništa) – prije „knapp“ i „klang“
  const rt = teilSuchen(eingabe, index);
  if (rt) return rt;

  // 6) „Meinst du?“: jedno slovo više od dopuštenog (od 7 slova)
  if (l.length >= 7) {
    const knapp = [...najblizi].filter(([, d]) => d === tol + 1).map(([i]) => i);
    if (knapp.length) return { typ: "vorschlag", idx: ersterIdx(knapp), grund: `knapp:${tol + 1}` };
  }

  // 7) „Meinst du?“: isti zvuk
  const ph = M.klang(eingabe);
  if (ph.length >= 3) {
    const klang = lang.filter((e) => e.phon === ph).flatMap((e) => e.idxs);
    if (klang.length) return { typ: "vorschlag", idx: ersterIdx(klang), grund: `klang:${ph}` };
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
