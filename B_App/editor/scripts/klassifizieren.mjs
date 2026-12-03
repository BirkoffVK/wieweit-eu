// Sprint 54 – prostorna pripadnost pitanja u Katalogu.
//   node scripts/klassifizieren.mjs --datei <mapa>/15.tsv [--trocken]
// Redak: KL <TAB> šifra <TAB> geltung <TAB> universal|lokal [<TAB> vorlage]
//   geltung: welt | kontinent:EU|NA|SA|OZ | region:<ime>[,region:<ime>…] | land:<ISO> | laender:DE,AT
// Upisuje u YAML pitanja: geltung (popis oznaka), antworten_art, vorlage (samo ako nije prazno). Ostali retci (NEU/SIRE) se preskaču –
// njih upisuje ergaenzen.mjs pruefung.
import fs from "node:fs";
import { argWert, FRAGE_KOPF, fragePfad, lesenYaml, schreibenYaml } from "../lib/katalog.mjs";

export const KONTINENTE = ["EU", "NA", "SA", "OZ"];
export const REGIONEN = {
  DACH: ["DE", "AT", "CH"],
  BENELUX: ["NL", "BE", "LU"],
  NORDEN: ["DK", "NO", "SE", "FI", "IS"],
  BRIT: ["GB", "IE"],
  IBERIA: ["ES", "PT"],
  BALTIKUM: ["EE", "LV", "LT"],
  BALKAN: ["HR", "BA", "RS", "ME", "SI", "MK", "AL", "XK"],
  NORDAMERIKA: ["US", "CA"],
  LATAM: ["MX", "AR", "CL", "CO", "PE", "VE", "BR"],
};

// vraća popis oznaka ili null ako nešto ne valja
function geltungLesen(text) {
  const t = text.trim();
  if (t === "welt") return ["welt"];
  if (t.startsWith("laender:")) {
    const l = t.slice(8).split(",").map((s) => s.trim().toUpperCase()).filter(Boolean);
    return l.length && l.every((x) => /^[A-Z]{2}$/.test(x)) ? [`laender:${l.join(",")}`] : null;
  }
  const teile = t.split(",").map((s) => s.trim()).filter(Boolean);
  for (const x of teile) {
    const [art, wert] = x.split(":");
    if (art === "kontinent" && KONTINENTE.includes(wert)) continue;
    if (art === "region" && wert in REGIONEN) continue;
    if (art === "land" && /^[A-Z]{2}$/.test(wert ?? "")) continue;
    return null;
  }
  return teile.length ? teile : null;
}

const datei = argWert("--datei");
const TROCKEN = process.argv.includes("--trocken");
if (!datei) throw new Error("treba --datei <tsv>");
let n = 0, fehler = 0;
const zaehler = {};
for (const roh of fs.readFileSync(datei, "utf8").split(/\r?\n/)) {
  const [art, code, geltung, aa, vorlage] = roh.split("\t").map((s) => s?.trim());
  if (art !== "KL") continue;
  const g = geltungLesen(geltung ?? "");
  const p = /^\d{2}\.\d{2}\.\d{2}$/.test(code ?? "") ? fragePfad(code) : null;
  if (!g || !["universal", "lokal"].includes(aa) || !p || !fs.existsSync(p)) {
    console.log(`  ✗ ${roh}`);
    fehler++;
    continue;
  }
  const d = lesenYaml(p);
  d.geltung = g;
  d.antworten_art = aa;
  if (vorlage) d.vorlage = vorlage;
  else delete d.vorlage;
  schreibenYaml(p, FRAGE_KOPF, d, { trocken: TROCKEN });
  const k = g.map((x) => x.split(":")[0]).join("+") + " / " + aa;
  zaehler[k] = (zaehler[k] ?? 0) + 1;
  n++;
}
console.log(`${TROCKEN ? "[trocken] " : ""}${datei}: ${n} pitanja klasificirano, ${fehler} grešaka`);
for (const [k, v] of Object.entries(zaehler).sort((a, b) => b[1] - a[1])) console.log(`  ${v}\t${k}`);
