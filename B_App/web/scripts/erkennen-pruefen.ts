// 92-05: primjeri prepoznavanja iz Sprinta 92 (A_Doku/AC_Sprint/Done/Sprint-92/92_Sprint_Razlikovna_rijec.md, „Primjeri za provjeru“).
//   node scripts/erkennen-pruefen.ts   (iz web/) – ispiše odstupanja, izlaz 1 ako ih ima
import { erkennen, indexBauen } from "../lib/erkennen.ts";
import type { Frage } from "../lib/typen.ts";

type Fall = [sprache: string, popis: string[], unos: string, typ: string, odgovor?: string, grund?: string];

const SEEN = ["Lago di Garda", "Lago di Como", "Lago Maggiore", "Lago di Iseo"];
const KARAMAZOV = ["Ivan Karamazov", "Aleksej Karamazov", "Dmitrij Karamazov"];
const NOVGOROD = ["Нижний Новгород", "Великий Новгород", "Москва"];

const FAELLE: Fall[] = [
  ["it", SEEN, "Garda", "vorschlag", "Lago di Garda", "teil"],
  ["it", SEEN, "Gardda", "vorschlag", "Lago di Garda", "teil"], // udvojena slova = isti kostur
  ["it", SEEN, "Gadra", "vorschlag", "Lago di Garda", "teil:tippfehler:1"],
  ["it", SEEN, "Maggiore", "vorschlag", "Lago Maggiore", "teil"],
  ["it", SEEN, "Magiore lago", "vorschlag", "Lago Maggiore", "teil"],
  ["it", SEEN, "Lago", "nichts", undefined, "teil:gemeinsam"],
  ["it", SEEN, "Como", "vorschlag", "Lago di Como", "teil"],
  ["it", SEEN, "Lago Garda", "treffer", "Lago di Garda"],
  ["it", SEEN, "Garda lago", "vorschlag", "Lago di Garda", "teil"],
  ["it", SEEN, "lago di garda", "treffer", "Lago di Garda", "exakt"],
  ["it", ["Garda", "Lago di Garda"], "Garda", "treffer", "Garda", "exakt"],
  ["it", ["il Cid", "la Traviata"], "Cid", "treffer", "il Cid", "exakt"],
  ["it", SEEN, "Isso", "nichts"],
  ["fi", ["Helsinki", "Tampere"], "Helsingissä", "treffer", "Helsinki"],
  ["ro", ["București", "Cluj"], "Bucureștiul", "treffer", "București"],
  ["ru", ["Москва", "Казань"], "Moskva", "treffer", "Москва", "pismo"],
  ["ru", ["Москва", "Казань"], "Moskwa", "treffer", "Москва", "pismo"],
  ["el", ["Αθήνα", "Πάτρα"], "Athina", "treffer", "Αθήνα", "pismo"],
  ["el", ["Αθήνα", "Πάτρα"], "Athena", "treffer", "Αθήνα"],
  ["ka", ["თბილისი", "ბათუმი"], "Tbilisi", "treffer", "თბილისი", "pismo"],
  ["ru", NOVGOROD, "Nizhny", "vorschlag", "Нижний Новгород", "teil"],
  ["ru", NOVGOROD, "Novgorod", "nichts", undefined, "teil:gemeinsam"],
  ["hr", KARAMAZOV, "Karamazov", "nichts", undefined, "teil:gemeinsam"],
  ["hr", KARAMAZOV, "Aleksej", "vorschlag", "Aleksej Karamazov", "teil"],
  ["de", ["Brandenburger Tor", "Kölner Dom"], "Dom", "nichts", undefined, "kurz"], // 3 slova: nije razlikovna (O7)
  ["de", ["Brandenburger Tor", "Kölner Dom"], "Kölner", "vorschlag", "Kölner Dom", "teil"],
  ["de", ["Brandenburger Tor", "Kölner Dom"], "Brandenburger", "vorschlag", "Brandenburger Tor", "teil"],
];

let fehler = 0;
for (const [sprache, popis, unos, typ, odgovor, grund] of FAELLE) {
  const frage = { id: "t", frage: "", grenzen: "", typ: "offen", bereich: "", sprache, antworten: popis.map((n) => ({ n, a: [], s: 0.5 })) } as Frage;
  const r = erkennen(unos, indexBauen(frage));
  const idx = "idx" in r ? r.idx : undefined;
  const ok = r.typ === typ && (odgovor === undefined || (idx !== undefined && popis[idx] === odgovor)) && (grund === undefined || r.grund === grund);
  if (!ok) fehler++;
  console.log(`${ok ? "✓" : "✗"} ${sprache} ${unos.padEnd(14)} → ${r.typ}${idx !== undefined ? " " + popis[idx] : ""} (${r.grund})${ok ? "" : `   očekivano: ${typ} ${odgovor ?? ""} ${grund ?? ""}`}`);
}
// 92-09: odbijeni unos (falsch) – ni prijedlog; točan naziv s popisa ipak vrijedi
{
  const frage = { id: "t", frage: "", grenzen: "", typ: "offen", bereich: "", sprache: "it", antworten: SEEN.map((n) => ({ n, a: [], s: 0.5 })) } as Frage;
  const ix = { ...indexBauen(frage), falsch: new Set(["garda", "lago di como"]) };
  for (const [unos, typ, grund] of [["Garda", "nichts", "falsch"], ["Lago di Como", "treffer", "exakt"]] as const) {
    const r = erkennen(unos, ix);
    const ok = r.typ === typ && r.grund === grund;
    if (!ok) fehler++;
    console.log(`${ok ? "✓" : "✗"} it ${unos.padEnd(14)} → ${r.typ} (${r.grund}) [falsch]${ok ? "" : `   očekivano: ${typ} ${grund}`}`);
  }
}
console.log(fehler ? `${fehler} odstupanja` : "sve u redu");
if (fehler) process.exit(1);
