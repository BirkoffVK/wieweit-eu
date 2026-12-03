// Sprint 52 (razrada 1. 12. 2026): podaci za mod učenja jezika → public/daten/lernen.json (preglednik ga učita tek kad se otvori „Lernen“).
//   npm run lernen
// Ulaz (content/lernen/): begriffe.tsv (šifra, vrsta, područje, meaning, napomena „isto kao …“), wortliste_hr.tsv (vidski_par),
// wortliste_de.tsv / wortliste_hr.tsv (razina, čestoća za redoslijed), schreibweise_<jezik>.tsv (prikaz, lema, krivi zapisi),
// saetze_<jezik>.tsv (cloze). U podatke ulaze samo šifre koje imaju prikaz i krive zapise u SVA TRI jezika (de, hr, en).
// Stanica = 20 riječi jedne linije (područja), redom po razini pa čestoći.
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const WEB = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const LERNEN = path.resolve(WEB, "..", "content", "lernen");
const SPRACHEN = ["de", "hr", "en"];
const PRO_STATION = 20;

function tsv(datei) {
  const p = path.join(LERNEN, datei);
  if (!fs.existsSync(p)) return [];
  const [kopf, ...zeilen] = fs.readFileSync(p, "utf8").replace(/^﻿/, "").split(/\r?\n/).filter((z) => z.trim());
  const h = kopf.split("\t");
  return zeilen.map((z) => Object.fromEntries(z.split("\t").map((v, i) => [h[i], v.trim()])));
}

const begriffe = tsv("begriffe.tsv");
const hr = new Map(tsv("wortliste_hr.tsv").map((x) => [x.kod, x]));
const de = new Map(tsv("wortliste_de.tsv").map((x) => [x.kod, x]));
const schreib = Object.fromEntries(SPRACHEN.map((s) => [s, new Map(tsv(`schreibweise_${s}.tsv`).map((x) => [x.kod, x]))]));
const saetze = Object.fromEntries(SPRACHEN.map((s) => [s, tsv(`saetze_${s}.tsv`)]));
const fragen = new Map(tsv("fragen.tsv").map((f) => [f.kod, f])); // frage_id, kod, ablenker (njemački master)
const fragenText = Object.fromEntries(SPRACHEN.map((s) => [s, new Map(tsv(`fragen_${s}.tsv`).map((x) => [x.frage_id, x]))]));

// šifre koje se nikad ne nude zajedno: „isto kao W-…“ (begriffe.napomena) i vidski par (wortliste_hr.vidski_par)
const gleich = new Map();
const verbinden = (a, b) => {
  if (!a || !b || a === b) return;
  for (const [x, y] of [[a, b], [b, a]]) gleich.set(x, [...new Set([...(gleich.get(x) ?? []), y])]);
};
for (const b of begriffe) for (const m of (b.napomena ?? "").matchAll(/isto kao (W-\d{2}-\d{4})/g)) verbinden(b.kod, m[1]);
for (const [kod, x] of hr) verbinden(kod, x.vidski_par);

const RAZINA = { A1: 1, A2: 2, B1: 3, B2: 4 };
const rang = (kod) => {
  const r = Math.min(RAZINA[de.get(kod)?.razina] ?? 9, RAZINA[hr.get(kod)?.razina] ?? 9);
  const c = Math.min(Number(de.get(kod)?.cestoca) || 9, Number(hr.get(kod)?.cestoca) || 9);
  return r * 10 + c;
};

const out = [];
for (const b of begriffe) {
  if (!SPRACHEN.every((s) => schreib[s].get(b.kod)?.anzeige)) continue;
  const w = {};
  const s = {};
  for (const sp of SPRACHEN) {
    const x = schreib[sp].get(b.kod);
    w[sp] = { anzeige: x.anzeige, lemma: x.lemma || x.anzeige, falsch: (x.falsch ?? "").split("|").map((v) => v.trim()).filter(Boolean) };
    // rečenice (Master 0, 2. 12. 2026): satz_id, kod, satz, loesung, ablenker = „šifra:oblik|…“ (isti pojmovi u svim jezicima)
    const liste = saetze[sp]
      .filter((z) => z.kod === b.kod && /\{[^}]+\}/.test(z.satz))
      .sort((x, y) => (x.satz_id ?? "").localeCompare(y.satz_id ?? ""))
      .map((z) => ({
        id: z.satz_id,
        satz: z.satz,
        loesung: z.loesung || z.satz.match(/\{([^}]+)\}/)[1],
        ablenker: (z.ablenker ?? "").split("|").map((v) => v.trim().replace(/^W-\d{2}-\d{4}:/, "")).filter(Boolean),
      }))
      .filter((z) => z.ablenker.length >= 3);
    if (liste.length) s[sp] = liste;
  }
  // opis pojma (Sprint 55, Master 0): tekst po jeziku + 3 šifre distraktora (jezik može imati svoje kod kolizije)
  const bes = {};
  const f = fragen.get(b.kod);
  if (f)
    for (const sp of SPRACHEN) {
      const t = fragenText[sp].get(f.frage_id);
      if (t?.text) bes[sp] = { text: t.text, ablenker: (t.ablenker || f.ablenker).split("|").map((v) => v.trim()).filter(Boolean) };
    }
  out.push({ kod: b.kod, vrsta: b.vrsta, podrucje: b.podrucje, meaning: b.meaning, gleich: gleich.get(b.kod) ?? [], w, s, ...(Object.keys(bes).length ? { b: bes } : {}), rang: rang(b.kod) });
}

// 52-P2b (odluke Kresimira 1. 12. 2026): linija = tema, tarifna zona = razina; stanica = 20 riječi iste zone, redom po čestoći
const ZONEN = ["A1", "A2", "B1", "B2"];
const zoneVon = (b) => ZONEN[Math.min(Math.floor(b.rang / 10), 4) - 1] ?? "B2";
const stationen = [];
for (const linie of [...new Set(out.map((b) => b.podrucje))].sort()) {
  let nr = 0;
  for (const zone of ZONEN) {
    const kods = out
      .filter((b) => b.podrucje === linie && zoneVon(b) === zone)
      .sort((a, b) => a.rang - b.rang || a.kod.localeCompare(b.kod))
      .map((b) => b.kod);
    for (let i = 0; i < kods.length; i += PRO_STATION) {
      nr++;
      stationen.push({ id: `${linie}-${zone}-${i / PRO_STATION + 1}`, linie, zone, nr, kods: kods.slice(i, i + PRO_STATION), ort: {} });
    }
  }
}

// Gradovi ciljne zemlje (57-01, odluka Kresimira 2. 12. 2026): velike linije na glavnoj karti (81 kolodvor) kao osmišljene trase
// kroz cijelu Njemačku – točke trase u content/lernen/linien_de.json, spojene najkraćim putem bez ponavljanja kolodvora na istoj liniji;
// prekratka linija se nastavlja kroz susjedne neposjećene kolodvore (što ravnije – povratak drugim putem). Isti grad smije biti na više
// linija (presjedalište). Danas samo Njemačka (data/spiel.json, glavna igra de).
function linienOrte(netz, punkte, anzahl) {
  const st = Object.fromEntries(netz.orte.map((o) => [o.id, o]));
  const nb = {};
  for (const [a, b] of netz.kanten) (nb[a] ??= []).push(b), (nb[b] ??= []).push(a);
  const weg = (von, nach, verboten) => {
    const prev = { [von]: null };
    const q = [von];
    while (q.length) {
      const x = q.shift();
      if (x === nach) break;
      for (const y of nb[x] ?? []) if (!(y in prev) && (!verboten.has(y) || y === nach)) (prev[y] = x), q.push(y);
    }
    if (!(nach in prev)) return [];
    const p = [];
    for (let x = nach; x !== von; x = prev[x]) p.unshift(x);
    return p;
  };
  const linie = [punkte.find((x) => st[x])];
  const besucht = new Set(linie);
  for (const z of punkte.slice(1)) {
    if (!st[z] || besucht.has(z)) continue;
    for (const x of weg(linie[linie.length - 1], z, besucht)) if (!besucht.has(x)) linie.push(x), besucht.add(x);
  }
  // nastavak: neposjećeni susjed u smjeru vožnje; kad ga nema, najkraćim putem do najbližeg neposjećenog
  while (linie.length < anzahl) {
    const akt = linie[linie.length - 1];
    const vor = linie[linie.length - 2] ?? akt;
    const rx = st[akt].x - st[vor].x, ry = st[akt].y - st[vor].y;
    const frei = (nb[akt] ?? []).filter((x) => !besucht.has(x));
    if (frei.length) {
      const wert = (x) => ((st[x].x - st[akt].x) * rx + (st[x].y - st[akt].y) * ry) / (Math.hypot(st[x].x - st[akt].x, st[x].y - st[akt].y) || 1);
      const x = frei.sort((a, b) => wert(b) - wert(a))[0];
      linie.push(x), besucht.add(x);
      continue;
    }
    const ziel = netz.orte.map((o) => o.id).filter((x) => !besucht.has(x)).sort((a, b) => Math.hypot(st[a].x - st[akt].x, st[a].y - st[akt].y) - Math.hypot(st[b].x - st[akt].x, st[b].y - st[akt].y))[0];
    if (!ziel) break; // svi kolodvori već na liniji
    for (const x of weg(akt, ziel, new Set())) if (linie.length < anzahl) linie.push(x), besucht.add(x);
  }
  return linie.slice(0, anzahl);
}
const spielDatei = path.join(WEB, "data", "spiel.json");
const linienDatei = path.join(LERNEN, "linien_de.json");
if (fs.existsSync(spielDatei) && fs.existsSync(linienDatei)) {
  const netz = JSON.parse(fs.readFileSync(spielDatei, "utf8")).netz;
  const punkte = JSON.parse(fs.readFileSync(linienDatei, "utf8"));
  for (const linie of [...new Set(stationen.map((s) => s.linie))]) {
    const sl = stationen.filter((s) => s.linie === linie);
    if (!punkte[linie]) continue;
    linienOrte(netz, punkte[linie], sl.length).forEach((ort, k) => (sl[k].ort.de = ort));
  }
}

const daten = {
  linien: [...new Set(stationen.map((s) => s.linie))].map((id) => ({ id })),
  stationen,
  begriffe: out.map(({ rang, podrucje, ...b }) => b),
};
fs.mkdirSync(path.join(WEB, "public", "daten"), { recursive: true });
fs.writeFileSync(path.join(WEB, "public", "daten", "lernen.json"), JSON.stringify(daten));
const mitSatz = Object.fromEntries(SPRACHEN.map((sp) => [sp, out.filter((b) => b.s[sp]).length]));
const mitOpis = Object.fromEntries(SPRACHEN.map((sp) => [sp, out.filter((b) => b.b?.[sp]).length]));
console.log(`lernen: ${out.length} riječi, ${stationen.length} stanica, s rečenicama ${JSON.stringify(mitSatz)}, s opisom ${JSON.stringify(mitOpis)} → public/daten/lernen.json`);
