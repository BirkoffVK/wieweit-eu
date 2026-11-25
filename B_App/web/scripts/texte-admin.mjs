// Sprint 37 (odluka Kresimira 25. 11. 2026: „prevedi i admin“) – admin (statična stranica, bez builda) dobiva tekstove iz istog
// izvora kao igra: web/texte/<jezik>.json → admin/texte.js (ključevi admin.*, server.*, fahrzeug.* i svi ostali koje admin koristi).
// npm run texte:admin   (iz B_App/web) – pokrenuti nakon svake promjene tekstova admina; texte:pruefen javlja ako je zastarjelo.
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const WEB = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const ZIEL = path.resolve(WEB, "../admin/texte.js");
const PRAEFIXE = ["admin.", "server.", "fahrzeug."];
const SPRACHE = "de-DE"; // jezik admina (kasnije po izboru moderatora)

export function adminTexteJs() {
  const alle = JSON.parse(fs.readFileSync(path.join(WEB, "texte", `${SPRACHE}.json`), "utf8"));
  // prefiksi + svaki ključ koji admin koristi iz drugih područja (npr. konto.anmelden, allgemein.weiter)
  const ADMIN = path.resolve(WEB, "../admin");
  const benutzt = new Set();
  for (const f of fs.readdirSync(ADMIN).filter((f) => /\.(js|html)$/.test(f) && f !== "texte.js"))
    for (const m of fs.readFileSync(path.join(ADMIN, f), "utf8").matchAll(/\b(?:T|Tn)\(\s*"([a-z0-9_.]+)"|data-t(?:-[a-z-]+)?="([a-z0-9_.]+)"/g))
      benutzt.add(m[1] ?? m[2]);
  const teil = Object.fromEntries(Object.entries(alle).filter(([k]) => benutzt.has(k) || PRAEFIXE.some((p) => k.startsWith(p))));
  return `// AUTOMATSKI GENERIRANO (npm run texte:admin u B_App/web) iz web/texte/${SPRACHE}.json – ne uređivati ovdje.
// Sprint 37: tekstovi admina. T("admin.ključ", { ime }) ; Tn(ključ, broj) ; elementi s data-t, data-t-title, data-t-placeholder,
// data-t-aria-label, data-t-alt dobivaju tekst pri učitavanju (textAnwenden).
"use strict";
const WIEWEIT_SPRACHE = ${JSON.stringify(SPRACHE)};
const WIEWEIT_TEXTE = ${JSON.stringify(teil, null, 1)};
function T(k, v) {
  let w = WIEWEIT_TEXTE[k];
  if (w === undefined) return k;
  if (typeof w !== "string") w = w.other;
  return v ? w.replace(/\\{(\\w+)\\}/g, (m, x) => (x in v ? String(v[x] ?? "") : m)) : w;
}
function Tn(k, n, v) {
  const w = WIEWEIT_TEXTE[k];
  if (w === undefined) return k;
  const s = typeof w === "string" ? w : w[new Intl.PluralRules(WIEWEIT_SPRACHE).select(n)] ?? w.other;
  return s.replace(/\\{(\\w+)\\}/g, (m, x) => (x === "n" ? String(n) : v && x in v ? String(v[x] ?? "") : m));
}
function textAnwenden(wurzel) {
  const r = wurzel || document;
  for (const e of r.querySelectorAll("[data-t]")) e.textContent = T(e.dataset.t);
  for (const a of ["title", "placeholder", "aria-label", "alt"])
    for (const e of r.querySelectorAll(\`[data-t-\${a}]\`)) e.setAttribute(a, T(e.getAttribute(\`data-t-\${a}\`)));
  document.documentElement.lang = WIEWEIT_SPRACHE.slice(0, 2);
}
textAnwenden();
`;
}

if (process.argv[1] && path.resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  fs.writeFileSync(ZIEL, adminTexteJs());
  console.log(`admin/texte.js zapisan (${SPRACHE})`);
}
