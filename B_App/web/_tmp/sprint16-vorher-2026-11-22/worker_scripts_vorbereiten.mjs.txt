// Priprema Workera (Sprint 04f): podaci iz igre → src/daten.json, javni ključ → .dev.vars (samo za `wrangler dev`).
// Pokretanje: `npm run daten` (ili automatski kod `npm run dev` / `npm run deploy`) iz B_App/worker.
// Ulaz: ../web/data/spiele/de.json (glavna igra; Sprint 10b – spiel.json može biti Regio igra) i karte_de.json
//       (`npm run data` u web/), ../web/app/globals.css (boje teme),
//       ../content/routen/orte.yaml (savezna zemlja, naslov Wikipedia članka – Sprint 05),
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
  cssVars: bloecke.join("\n"),
};
fs.mkdirSync(path.join(W, "src"), { recursive: true });
fs.writeFileSync(path.join(W, "src", "daten.json"), JSON.stringify(daten));
console.log(`worker: src/daten.json (${Object.keys(daten.stationen).length} stanica, ${Math.round(JSON.stringify(daten).length / 1024)} KB)`);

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
  const url = env.NEXT_PUBLIC_SUPABASE_URL || "https://fjbgvvpywfjjprdkdnxv.supabase.co";
  fs.writeFileSync(path.join(W, ".dev.vars"), `SUPABASE_URL=${url}\nSUPABASE_PUBLISHABLE_KEY=${key}\n`);
  console.log("worker: .dev.vars (javni ključ iz web/.env.local)");
} else {
  console.warn("worker: u web/.env.local nema NEXT_PUBLIC_SUPABASE_PUBLISHABLE_KEY – stranice Reisen neće imati podatke");
}
if (!fs.existsSync(path.join(WEB, "out", "index.html"))) {
  console.warn("worker: nema ../web/out – za igru u Workeru najprije `npm run build` u web/");
}
export { key as PUBLISHABLE_KEY, env as WEB_ENV };
