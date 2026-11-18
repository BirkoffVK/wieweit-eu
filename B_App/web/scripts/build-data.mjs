// Pretvara YAML iz ../content u data/spiel.json za igru (Koncept 2: Bahn-Netz). Pokreće se automatski prije dev/build.
// Izvor istine ostaje YAML; data/spiel.json se ne uređuje ručno.
import fs from "node:fs";
import path from "node:path";
import * as yaml from "js-yaml";
import { fileURLToPath } from "node:url";
import { dreieckPruefen } from "./dreieck.mjs";
import { felderBerechnen } from "./felder.mjs";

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
  ...(k.schwierigkeit ? { schwierigkeit: k.schwierigkeit } : {}),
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

// Plan dana (Tagesdreieck, format 2): 3 stanice, 6 smjerova, Hinfahrt i Rückfahrt
const planDir = path.join(CONTENT, "plan", "de");
const planDateien = fs.existsSync(planDir) ? fs.readdirSync(planDir).filter((f) => /^tag-\d+\.yaml$/.test(f)).sort() : [];
if (!planDateien.length) throw new Error("nema plana: pokreni 'npm run plan'");
const kat = (f, id) => {
  if (!kategorien[id]) throw new Error(`${f}: nepoznata kategorija ${id}`);
  return frageAus(kategorien[id]);
};
// Lokalna pitanja (najviše 2 po igri: 1 Hin + 1 Rück; odluka 17. 11.): bilo koje mjesto na trasi.
// Svako mjesto s pitanjima dobiva dnevno dva različita pitanja [za Hin, rezerva za Rück];
// igra uzima prvo mjesto na trasi (Hin od Von, Rück od Endstation); ako Rück naiđe na isto mjesto kao Hin, uzima drugo pitanje.
const fragenProOrt = {};
for (const rf of Object.values(routenfragen)) {
  if (!rf.ort || !(rf.routen || []).includes("de")) continue;
  (fragenProOrt[rf.ort] ||= []).push(rf.code);
}
for (const l of Object.values(fragenProOrt)) l.sort();
const benutzteRoutenfragen = new Set();
const nachbarKante = new Set(lies("routen/netz_de.yaml").kanten.flatMap(([a, b]) => [a + "|" + b, b + "|" + a]));
const netzIdsPlan = new Set(lies("routen/orte.yaml").orte.map((o) => o.id));
const tage = planDateien.map((f) => {
  const plan = yaml.load(fs.readFileSync(path.join(planDir, f), "utf8"));
  // Tagesdreieck (Sprint 01): stari format (6 stanica / 3 cilja) ne prolazi; djelomično valjan trokut ruši build
  const fehler = dreieckPruefen(plan, { nachbarKante, orte: netzIdsPlan });
  if (fehler.length) throw new Error(`${f}: ${fehler.join("; ")}`);
  const je_ort = {};
  Object.keys(fragenProOrt)
    .sort()
    .forEach((ort, i) => {
      const l = fragenProOrt[ort];
      const a = l[(2 * plan.tag + i) % l.length];
      const b = l[(2 * plan.tag + i + 1) % l.length];
      je_ort[ort] = a === b ? [a] : [a, b];
      je_ort[ort].forEach((c) => benutzteRoutenfragen.add(c));
    });
  return {
    tag: plan.tag,
    format: plan.format,
    stationen: plan.stationen,
    trassen: Object.fromEntries(Object.entries(plan.trassen).map(([k, t]) => [k, { ueber: t.ueber || [], km: t.km, ids: t.ids }])),
    hin: plan.hinfahrt.map((id) => kat(f, id)),
    rueck: plan.rueckfahrt.map((id) => kat(f, id)),
    routenfrage: { platz: plan.routenfrage?.ersetzt_platz ?? 1, rueck_platz: plan.routenfrage?.rueck_ersetzt_platz ?? 5, je_ort },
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

// Polja (Voronoi oko svih točaka mreže, odrezano granicom Njemačke) – bodovanje površinom
const F = felderBerechnen({ orte: netzOrte, laender: karte.laender, w: karte.w, h: karte.h, proj: karte.proj });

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
    rueckfahrt_sperre_h: regeln.rueckfahrt_sperre_h ?? 4,
    rueckfahrt_spaetestens: regeln.rueckfahrt_spaetestens ?? "23:30",
    rueckfahrt_sperre_spaet_h: regeln.rueckfahrt_sperre_spaet_h ?? 1,
    seltenheit_min_fahrten: regeln.seltenheit_min_fahrten ?? 50,
    seltenheit_k: regeln.seltenheit_k ?? 100,
  },
  netz: { orte: netzOrte, kanten },
  felder: F.felder,
  deutschland_km2: F.deutschland_km2,
  klein: kleinDE,
  texte,
  tage,
  // lokalna pitanja (po šifri), jednom za sve dane
  routenfragen: Object.fromEntries(
    [...benutzteRoutenfragen].sort().map((code) => {
      const rf = routenfragen[code];
      return [code, frageAus(rf, { bereich: "route", code: rf.code, ort: orte[rf.ort]?.name || rf.ort })];
    })
  ),
};
// Puni podaci (s odgovorima) uvijek u data/spiel-voll.json – za supabase:tage i supabase:sync (ne ide u preglednik).
fs.writeFileSync(path.join(WEB, "data", "spiel-voll.json"), JSON.stringify(spiel));
// Supabase način (Sprint 02c): odgovori se provjeravaju na serveru, pa igra dobiva pitanja BEZ popisa odgovora.
// Način = u .env.local postoje NEXT_PUBLIC_SUPABASE_URL i ..._PUBLISHABLE_KEY, a NEXT_PUBLIC_WIEWEIT_LOKAL nije 1 (isto kao lib/server.ts).
function envLokal() {
  const p = path.join(WEB, ".env.local");
  const env = {};
  if (fs.existsSync(p))
    for (const z of fs.readFileSync(p, "utf8").split(/\r?\n/)) {
      const m = z.match(/^\s*([A-Z0-9_]+)\s*=\s*(.*?)\s*$/);
      if (m) env[m[1]] = m[2].replace(/^["']|["']$/g, "");
    }
  return { ...env, ...process.env };
}
const ENV = envLokal();
const SERVER = !!ENV.NEXT_PUBLIC_SUPABASE_URL && !!ENV.NEXT_PUBLIC_SUPABASE_PUBLISHABLE_KEY && ENV.NEXT_PUBLIC_WIEWEIT_LOKAL !== "1";
const ohne = (f) => ({ ...f, antworten: [], anzahl_antworten: f.antworten.length });
const fuerIgru = SERVER
  ? {
      ...spiel,
      tage: spiel.tage.map((t) => ({ ...t, hin: t.hin.map(ohne), rueck: t.rueck.map(ohne) })),
      routenfragen: Object.fromEntries(Object.entries(spiel.routenfragen).map(([c, f]) => [c, ohne(f)])),
    }
  : spiel;
fs.writeFileSync(path.join(WEB, "data", "spiel.json"), JSON.stringify(fuerIgru));
console.log(SERVER ? "data: Supabase način – spiel.json BEZ popisa odgovora (provjera na serveru)" : "data: lokalni način – spiel.json s odgovorima");
const n = tage.reduce((s, t) => s + t.hin.length + t.rueck.length, 0);
console.log(`data: lokalna pitanja: ${Object.keys(spiel.routenfragen).length} (mjesta s pitanjima: ${Object.keys(fragenProOrt).length}); trasa: ${tage.reduce((s, t) => s + Object.keys(t.trassen).length, 0)}`);
console.log(`data: ${tage.length} dana, ${n} pitanja, mreža ${netzOrte.length} stanica / ${kanten.length} veza, ${F.felder.length} polja (${F.summe_km2.toLocaleString("de-DE")} km²), ${kleinDE.length} manjih mjesta, ${Object.keys(texte).length} tekstova`);
