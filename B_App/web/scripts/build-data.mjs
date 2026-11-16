// Pretvara YAML iz ../content u data/spiel.json za igru (Koncept 2: Bahn-Netz). Pokreće se automatski prije dev/build.
// Izvor istine ostaje YAML; data/spiel.json se ne uređuje ručno.
import fs from "node:fs";
import path from "node:path";
import * as yaml from "js-yaml";
import { fileURLToPath } from "node:url";

const HIER = path.dirname(fileURLToPath(import.meta.url));
const WEB = path.resolve(HIER, "..");
const CONTENT = path.resolve(WEB, "../content");
const lies = (p) => yaml.load(fs.readFileSync(path.join(CONTENT, p), "utf8"));

function yamlDateien(dir) {
  const out = [];
  for (const e of fs.readdirSync(dir, { withFileTypes: true })) {
    const p = path.join(dir, e.name);
    if (e.isDirectory()) out.push(...yamlDateien(p));
    else if (e.name.endsWith(".yaml") && !e.name.endsWith(".neu.yaml")) out.push(p);
  }
  return out;
}

const regeln = lies("regeln.yaml");
const karte = JSON.parse(fs.readFileSync(path.join(WEB, "data", "karte_de.json"), "utf8"));
const { lon0, lat0, top, k } = karte.proj;
const C = Math.cos((lat0 * Math.PI) / 180);
const projiziere = (lon, lat) => [+((lon - lon0) * C * k).toFixed(1), +((top - lat) * k).toFixed(1)];

// Točke
const orte = Object.fromEntries(
  ["orte.yaml", "orte_at.yaml", "orte_ch.yaml"].flatMap((f) => lies(`routen/${f}`).orte).map((o) => [o.id, o])
);
// Kategorije i pitanja s rute
const frageAus = (k, extra = {}) => ({
  id: k.id,
  frage: k.frage,
  grenzen: k.grenzen || "",
  typ: k.typ,
  bereich: k.bereich,
  ...extra,
  antworten: (k.antworten || [])
    .map((a) => ({ n: a.name, a: a.aliase || [], s: a.seltenheit_start ?? 0.92, ...(a.jackpot ? { j: 1 } : {}) }))
    .sort((x, y) => x.s - y.s),
});
const kategorien = {};
for (const f of yamlDateien(path.join(CONTENT, "kategorien"))) {
  const kat = yaml.load(fs.readFileSync(f, "utf8"));
  kategorien[kat.id] = kat;
}
const routenfragen = {};
for (const f of yamlDateien(path.join(CONTENT, "routenfragen"))) {
  if (path.basename(f) === "codes.yaml") continue;
  const rf = yaml.load(fs.readFileSync(f, "utf8"));
  if (rf && rf.code) routenfragen[rf.code] = rf;
}

// Plan dana (Koncept 2): 3 von, 3 nach, Hinfahrt i Rückfahrt
const planDir = path.join(CONTENT, "plan", "de");
const planDateien = fs.existsSync(planDir) ? fs.readdirSync(planDir).filter((f) => /^tag-\d+\.yaml$/.test(f)).sort() : [];
if (!planDateien.length) throw new Error("nema plana: pokreni 'npm run plan'");
const kat = (f, id) => {
  if (!kategorien[id]) throw new Error(`${f}: nepoznata kategorija ${id}`);
  return frageAus(kategorien[id]);
};
const tage = planDateien.map((f) => {
  const plan = yaml.load(fs.readFileSync(path.join(planDir, f), "utf8"));
  const je_von = {};
  for (const [von, code] of Object.entries(plan.routenfrage?.je_von || {})) {
    const rf = routenfragen[code];
    if (!rf) throw new Error(`${f}: nepoznato pitanje s rute ${code}`);
    je_von[von] = frageAus(rf, { bereich: "route", code: rf.code, ort: orte[rf.ort]?.name || rf.ort });
  }
  return {
    tag: plan.tag,
    von: plan.von,
    nach: plan.nach,
    hin: plan.hinfahrt.map((id) => kat(f, id)),
    rueck: plan.rueckfahrt.map((id) => kat(f, id)),
    routenfrage: { platz: plan.routenfrage?.ersetzt_platz ?? 1, je_von },
  };
});

// Mreža (Netzplan)
const netzOrte = lies("routen/orte.yaml").orte.map((o) => {
  const [x, y] = projiziere(o.lon, o.lat);
  return { id: o.id, name: o.name, x, y, typ: o.typ };
});
const kanten = lies("routen/netz_de.yaml").kanten;
const netzIds = new Set(netzOrte.map((o) => o.id));
const kleinDE = JSON.parse(fs.readFileSync(path.join(WEB, "data", "orte_klein.json"), "utf8"))
  .orte.filter((o) => o.c === "DE" && o.p >= 15000 && !/Bauerschaft|Siedlung/.test(o.n))
  .map((o) => {
    const [x, y] = projiziere(o.lon, o.lat);
    return { n: o.n, x, y };
  });

const alleTexte = lies("routen/texte_de.yaml");
const texte = Object.fromEntries(Object.entries(alleTexte).filter(([id]) => netzIds.has(id)));

const spiel = {
  generiert: new Date().toISOString(),
  regeln: {
    zeit_pro_frage_s: regeln.zeit_pro_frage_s,
    lesezeit_s: regeln.lesezeit_s,
    fehlversuch_km: regeln.fehlversuch_km,
    ziel_km: regeln.ziel_km,
    fahrzeuge: regeln.fahrzeuge,
    jackpot: regeln.jackpot,
    radar_ab_km: regeln.radar_ab_km,
    radar_km: regeln.radar_km,
  },
  netz: { orte: netzOrte, kanten },
  klein: kleinDE,
  texte,
  tage,
};
fs.writeFileSync(path.join(WEB, "data", "spiel.json"), JSON.stringify(spiel));
const n = tage.reduce((s, t) => s + t.hin.length + t.rueck.length, 0);
console.log(`data: ${tage.length} dana, ${n} pitanja (+ ${tage.reduce((s, t) => s + Object.keys(t.routenfrage.je_von).length, 0)} s rute), mreža ${netzOrte.length} stanica / ${kanten.length} veza, ${kleinDE.length} manjih mjesta, ${Object.keys(texte).length} tekstova`);
