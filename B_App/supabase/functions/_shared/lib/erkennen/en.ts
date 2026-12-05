// AUTOMATSKI KOPIRANO iz web/lib/ (npm run supabase:sync) – ne uređivati ovdje.
// 65-03c: engleski modul prepoznavanja (odluke Kresimira 6. 12. 2026).
//   članovi: the, a, an; & = and; apostrof se briše (Women's = Womens); naglasci bez dijakritike (café = cafe)
//   kostur: britanski = američki zapis (colour = color, centre = center, -ise = -ize, -yse = -yze, catalogue = catalog,
//           ae/oe = e – paediatric, foetus), ph = f, ck = k, udvojena slova (travelling = traveling)
//   nastavci: množina (-ies = -y, -es iza s/x/z/ch/sh/o, -s) i posvojni 's
//   zvuk: Soundex u punoj duljini (Smith = Smyth) – samo za „Meinst du?“
import type { SprachModul } from "./modul.ts";

const ARTIKEL = /^(the|a|an) /;

function normalisieren(s: string): string {
  let t = s.toLowerCase().trim();
  t = t.normalize("NFD").replace(/[̀-ͯ]/g, "");
  t = t.replace(/['’‘`]/g, ""); // posvojni 's: Women's = Womens
  t = t.replace(/&/g, " and ");
  t = t.replace(/[-–—_/.,;:!?"„“”‚()[\]{}*]/g, " "); // + i # ostaju (C, C++, C#)
  t = t.replace(/\s+/g, " ").trim();
  t = t.replace(ARTIKEL, "");
  return t;
}

const leicht = (s: string) => normalisieren(s).replace(/ /g, "");

function skelett(s: string): string {
  // britanski / američki zapis po riječi (kraj riječi), zatim bez razmaka
  let t = normalisieren(s)
    .split(" ")
    .map((w) => w.replace(/our$/, "or").replace(/ours$/, "ors").replace(/tre$/, "ter").replace(/tres$/, "ters").replace(/ogue$/, "og").replace(/ogues$/, "ogs"))
    .join("");
  t = t.replace(/is(e|es|ed|ing|ation|ations)$/, "iz$1").replace(/ys(e|es|ed|ing)$/, "yz$1");
  t = t.replace(/ae/g, "e").replace(/oe(?!s?$)/g, "e") /* tomatoes, shoe ostaju */.replace(/ph/g, "f").replace(/ck/g, "k");
  t = t.replace(/(.)\1+/g, "$1"); // udvojena slova
  return t;
}

// množina: -ies = -y, zatim najviše dvaput bez -es / -s / -e (ostaje barem 3 slova) – jednina i množina dobiju isti oblik
// (shoe / shoes → sho, glass / glasses → gla, tomato / tomatoes → tomato)
function stamm(sk: string): string {
  let t = sk.length >= 5 && sk.endsWith("ies") ? sk.slice(0, -3) + "y" : sk;
  for (let i = 0; i < 2; i++) {
    const m = t.match(/^(.{3,}?)(es|s|e)$/);
    if (!m) break;
    t = m[1];
  }
  return t;
}

// Soundex bez skraćivanja na 4 znaka
function klang(s: string): string {
  const w = normalisieren(s).replace(/[^a-z]/g, "");
  if (!w) return "";
  const kod = (c: string) =>
    "bfpv".includes(c) ? "1" : "cgjkqsxz".includes(c) ? "2" : "dt".includes(c) ? "3" : c === "l" ? "4" : "mn".includes(c) ? "5" : c === "r" ? "6" : "hw".includes(c) ? "" : "0";
  let out = w[0];
  let prev = kod(w[0]);
  for (const c of w.slice(1)) {
    const k = kod(c);
    if (k === "") continue; // h, w ne prekidaju isti zvuk
    if (k !== prev && k !== "0") out += k;
    prev = k;
  }
  return out;
}

// ključ moderacije: kostur bez množine – colour / colours / color su jedan prijedlog
const schluessel = (s: string) => stamm(skelett(s));

export const EN: SprachModul = { id: "en", normalisieren, leicht, skelett, stamm, klang, kurzVariante: true, schluessel };
