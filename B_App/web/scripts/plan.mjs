// Raspored dana (Koncept 2, Bahn-Netz): content/plan/de/tag-XX.yaml
// Svaki dan: 3 polazne (von) i 3 krajnje (nach) stanice, 8 pitanja za Hinfahrt i 8 drugih za Rückfahrt.
// Pravila: po jedna kategorija iz svakog od 8 područja po vožnji, nijedna se ne ponavlja u rasporedu,
// isti "basis" ne dva dana zaredom; svaki od 9 parova von→nach dug je 400–950 km kroz mrežu.
// Pitanje s rute: za svaku polaznu stanicu jedno njezino pitanje, zamjenjuje jedno mjesto u Hinfahrtu.
// Pokretanje: npm run plan  (postojeće ne dira; -- --ueberschreiben za sve)
import fs from "node:fs";
import path from "node:path";
import * as yaml from "js-yaml";
import { fileURLToPath } from "node:url";

const HIER = path.dirname(fileURLToPath(import.meta.url));
const CONTENT = path.resolve(HIER, "../../content");
const TAGE = 7; // 7 × 16 pitanja = 112 kategorija (po 14 iz svakog područja)
const SEED = 20261116;
const UEBERSCHREIBEN = process.argv.includes("--ueberschreiben");
const BEREICHE = ["geografie", "natur", "essen", "sport", "kultur", "wissenschaft", "alltag", "offen"];
const lies = (p) => yaml.load(fs.readFileSync(path.join(CONTENT, p), "utf8"));

function rng(seed) {
  let a = seed >>> 0;
  return () => {
    a = (a + 0x6d2b79f5) >>> 0;
    let t = a;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}
const rand = rng(SEED);
const mischen = (arr) => {
  const a = [...arr];
  for (let i = a.length - 1; i > 0; i--) {
    const j = Math.floor(rand() * (i + 1));
    [a[i], a[j]] = [a[j], a[i]];
  }
  return a;
};
function yamlDateien(dir) {
  const out = [];
  for (const e of fs.readdirSync(dir, { withFileTypes: true })) {
    const p = path.join(dir, e.name);
    if (e.isDirectory()) out.push(...yamlDateien(p));
    else if (e.name.endsWith(".yaml") && !e.name.endsWith(".neu.yaml")) out.push(p);
  }
  return out;
}

// --- kategorije: po području 2 × TAGE (Hin + Rück), isti basis ne uzastopno ---
const proBereich = Object.fromEntries(BEREICHE.map((b) => [b, []]));
for (const f of yamlDateien(path.join(CONTENT, "kategorien"))) {
  const k = yaml.load(fs.readFileSync(f, "utf8"));
  if (!(k.routen || []).includes("de") || !proBereich[k.bereich]) continue;
  proBereich[k.bereich].push({ id: k.id, basis: k.basis || k.id });
}
const raspored = {};
for (const b of BEREICHE) {
  const n = 2 * TAGE;
  const pool = proBereich[b];
  if (pool.length < n) throw new Error(`${b}: samo ${pool.length} kategorija za ${n} mjesta`);
  let ok = null;
  for (let p = 0; p < 40000 && !ok; p++) {
    const streng = p < 20000; // prvo i "ne dan za danom", onda samo "ne isti dan"
    const izbor = mischen(pool).slice(0, n);
    // redoslijed: dan t → hin = izbor[2t], rück = izbor[2t+1]; isti basis ne isti dan ni dan za danom
    const tagBasis = (t) => [izbor[2 * t].basis, izbor[2 * t + 1].basis];
    let gut = true;
    for (let t = 0; t < TAGE && gut; t++) {
      const [h, r] = tagBasis(t);
      if (h === r) gut = false;
      if (streng && t > 0) {
        const [h0, r0] = tagBasis(t - 1);
        if ([h, r].some((x) => x === h0 || x === r0)) gut = false;
      }
    }
    if (gut) ok = izbor;
  }
  if (!ok) throw new Error(`${b}: ne mogu složiti raspored`);
  raspored[b] = ok;
}

// --- mreža i najkraći putovi ---
const orte = Object.fromEntries(lies("routen/orte.yaml").orte.map((o) => [o.id, o]));
const kanten = lies("routen/netz_de.yaml").kanten;
const nachbarn = Object.fromEntries(Object.keys(orte).map((id) => [id, []]));
for (const [a, b, km] of kanten) {
  nachbarn[a].push([b, km]);
  nachbarn[b].push([a, km]);
}
function dijkstra(von) {
  const dist = { [von]: 0 };
  const offen = new Set(Object.keys(orte));
  while (offen.size) {
    let u = null;
    for (const x of offen) if (dist[x] !== undefined && (u === null || dist[x] < dist[u])) u = x;
    if (u === null) break;
    offen.delete(u);
    for (const [v, km] of nachbarn[u]) if (dist[u] + km < (dist[v] ?? Infinity)) dist[v] = dist[u] + km;
  }
  return dist;
}
const alleDist = Object.fromEntries(Object.keys(orte).map((id) => [id, dijkstra(id)]));
const luft = (a, b) => {
  const A = orte[a], B = orte[b];
  const R = 6371, p1 = (A.lat * Math.PI) / 180, p2 = (B.lat * Math.PI) / 180;
  const dp = p2 - p1, dl = ((B.lon - A.lon) * Math.PI) / 180;
  return 2 * R * Math.asin(Math.sqrt(Math.sin(dp / 2) ** 2 + Math.cos(p1) * Math.cos(p2) * Math.sin(dl / 2) ** 2));
};

// polazne stanice: one koje imaju pitanja s rute
const codes = lies("routenfragen/codes.yaml").orte;
const mitFragen = codes.filter((c) => c.land === undefined || true).filter((c) => orte[c.ort] && c.fragen > 0);
const fragenVon = Object.fromEntries(mitFragen.map((c) => [c.ort, c]));
const vonKandidaten = Object.keys(fragenVon);
const nachKandidaten = Object.keys(orte).filter((id) => orte[id].typ !== "natur" || ["sylt", "ruegen", "zugspitze", "lindau", "berchtesgaden"].includes(id));

const benutztVon = new Set();
const benutztFrage = new Set();
function spreizen(liste, n) {
  // n stanica međusobno udaljenih barem 180 km (pohlepno nakon miješanja)
  const out = [];
  for (const x of mischen(liste)) if (out.every((y) => luft(x, y) >= 180)) out.push(x);
  return out.length >= n ? out.slice(0, n) : null;
}
function waehleStationen() {
  for (let p = 0; p < 5000; p++) {
    let frei = vonKandidaten.filter((v) => !benutztVon.has(v));
    if (frei.length < 6) {
      benutztVon.clear();
      frei = vonKandidaten;
    }
    const von = spreizen(frei, 3);
    if (!von) continue;
    const passt = nachKandidaten.filter((n) => !von.includes(n) && von.every((v) => alleDist[v][n] >= 400 && alleDist[v][n] <= 950));
    const nach = spreizen(passt, 3);
    if (!nach) continue;
    von.forEach((v) => benutztVon.add(v));
    return { von, nach };
  }
  throw new Error("ne mogu naći stanice");
}

const ziel = path.join(CONTENT, "plan", "de");
fs.mkdirSync(ziel, { recursive: true });
let geschrieben = 0;
for (let t = 0; t < TAGE; t++) {
  const { von, nach } = waehleStationen();
  const datei = path.join(ziel, `tag-${String(t + 1).padStart(2, "0")}.yaml`);
  const hin = mischen(BEREICHE).map((b) => raspored[b][2 * t].id);
  const rueck = mischen(BEREICHE).map((b) => raspored[b][2 * t + 1].id);
  const routenfragen = {};
  for (const v of von) {
    const c = fragenVon[v];
    const nummern = mischen(Array.from({ length: c.fragen }, (_, i) => i + 1)).filter((n) => !benutztFrage.has(`${c.code}-${n}`));
    const n = nummern[0] ?? 1;
    benutztFrage.add(`${c.code}-${n}`);
    routenfragen[v] = `${c.code}-${String(n).padStart(2, "0")}`;
  }
  const plan = {
    tag: t + 1,
    netz: "de",
    von,
    nach,
    hinfahrt: hin,
    rueckfahrt: rueck,
    routenfrage: { ersetzt_platz: 1 + Math.floor(rand() * 8), je_von: routenfragen },
  };
  if (fs.existsSync(datei) && !UEBERSCHREIBEN) continue;
  const info = von.map((v) => `${orte[v].name}: ` + nach.map((n) => `${orte[n].name} ${Math.round(alleDist[v][n])}`).join(", ")).join(" | ");
  const kopf = `# Tag ${t + 1} – generiert mit scripts/plan.mjs (seed ${SEED}). Ručne izmjene su dopuštene.\n# km kroz mrežu: ${info}\n`;
  fs.writeFileSync(datei, kopf + yaml.dump(plan, { lineWidth: 140 }));
  geschrieben++;
}
// stari dani iznad TAGE (iz Koncepta 1) se brišu
for (const f of fs.readdirSync(ziel)) {
  const m = f.match(/^tag-(\d+)\.yaml$/);
  if (m && parseInt(m[1], 10) > TAGE && UEBERSCHREIBEN) fs.unlinkSync(path.join(ziel, f));
}
console.log(`plan: ${geschrieben} dana u content/plan/de (polazne stanice s pitanjima: ${vonKandidaten.length})`);
