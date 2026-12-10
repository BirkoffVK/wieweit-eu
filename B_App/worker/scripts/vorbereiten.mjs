// Priprema Workera (Sprint 04f): podaci iz igre → src/daten.json, javni ključ → .dev.vars (samo za `wrangler dev`).
// Pokretanje: `npm run daten` (ili automatski kod `npm run dev` / `npm run deploy`) iz B_App/worker.
// Ulaz: ../web/data/spiele/de.json (glavna igra) i karte_de.json
//       (`npm run data` u web/), ../web/app/globals.css (boje teme),
//       64-02b: savezna zemlja, koordinate i Wikipedia kolodvora iz data/spiele/<igra>.json → orte_info (build ih čita iz baze, netz_orte),
//       Sprint 16: ../web/data/spiele/*.json (sve lige: koordinate po karti lige, veze, tekstovi), ../web/data/karte_<liga>.json,
//       64-04a: slike i činjenice iz orte_info (baza → build), slike u Supabase Storageu,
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

// stanice (Sprint 05): savezna zemlja i Wikipedia (64-02b: iz baze preko builda – orte_info; polja gradove-države pripisuju susjedima),
// tekst/pozdrav iz igre (texte), površina polja (felder.a), veze u mreži (netz.kanten)
if (!spiel.orte_info) throw new Error("data/spiele/de.json nema orte_info – pokreni `npm run data` u web/ (SQL 64-02a)");
const orteInfo = spiel.orte_info;
const flaeche = Object.fromEntries(spiel.felder.map((f) => [f.id, f.a]));
const stationen = {};
for (const o of spiel.netz.orte) {
  const info = orteInfo[o.id];
  if (!info) throw new Error(`orte_info: nema stanice ${o.id}`);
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
const geo = {}; // 64-02b: punjeno po igri iz orte_info (data/spiele/<igra>.json)
// slike i činjenice (O3/O4; 64-04a: iz baze preko builda – orte_info): slika u Supabase Storageu (bucket 'bahnhof', samo odobrena),
// činjenice kao brojevi (stanovnici + datum stanja, nadmorska visina) – rečenicu slaže tekst sučelja na jeziku zahtjeva
const STORAGE = (() => {
  const p = path.join(WEB, ".env.local");
  const z = fs.existsSync(p) ? fs.readFileSync(p, "utf8").match(/^\s*NEXT_PUBLIC_SUPABASE_URL\s*=\s*(.*?)\s*$/m) : null;
  return `${(z?.[1]?.replace(/^["']|["']$/g, "") || "https://auth.wieweit.com").replace(/\/$/, "")}/storage/v1/object/public/bahnhof/`;
})();
const medien = {};
function medienAus(info) {
  for (const [id, e] of Object.entries(info ?? {})) {
    if (medien[id] || !(e.bild || e.ew != null || e.hoehe != null)) continue;
    medien[id] = {
      ...(e.wiki ? { wiki: e.wiki } : {}),
      ...(e.bild ? { bild: { src: STORAGE + encodeURIComponent(e.bild.datei), autor: e.bild.autor, lizenz: e.bild.lizenz, lizenz_url: e.bild.lizenz_url, seite: e.bild.seite } } : {}),
      fakten: { ...(e.ew != null ? { ew: e.ew, stand: e.ew_stand } : {}), ...(e.hoehe != null ? { hoehe: e.hoehe } : {}) },
    };
  }
}
medienAus(spiel.orte_info);
const spieleInfo = (spiel.spiele ?? [{ id: "de", name: "WieWeit?", kurz: "WieWeit?", art: "haupt", pfad: "/de/" }]).map((s) => ({
  id: s.id,
  name: s.name,
  kurz: s.kurz ?? s.name,
  art: s.art,
  pfad: s.pfad,
  // 44-04: „/“ po jeziku preglednika i poddomene-ulazi (index.ts)
  ...(s.sprache ? { sprache: s.sprache } : {}),
  ...(s.einstieg ? { einstieg: s.einstieg } : {}),
  ...(s.land ? { land: s.land } : {}), // 57-08: zemlja karte (schema.org na stranici kolodvora)
  ...(s.zeitzone ? { zeitzone: s.zeitzone } : {}), // 57-09: dan igre po zoni karte (Reisen)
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
  Object.assign(geo, sp.orte_info ?? {});
  medienAus(sp.orte_info);
  for (const o of sp.netz.orte) {
    const g = geo[o.id];
    if (!g) throw new Error(`orte_info (${s.id}): nema mjesta ${o.id}`);
    const t = sp.texte?.[o.id];
    const md = medien[o.id];
    orte[o.id] ??= {
      n: o.name,
      t: o.typ,
      l: g.land,
      lat: g.lat,
      lon: g.lon,
      ...(g.wiki || md?.wiki ? { w: g.wiki ?? md.wiki } : {}),
      ...(g.wd ? { q: g.wd } : {}), // 57-08: Q-broj → Wikipedia na jeziku stranice
      s: {},
    };
    if (t && !orte[o.id].tx) Object.assign(orte[o.id], { tx: t.text, g: t.gruss });
    orte[o.id].s[s.id] = [o.x, o.y, fl[o.id] ?? null];
  }
}
// 64-03d: nazivi kolodvora (egzonimi) i rečenice po jeziku iz builda igre (web/public/daten/orte/<igra>_<jezik>.json, izvor baza netz_texte)
const orteSprachen = {};
const ORTE_DIR = path.join(WEB, "public", "daten", "orte");
if (fs.existsSync(ORTE_DIR))
  for (const f of fs.readdirSync(ORTE_DIR).filter((x) => /^[a-z]{2}_[a-z]{2}\.json$/.test(x))) {
    const s = f.slice(3, 5);
    for (const [id, x] of Object.entries(lesen(path.join(ORTE_DIR, f)))) if (orte[id]) (orteSprachen[s] ??= {})[id] = x;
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
  orteSprachen, // 64-03d
  karten,
  kantenSpiel,
  medien,
  // Sprint 40c: verzija objave – ključ cachea (index.ts) i ?v= na stil.css/fahrt.js, da nakon deploya nitko ne vidi staru stranicu
  version: Date.now().toString(36),
  domain: spiel.domain ?? "wieweit.com", // 44-04: content/spiele.yaml → domain (poddomene-ulazi)
  texte, // 44-01: jezici sučelja osim ugrađenog de-DE (web/texte/*.json) – src/texte.ts
  // 66-01: jezici u izborniku zaglavlja (kvačica u Übersetzung › Jezici u igri; web/data/ui-sprachen-menue.json iz builda igre); null = svi
  menue: fs.existsSync(path.join(WEB, "data", "ui-sprachen-menue.json")) ? JSON.parse(fs.readFileSync(path.join(WEB, "data", "ui-sprachen-menue.json"), "utf8")) : null,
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
