// Sprint 37 (odluka Kresimira 25. 11. 2026: „prevedi i admin“) – admin (statična stranica, bez builda) dobiva tekstove iz istog
// izvora kao igra: web/texte/<jezik>.json → admin/texte.js (ključevi admin.*, server.*, fahrzeug.* i svi ostali koje admin koristi).
// npm run texte:admin   (iz B_App/web) – pokrenuti nakon svake promjene tekstova admina; texte:pruefen javlja ako je zastarjelo.
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const WEB = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const ZIEL = path.resolve(WEB, "../admin/texte.js");
const PRAEFIXE = ["admin.", "server.", "fahrzeug."];
const OSNOVA = "de-DE"; // svi ključevi; ostali jezici samo ono što imaju (rezerva: osnova)

// 44-01 (odluka Kresimira 28. 11. 2026: jezik sučelja ≠ igra): svi jezici iz web/texte/ idu u admin; jezik sučelja admina bira se
// u adresi `?sprache=hr-HR` / `?sprache=xx` (pseudo-jezik: svaki tekst u [zagradama]) / `?sprache=` (natrag na osnovu) i pamti se
// u pregledniku. Izbor u zaglavlju i po admin računu: Sprint 44-06.
// 45-03j (odluka Kresimira 1. 12. 2026): ključevi admin.* su u web/texte-admin/<jezik>.json; admin dobiva samo jezike koji tamo
// postoje (de-DE, en-GB, hr-HR), a za svaki spaja tekstove igre (server.*, fahrzeug.*, …) i admina.
const lies = (f) => (fs.existsSync(f) ? JSON.parse(fs.readFileSync(f, "utf8")) : {});
export function adminTexteJs() {
  const dir = path.join(WEB, "texte");
  const adir = path.join(WEB, "texte-admin");
  const alle = { ...lies(path.join(dir, `${OSNOVA}.json`)), ...lies(path.join(adir, `${OSNOVA}.json`)) };
  // prefiksi + svaki ključ koji admin koristi iz drugih područja (npr. konto.anmelden, allgemein.weiter)
  const ADMIN = path.resolve(WEB, "../admin");
  const benutzt = new Set();
  for (const f of fs.readdirSync(ADMIN).filter((f) => /\.(js|html)$/.test(f) && f !== "texte.js"))
    for (const m of fs.readFileSync(path.join(ADMIN, f), "utf8").matchAll(/\b(?:T|Tn)\(\s*"([a-z0-9_.]+)"|data-t(?:-[a-z-]+)?="([a-z0-9_.]+)"/g))
      benutzt.add(m[1] ?? m[2]);
  const admin = (k) => benutzt.has(k) || PRAEFIXE.some((p) => k.startsWith(p));
  const texte = { [OSNOVA]: Object.fromEntries(Object.entries(alle).filter(([k]) => admin(k))) };
  const basis = { "de-AT": OSNOVA, "de-CH": OSNOVA };
  for (const f of fs.readdirSync(adir).filter((f) => f.endsWith(".json") && f !== `${OSNOVA}.json`).sort()) {
    const s = f.slice(0, -5);
    const { _basis, ...j } = { ...lies(path.join(dir, f)), ...lies(path.join(adir, f)) };
    if (typeof _basis === "string") basis[s] = _basis;
    texte[s] = Object.fromEntries(Object.entries(j).filter(([k]) => admin(k)));
  }
  return `// AUTOMATSKI GENERIRANO (npm run texte:admin u B_App/web) iz web/texte/*.json i web/texte-admin/*.json – ne uređivati ovdje.
// Sprint 37: tekstovi admina. T("admin.ključ", { ime }) ; Tn(ključ, broj) ; elementi s data-t, data-t-title, data-t-placeholder,
// data-t-aria-label, data-t-alt dobivaju tekst pri učitavanju (textAnwenden).
// 44-01: jezik sučelja admina – ?sprache=<jezik> | ?sprache=xx (pseudo) | ?sprache= (osnova); pamti se u pregledniku.
"use strict";
const WIEWEIT_TEXTE_ALLE = ${JSON.stringify(texte, null, 1)};
const WIEWEIT_BASIS = ${JSON.stringify(basis)};
const WIEWEIT_UI = (() => {
  let s = "";
  try {
    const q = new URLSearchParams(location.search).get("sprache");
    if (q !== null) q ? localStorage.setItem("wieweit-admin:sprache", q) : localStorage.removeItem("wieweit-admin:sprache");
    s = localStorage.getItem("wieweit-admin:sprache") || "";
  } catch {}
  return s === "xx" || WIEWEIT_TEXTE_ALLE[s] || WIEWEIT_BASIS[s] ? s : ${JSON.stringify(OSNOVA)};
})();
const WIEWEIT_SPRACHE = WIEWEIT_UI === "xx" ? ${JSON.stringify(OSNOVA)} : WIEWEIT_UI; // jezik formata (brojevi, datumi, množina)
function wieweitWert(k) {
  for (let s = WIEWEIT_SPRACHE; s; s = WIEWEIT_BASIS[s]) {
    const w = WIEWEIT_TEXTE_ALLE[s] && WIEWEIT_TEXTE_ALLE[s][k];
    if (w !== undefined) return w;
  }
  return WIEWEIT_TEXTE_ALLE[${JSON.stringify(OSNOVA)}][k];
}
const wieweitPseudo = (w) => (WIEWEIT_UI === "xx" ? \`[\${w}]\` : w);
function T(k, v) {
  let w = wieweitWert(k);
  if (w === undefined) return k;
  if (typeof w !== "string") w = w.other;
  w = wieweitPseudo(w);
  return v ? w.replace(/\{(\w+)\}/g, (m, x) => (x in v ? String(v[x] ?? "") : m)) : w;
}
function Tn(k, n, v) {
  const w = wieweitWert(k);
  if (w === undefined) return k;
  const s = wieweitPseudo(typeof w === "string" ? w : w[new Intl.PluralRules(WIEWEIT_SPRACHE).select(n)] ?? w.other);
  return s.replace(/\{(\w+)\}/g, (m, x) => (x === "n" ? String(n) : v && x in v ? String(v[x] ?? "") : m));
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
  // 45-04 (1. 12. 2026): stari admin premješten u _tmp/admin_stari_45-04 (nova admin-app čita web/texte-admin/ sama) – bez mape nema što pisati
  if (!fs.existsSync(path.dirname(ZIEL))) {
    console.log("stari admin (B_App/admin) je u _tmp – texte:admin više ne treba, preskačem");
    process.exit(0);
  }
  fs.writeFileSync(ZIEL, adminTexteJs());
  console.log("admin/texte.js zapisan");
}
