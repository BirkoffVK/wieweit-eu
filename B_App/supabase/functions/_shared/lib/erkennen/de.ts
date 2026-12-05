// AUTOMATSKI KOPIRANO iz web/lib/ (npm run supabase:sync) – ne uređivati ovdje.
// 65-03a: njemački modul prepoznavanja – doslovno pravila iz erkennen.ts (17. 11. 2026); rezultat mora ostati isti
// (ključ `normalized` postojećih prijedloga i pravila u bazi). Pravila: B_App/CLAUDE.md („Prepoznavanje pogrešaka“).
//   umlaut i ß u svakom zapisu: ä = ae = a, ö = oe = o, ü = ue = u, ß = ss = s
//   kostur: udvojena slova, ck/k, tz/z, dt/t, th/t, ph/f, ie/i, y/i, c/k, v/f, rastezni h
//   nastavci: jednina/množina i padeži (-e, -en, -n, -er, -s, -es)
//   zvuk: Kölner Phonetik
import type { SprachModul } from "./modul.ts";

const ARTIKEL = /^(der|die|das|den|dem|des|ein|eine|einen|einem|einer) /;

function normalisieren(s: string): string {
  let t = s.toLowerCase().trim();
  t = t.replace(/ä/g, "ae").replace(/ö/g, "oe").replace(/ü/g, "ue").replace(/ß/g, "ss");
  t = t.normalize("NFD").replace(/[̀-ͯ]/g, "");
  t = t.replace(/[-–—_/.,;:!?'"„“”‚‘’()[\]{}&*]/g, " "); // + i # ostaju (C, C++, C#)
  t = t.replace(/\s+/g, " ").trim();
  t = t.replace(ARTIKEL, "");
  return t;
}

// umlaut i ß u svim zapisima, bez razmaka
function leicht(s: string): string {
  return normalisieren(s).replace(/ae/g, "a").replace(/oe/g, "o").replace(/ue/g, "u").replace(/ss/g, "s").replace(/ /g, "");
}

// „kostur“ riječi: tipične njemačke zamjene i udvojena slova
function skelett(s: string): string {
  let t = leicht(s);
  t = t.replace(/sch/g, "§").replace(/ch/g, "χ"); // zaštita prije c → k
  t = t.replace(/ck/g, "k").replace(/tz/g, "z").replace(/dt/g, "t").replace(/th/g, "t").replace(/ph/g, "f").replace(/qu/g, "kw");
  t = t.replace(/ie/g, "i").replace(/y/g, "i").replace(/c/g, "k").replace(/v/g, "f");
  t = t.replace(/([aeiou])h(?![aeiou])/g, "$1"); // rastezni h: Kohl = Kol
  t = t.replace(/(.)\1+/g, "$1"); // udvojena slova
  return t;
}

// bez nastavka množine / padeža (ostaje barem 4 slova)
function stamm(sk: string): string {
  const m = sk.match(/^(.{4,}?)(en|er|es|n|e|s)$/);
  return m ? m[1] : sk;
}

// Kölner Phonetik (zvuk riječi), za „Meinst du?“ kod jače pogrešnog zapisa
function koelnerPhonetik(s: string): string {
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

export const DE: SprachModul = { id: "de", normalisieren, leicht, skelett, stamm, klang: koelnerPhonetik };
