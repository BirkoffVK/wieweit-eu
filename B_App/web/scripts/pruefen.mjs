// Provjera sadržaja (kategorije i pitanja s rute) istim prepoznavanjem kao u igri (lib/erkennen.ts).
// Pokretanje: npm run pruefen            (sažetak)
//             npm run pruefen -- --alle  (i bliski parovi odgovora)
// Treba Node ≥ 22.18 (izravno učitava .ts).
//
// FEHLER   (mora se popraviti)
//   doppelt      isti zapis (ime/alias) kod dva odgovora
//   kollision    zapis odgovora A igra prepoznaje kao odgovor B ili kao „passt zu mehreren“
//   id           ponovljen id ili prazno ime
//   medien       content/routen/bahnhof_medien.yaml (Sprint 16): odobrena slika bez autora, licence ili datoteke
//                web/public/bahnhof/<id>.jpg; činjenica bez izvora ili datuma
// WARNUNG
//   duplikat?    dva odgovora s istim „kosturom“ (vjerojatno isti odgovor, npr. jednina/množina)
//   zu kurz      otvorena kategorija < 100 odgovora, zatvorena < 30, pitanje s rute < 20 (ne vrijedi za kurzliste / komplett: true)
//   jackpot      broj jackpotova ≠ 2 (kurzliste: 1–2)
//   reihenfolge  procjena rijetkosti nije rastuća po redoslijedu
// INFO (--alle)
//   nah          dva odgovora unutar tolerancije tipfelera: tipfeler između njih → igra pita („Meinst du?“)
import fs from "node:fs";
import path from "node:path";
import * as yaml from "js-yaml";
import { fileURLToPath } from "node:url";
import { abstand, erkennen, indexBauen, leicht, normalisieren, skelett, stamm } from "../lib/erkennen.ts";
import { katalogLaden } from "./katalog.mjs";
import { hauptSpiele } from "./spiele.mjs";

const HIER = path.dirname(fileURLToPath(import.meta.url));
const CONTENT = path.resolve(HIER, "../../content");
const ALLE = process.argv.includes("--alle");
const AUCH_PRUEFEN = process.argv.includes("--auch-pruefen");

function yamlDateien(dir) {
  const out = [];
  for (const e of fs.readdirSync(dir, { withFileTypes: true })) {
    const p = path.join(dir, e.name);
    if (e.isDirectory()) out.push(...yamlDateien(p));
    else if (e.name.endsWith(".yaml") && e.name !== "codes.yaml") out.push(p);
  }
  return out;
}

const fehler = [], warnungen = [], infos = [];
let anzahl = 0;

function pruefen(datei, k, art) {
  const name = `${art === "route" ? k.code : k.id} (${path.relative(CONTENT, datei)})`;
  const ant = k.antworten || [];
  const frage = { antworten: ant.map((a) => ({ n: String(a.name ?? ""), a: (a.aliase || []).map(String), s: a.seltenheit_start ?? 0.92 })) };
  const index = indexBauen(frage);
  anzahl++;

  // id / ime
  const ids = new Set();
  ant.forEach((a) => {
    if (!a.name) fehler.push(`${name}: odgovor bez imena (id ${a.id})`);
    if (ids.has(a.id)) fehler.push(`${name}: id „${a.id}“ dvaput`);
    ids.add(a.id);
  });
  // isti zapis kod više odgovora
  for (const [schl, idxs] of index.schluessel)
    if (idxs.length > 1) fehler.push(`${name}: doppelt „${schl}“ → ${idxs.map((i) => frage.antworten[i].n).join(" / ")}`);
  // svaki zapis mora voditi na svoj odgovor
  frage.antworten.forEach((a, i) => {
    for (const roh of [a.n, ...a.a]) {
      const r = erkennen(roh, index);
      if (r.typ === "treffer" && r.idx !== i) fehler.push(`${name}: kollision „${roh}“ (${a.n}) → ${frage.antworten[r.idx].n} [${r.grund}]`);
      else if (r.typ === "mehrdeutig" && !index.schluessel.get(normalisieren(roh))?.includes(i))
        fehler.push(`${name}: kollision „${roh}“ (${a.n}) → mehrere: ${r.idxs.map((j) => frage.antworten[j].n).join(" / ")}`);
    }
  });
  // isti kostur / blizu (samo imena, bez aliasa, riječi dulje od 4 slova)
  const st = frage.antworten.map((a) => (leicht(a.n).length > 4 ? stamm(skelett(a.n)) : null));
  for (let i = 0; i < st.length; i++)
    for (let j = i + 1; j < st.length; j++) {
      if (!st[i] || !st[j]) continue;
      // imena koja se razlikuju samo brojem / rimskim brojem (Otto II. / Otto III.) nisu duplikati
      const broj = (x) => /\d|\b[ivxlc]+\b/.test(normalisieren(x));
      if (st[i] === st[j] && !(broj(frage.antworten[i].n) && broj(frage.antworten[j].n))) {
        warnungen.push(`${name}: duplikat? „${frage.antworten[i].n}“ / „${frage.antworten[j].n}“`);
        continue;
      }
      if (st[i] === st[j]) continue;
      const tol = Math.min(leicht(frage.antworten[i].n).length, leicht(frage.antworten[j].n).length) >= 9 ? 2 : 1;
      if (ALLE && abstand(st[i], st[j], tol) <= tol) infos.push(`${name}: nah „${frage.antworten[i].n}“ / „${frage.antworten[j].n}“`);
    }
  // duljina popisa
  const min = k.komplett || k.kurzliste ? 0 : art === "route" ? 20 : k.typ === "offen" ? 100 : 30;
  if (ant.length < min) warnungen.push(`${name}: zu kurz – ${ant.length} odgovora (cilj ${min}+)`);
  // jackpot
  if (art === "kategorie" || art === "katalog") {
    const j = ant.filter((a) => a.jackpot).length;
    const ok = k.kurzliste ? j >= 1 && j <= 2 : j === 2;
    if (!ok) warnungen.push(`${name}: jackpot ${j} (treba ${k.kurzliste ? "1–2" : "2"})`);
  }
  // redoslijed procjene
  for (let i = 1; i < ant.length; i++)
    if ((ant[i].seltenheit_start ?? 0) < (ant[i - 1].seltenheit_start ?? 0) - 1e-9) {
      warnungen.push(`${name}: reihenfolge – „${ant[i].name}“ (${ant[i].seltenheit_start}) iza „${ant[i - 1].name}“ (${ant[i - 1].seltenheit_start})`);
      break;
    }
}

for (const f of yamlDateien(path.join(CONTENT, "kategorien"))) {
  const k = yaml.load(fs.readFileSync(f, "utf8"));
  if (!k || !(k.routen || []).length) continue; // isključene kategorije (routen: [])
  pruefen(f, k, "kategorie");
}
// Katalog (Sprint 09e): provjeravaju se pitanja sa status: bereit (ostala se dovršavaju u editoru)
// 44-07: Katalog svake glavne igre (de: content/katalog, druga: content/katalog-<igra>)
const KATALOG = { bereit: [], alle: [] }; // zbroj svih glavnih igara za završni ispis
for (const h of hauptSpiele(CONTENT)) {
  const kat = katalogLaden(CONTENT, null, h.id);
  KATALOG.bereit.push(...kat.bereit);
  KATALOG.alle.push(...kat.alle);
  // 59-02: --auch-pruefen provjerava i pitanja u radu (status pruefen, npr. novo izdanje prije objave)
  for (const { datei, k } of AUCH_PRUEFEN ? kat.alle.filter((x) => ["bereit", "pruefen"].includes(x.k.status)) : kat.bereit) pruefen(datei, k, "katalog");
  for (const id of kat.ohneBereich) warnungen.push(`${id}: nema područja (gruppen.yaml ili bereich) – ne ulazi u plan`);
}
for (const f of yamlDateien(path.join(CONTENT, "routenfragen"))) {
  if (f.endsWith(".neu.yaml")) continue;
  const k = yaml.load(fs.readFileSync(f, "utf8"));
  if (k && k.code) pruefen(f, k, "route");
}

// Sprint 16 (O3/O4): slike i činjenice stranica kolodvora – objavljuje se samo freigabe: true
const MEDIEN = path.join(CONTENT, "routen", "bahnhof_medien.yaml");
if (fs.existsSync(MEDIEN)) {
  const m = yaml.load(fs.readFileSync(MEDIEN, "utf8")) ?? {};
  const BILDER = path.resolve(HIER, "../public/bahnhof");
  let offen = 0;
  for (const [id, e] of Object.entries(m.orte ?? {})) {
    if (!e || e.freigabe !== true) {
      offen++;
      continue;
    }
    if (e.bild) {
      if (!e.bild.autor || !e.bild.lizenz) fehler.push(`medien ${id}: odobrena slika bez autora ili licence`);
      if (!fs.existsSync(path.join(BILDER, `${id}.jpg`))) fehler.push(`medien ${id}: nema datoteke web/public/bahnhof/${id}.jpg`);
    }
    for (const f of e.fakten ?? []) if (!f?.text || !f.quelle || !f.stand) fehler.push(`medien ${id}: činjenica bez teksta, izvora ili datuma`);
  }
  if (offen) infos.push(`medien: ${offen} mjesta čeka pregled (freigabe: false)`);
}

const block = (titel, liste) => liste.length && console.log(`\n${titel} (${liste.length})\n` + liste.map((x) => "  " + x).join("\n"));
block("FEHLER", fehler);
block("WARNUNG", warnungen);
if (ALLE) block("INFO", infos);
console.log(`\npruefen: Katalog ${KATALOG.bereit.length} spremnih od ${KATALOG.alle.length}`);
console.log(`pruefen: ${anzahl} pitanja · ${fehler.length} grešaka · ${warnungen.length} upozorenja${ALLE ? ` · ${infos.length} bliskih parova` : ""}`);
process.exit(fehler.length ? 1 : 0);
