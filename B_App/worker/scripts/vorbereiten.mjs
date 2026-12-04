// Priprema Workera (Sprint 04f): podaci iz igre → src/daten.json, javni ključ → .dev.vars (samo za `wrangler dev`).
// Pokretanje: `npm run daten` (ili automatski kod `npm run dev` / `npm run deploy`) iz B_App/worker.
// Ulaz: ../web/data/spiele/de.json (glavna igra) i karte_de.json
//       (`npm run data` u web/), ../web/app/globals.css (boje teme),
//       ../content/routen/orte.yaml (savezna zemlja, naslov Wikipedia članka – Sprint 05),
//       Sprint 16: ../web/data/spiele/*.json (sve lige: koordinate po karti lige, veze, tekstovi), ../web/data/karte_<liga>.json,
//       ../content/routen/orte_regio.yaml (bivši Regio kolodvori – samo geo podaci; Sprint 60 Regio ukinut), ../content/routen/bahnhof_medien.yaml (slike i činjenice –
//       samo stavke s freigabe: true; puni tools/bahnhof_medien.py),
//       ../web/.env.local (samo NEXT_PUBLIC_SUPABASE_URL i NEXT_PUBLIC_SUPABASE_PUBLISHABLE_KEY – tajni ključ se ne čita).
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const HIER = path.dirname(fileURLToPath(import.meta.url));
const W = path.resolve(HIER, "..");
const WEB = path.resolve(W, "../web");

const lesen = (p) => JSON.parse(fs.readFileSync(p, "utf8"));
const spielPfad = path.join(WEB, "data", "spiele", "de.json");
if (!fs.existsSync(spielPfad)) throw new Error("nema ../web/data/spiele/de.json – najprije `npm run data` u web/");
const spiel = lesen(spielPfad);
const karte = lesen(path.join(WEB, "data", "karte_de.json"));

// boje teme (svijetla i tamna) iz igre – iste varijable na stranicama Reisen
const css = fs.readFileSync(path.join(WEB, "app", "globals.css"), "utf8");
const bloecke = [...css.matchAll(/(:root, \[data-theme="hell"\]|\[data-theme="dunkel"\]) \{[^}]*\}/g)].map((m) => m[0]);
if (bloecke.length < 2) throw new Error("globals.css: nisu pronađeni blokovi boja (hell/dunkel)");
// 37-11c: ljestvice (veličine slova, zaobljenja, širina stupca --stupac) i zajednički CSS zaglavlja/navigacije/reda liga iz igre
const ljestvice = css.match(/^:root \{[^}]*--fs-xs[^}]*\}/m)?.[0];
if (!ljestvice) throw new Error("globals.css: nije pronađen blok :root s ljestvicama (--fs-xs …)");
const kopfCss = fs.readFileSync(path.join(WEB, "app", "kopf.css"), "utf8");

// okvir karte = obris Njemačke (+ rub), da ispod ne ostaje prazno (karte_de ima i susjedna jezera)
const xs = [];
const ys = [];
for (const l of karte.laender) {
  const n = (l.d.match(/-?\d+(?:\.\d+)?/g) ?? []).map(Number);
  for (let i = 0; i + 1 < n.length; i += 2) {
    xs.push(n[i]);
    ys.push(n[i + 1]);
  }
}
const RUB = 12;
const box = [Math.floor(Math.min(...xs) - RUB), Math.floor(Math.min(...ys) - RUB), 0, 0];
box[2] = Math.ceil(Math.max(...xs) + RUB) - box[0];
box[3] = Math.ceil(Math.max(...ys) + RUB) - box[1];

// stanice (Sprint 05): savezna zemlja i Wikipedia iz orte.yaml (polja gradove-države pripisuju susjedima),
// tekst/pozdrav iz igre (texte), površina polja (felder.a), veze u mreži (netz.kanten)
const orteYaml = fs.readFileSync(path.resolve(W, "../content/routen/orte.yaml"), "utf8");
const orteInfo = {};
for (const m of orteYaml.matchAll(/\{ id: (\w+),[^}]*?land: (\w+)[^}]*\}/g)) {
  const w = m[0].match(/wikipedia: "([^"]+)"/);
  orteInfo[m[1]] = { land: m[2], ...(w ? { wiki: w[1] } : {}) };
}
const flaeche = Object.fromEntries(spiel.felder.map((f) => [f.id, f.a]));
const stationen = {};
for (const o of spiel.netz.orte) {
  const info = orteInfo[o.id];
  if (!info) throw new Error(`orte.yaml: nema stanice ${o.id}`);
  const t = spiel.texte?.[o.id];
  stationen[o.id] = {
    n: o.name,
    x: o.x,
    y: o.y,
    t: o.typ,
    l: info.land,
    a: flaeche[o.id] ?? null,
    ...(info.wiki ? { w: info.wiki } : {}),
    ...(t ? { tx: t.text, g: t.gruss } : {}),
  };
}

// ---------- Sprint 16 (odluke Kresimira 21. 11. 2026): jedna stranica po mjestu za sve lige ----------
// orte: mjesta svih igara; po ligi koordinate na karti te lige, površina polja i veze
const regioYaml = fs.readFileSync(path.resolve(W, "../content/routen/orte_regio.yaml"), "utf8");
const geo = {};
for (const txt of [orteYaml, regioYaml])
  for (const m of txt.matchAll(/\{ id: (\w+),[^}]*\}/g)) {
    const z = m[0];
    const feld = (k) => z.match(new RegExp(`${k}: "?([^",}]+)"?`))?.[1];
    geo[m[1]] = {
      land: feld("land"),
      lat: Number(feld("lat")),
      lon: Number(feld("lon")),
      ...(feld("regio") ? { regio: feld("regio") } : {}),
      ...(z.match(/wikipedia: "([^"]+)"/) ? { wiki: z.match(/wikipedia: "([^"]+)"/)[1] } : {}),
    };
  }
// slike i činjenice (O3/O4): samo odobreno (freigabe: true)
const medienPfad = path.resolve(W, "../content/routen/bahnhof_medien.yaml");
const medien = {};
if (fs.existsSync(medienPfad)) {
  const { createRequire } = await import("node:module");
  const yaml = createRequire(path.join(WEB, "package.json"))("js-yaml");
  const m = yaml.load(fs.readFileSync(medienPfad, "utf8")) ?? {};
  for (const [id, e] of Object.entries(m.orte ?? {})) {
    if (!e || e.freigabe !== true) continue;
    const bild = e.bild && e.bild.datei && e.bild.autor && e.bild.lizenz ? e.bild : null;
    if (e.bild && !bild) throw new Error(`bahnhof_medien.yaml: ${id} – slika bez autora ili licence`);
    medien[id] = {
      ...(e.wikipedia ? { wiki: e.wikipedia } : {}),
      ...(bild ? { bild: { src: `/bahnhof/${id}.jpg`, autor: bild.autor, lizenz: bild.lizenz, lizenz_url: bild.lizenz_url ?? null, seite: bild.seite ?? null } } : {}),
      fakten: (e.fakten ?? []).filter((f) => f && f.text && f.quelle && f.stand),
    };
  }
}
const spieleInfo = (spiel.spiele ?? [{ id: "de", name: "WieWeit?", kurz: "WieWeit?", art: "haupt", pfad: "/de/" }]).map((s) => ({
  id: s.id,
  name: s.name,
  kurz: s.kurz ?? s.name,
  art: s.art,
  pfad: s.pfad,
  // 44-04: „/“ po jeziku preglednika i poddomene-ulazi (index.ts)
  ...(s.sprache ? { sprache: s.sprache } : {}),
  ...(s.einstieg ? { einstieg: s.einstieg } : {}),
}));
const orte = {};
const karten = {};
const kantenSpiel = {};
for (const s of spieleInfo) {
  // 44-07: podaci i karta svake igre po pravilu imena (data/spiele/<igra>.json, data/karte_<igra>.json – i za de)
  const sp = s.id === "de" ? spiel : lesen(path.join(WEB, "data", "spiele", `${s.id}.json`));
  const kp = path.join(WEB, "data", `karte_${s.id}.json`);
  const k = lesen(kp);
  const kx = [];
  const ky = [];
  for (const l of k.laender) {
    const n = (l.d.match(/-?\d+(?:\.\d+)?/g) ?? []).map(Number);
    for (let i = 0; i + 1 < n.length; i += 2) {
      kx.push(n[i]);
      ky.push(n[i + 1]);
    }
  }
  const b = [Math.floor(Math.min(...kx) - RUB), Math.floor(Math.min(...ky) - RUB), 0, 0];
  b[2] = Math.ceil(Math.max(...kx) + RUB) - b[0];
  b[3] = Math.ceil(Math.max(...ky) + RUB) - b[1];
  karten[s.id] = { w: k.w, h: k.h, box: b, laender: k.laender.map((l) => l.d), seen: (k.seen ?? []).map((x) => (typeof x === "string" ? x : x.d)).filter(Boolean) };
  kantenSpiel[s.id] = sp.netz.kanten.map(([a, c, km]) => [a, c, km]);
  const fl = Object.fromEntries(sp.felder.map((f) => [f.id, f.a]));
  for (const o of sp.netz.orte) {
    const g = geo[o.id];
    if (!g) throw new Error(`orte.yaml / orte_regio.yaml: nema mjesta ${o.id}`);
    const t = sp.texte?.[o.id];
    const md = medien[o.id];
    orte[o.id] ??= {
      n: o.name,
      t: o.typ,
      l: g.land,
      lat: g.lat,
      lon: g.lon,
      ...(g.wiki || md?.wiki ? { w: g.wiki ?? md.wiki } : {}),
      s: {},
    };
    if (t && !orte[o.id].tx) Object.assign(orte[o.id], { tx: t.text, g: t.gruss });
    orte[o.id].s[s.id] = [o.x, o.y, fl[o.id] ?? null];
  }
}
// Sprint 60: slike i činjenice kolodvora kojih više nema ni u jednoj igri (bivše Regio lige) ostaju u yaml-u, ali ne idu u Worker
for (const id of Object.keys(medien)) if (!orte[id]) delete medien[id];

// 44-01: ostali jezici sučelja (de-DE Worker uvozi izravno) – novi jezik = nova datoteka u web/texte/, bez izmjene koda
const TEXTE_DIR = path.join(WEB, "texte");
const texte = Object.fromEntries(
  fs.readdirSync(TEXTE_DIR).filter((f) => f.endsWith(".json") && f !== "de-DE.json").map((f) => [f.slice(0, -5), JSON.parse(fs.readFileSync(path.join(TEXTE_DIR, f), "utf8"))]),
);
const R = spiel.regeln;
const daten = {
  w: karte.w,
  h: karte.h,
  box,
  laender: karte.laender.map((l) => l.d),
  seen: (karte.seen ?? []).map((s) => (typeof s === "string" ? s : s.d)).filter(Boolean),
  stationen,
  kanten: spiel.netz.kanten.map(([a, b, km]) => [a, b, km]),
  fahrzeuge: R.fahrzeuge.map((f) => ({ id: f.id, e: f.emoji, ab: f.ab_seltenheit ?? 0 })),
  jackpot: { id: R.jackpot.id, e: R.jackpot.emoji },
  cssVars: [ljestvice, ...bloecke].join("\n"),
  kopfCss, // 37-11c: web/app/kopf.css – zaglavlje, navigacija, red liga (isti izvor kao igra)
  // Sprint 16
  spiele: spieleInfo,
  orte,
  karten,
  kantenSpiel,
  medien,
  // Sprint 40c: verzija objave – ključ cachea (index.ts) i ?v= na stil.css/fahrt.js, da nakon deploya nitko ne vidi staru stranicu
  version: Date.now().toString(36),
  domain: spiel.domain ?? "wieweit.com", // 44-04: content/spiele.yaml → domain (poddomene-ulazi)
  texte, // 44-01: jezici sučelja osim ugrađenog de-DE (web/texte/*.json) – src/texte.ts
};
fs.mkdirSync(path.join(W, "src"), { recursive: true });
fs.writeFileSync(path.join(W, "src", "daten.json"), JSON.stringify(daten));
console.log(
  `worker: src/daten.json (${Object.keys(daten.stationen).length} stanica glavne igre, ${Object.keys(orte).length} mjesta u ${spieleInfo.length} liga, ${Object.keys(medien).length} s odobrenim medijima, ${Math.round(JSON.stringify(daten).length / 1024)} KB)`
);

// .dev.vars: samo javni ključ (publishable) – nikad sb_secret_
const envPfad = path.join(WEB, ".env.local");
const env = {};
if (fs.existsSync(envPfad)) {
  for (const z of fs.readFileSync(envPfad, "utf8").split(/\r?\n/)) {
    const m = z.match(/^\s*(NEXT_PUBLIC_SUPABASE_URL|NEXT_PUBLIC_SUPABASE_PUBLISHABLE_KEY)\s*=\s*(.*?)\s*$/);
    if (m) env[m[1]] = m[2].replace(/^["']|["']$/g, "");
  }
}
const key = env.NEXT_PUBLIC_SUPABASE_PUBLISHABLE_KEY ?? "";
if (key) {
  if (!key.startsWith("sb_publishable_")) throw new Error("NEXT_PUBLIC_SUPABASE_PUBLISHABLE_KEY mora počinjati sa sb_publishable_");
  const url = env.NEXT_PUBLIC_SUPABASE_URL || "https://auth.wieweit.com";
  fs.writeFileSync(path.join(W, ".dev.vars"), `SUPABASE_URL=${url}\nSUPABASE_PUBLISHABLE_KEY=${key}\n`);
  console.log("worker: .dev.vars (javni ključ iz web/.env.local)");
} else {
  console.warn("worker: u web/.env.local nema NEXT_PUBLIC_SUPABASE_PUBLISHABLE_KEY – stranice Reisen neće imati podatke");
}
if (!fs.existsSync(path.join(WEB, "out", "index.html"))) {
  console.warn("worker: nema ../web/out – za igru u Workeru najprije `npm run build` u web/");
}
export { key as PUBLISHABLE_KEY, env as WEB_ENV };
