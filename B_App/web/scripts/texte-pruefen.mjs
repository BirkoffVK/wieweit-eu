// Sprint 37 – čuvar tekstova (odluka Kresimira 25. 11. 2026: tekst sučelja nikad izravno u kodu).
// npm run texte:pruefen   (iz B_App/web)
// 1) traži njemački tekst koji je ostao u .ts/.tsx (JSX tekst i string literali);
// 2) traži ključeve iz texte/de-DE.json koje nitko ne koristi;
// 3) provjerava da ostali jezici (texte/*.json) nemaju ključeve kojih nema u de-DE;
// 4) provjerava da vozila, stupnjevi i Erfolgi iz content/ imaju tekst u de-DE (novi id = novi ključ).
// Iznimke: redak s komentarom `texte:ignore`, blok između `texte:ignore-start` i `texte:ignore-end`.
// Ne provjeravaju se datoteke koje se kopiraju na server (lib/erkennen, felder, netz, fahrt, typen) ni lib/tagplan (razvojne poruke o planu dana).
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { envLokal } from "./env.mjs";

const WEB = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const PRESKOCI = new Set(["lib/texte.ts", "lib/erkennen.ts", "lib/felder.ts", "lib/netz.ts", "lib/fahrt.ts", "lib/typen.ts", "lib/tagplan.ts", "lib/trassen.ts", "lib/testdaten.ts"]);
// ključevi koji se slažu u kodu (npr. server.<kod>) – ne javljaju se kao nekorišteni
const DINAMICKI = ["admin.app_bs_status_", "sperre.grund_", "admin.app_fehler_", "admin.app_pk_", "admin.app_sr_grund_", "server.", "db.", "auth.", "moderation.grund_", "duell.thema_", "duell.bereich_", "fahrzeug.", "stufe_mat.", "erfolg_gruppe.", "erfolge.fehler_", "klient.", "fahrscheine.fehler_", "gruppe.fehler_", "admin.es_fehler_", "admin.es_bereich_", "admin.es_h_", "admin.ef_g_", "admin.ef_fehler_", "admin.eb_h_", "admin.pa_fehler_", "admin.nk_art_", "admin.nk_fehler_", "admin.kzl_", "admin.kiz_", "admin.ka_nacin_"]; // klient.*: skripta Workera u pregledniku (T("…") bez prefiksa)

function datoteke(dir) {
  const out = [];
  for (const e of fs.readdirSync(path.join(WEB, dir), { withFileTypes: true })) {
    const rel = path.posix.join(dir, e.name);
    if (e.isDirectory()) out.push(...datoteke(rel));
    else if (/\.(ts|tsx)$/.test(e.name) && !PRESKOCI.has(rel)) out.push(rel);
  }
  return out;
}

const NJEM = /[äöüßÄÖÜ„“]|\b[A-ZÄÖÜ][a-zäöüß]{2,}\b.*\b[a-zäöüß]{2,}\b/;
const NIJE_TEKST = /^(\s*|[\w\-./:#@?=&%{}$[\]()*,|+]+|var\(.*|rgba?\(.*)$/;
const nalazi = [];
const koristeni = new Set();
// 45-01a: i nova admin aplikacija (admin-app) – isti tekstovi (admin.*), isto pravilo „bez teksta u kodu“
const ADMIN_APP = ["../admin-app/app", "../admin-app/components", "../admin-app/lib"].filter((d) => fs.existsSync(path.join(WEB, d)));
for (const rel of [...datoteke("app"), ...datoteke("components"), ...datoteke("lib"), ...ADMIN_APP.flatMap(datoteke)]) {
  const redovi = fs.readFileSync(path.join(WEB, rel), "utf8").split(/\r?\n/);
  let ignor = false;
  redovi.forEach((red, i) => {
    for (const m of red.matchAll(/\bt[nx]?\(\s*"([a-z0-9_.]+)"/g)) koristeni.add(m[1]);
    for (const m of red.matchAll(/"([a-z][a-z0-9_]*\.[a-z0-9_.]+)"/g)) koristeni.add(m[1]); // ključ u tablici (TextKey)
    if (red.includes("texte:ignore-start")) ignor = true;
    if (red.includes("texte:ignore-end")) return void (ignor = false);
    if (ignor || red.includes("texte:ignore")) return;
    const s = red.trim();
    if (!s || s.startsWith("//") || s.startsWith("*") || s.startsWith("/*") || s.startsWith("{/*") || s.startsWith("import ")) return;
    const kod = red.replace(/\{\/\*.*?\*\/\}/g, "").replace(/\s\/\/\s.*$/, "");
    let nalaz = null;
    for (const m of kod.matchAll(/"((?:[^"\\]|\\.)*)"|`((?:[^`\\]|\\.)*)`/g)) {
      const v = (m[1] ?? m[2] ?? "").replace(/\$\{[^}]*\}/g, " ");
      if (NIJE_TEKST.test(v) || /^[a-z0-9_.]+$/.test(v)) continue;
      if (/^(use client|en-CA|[a-z]{2}(-[A-Z]{2})?)$/.test(v)) continue;
      if (NJEM.test(v) || /^[A-ZÄÖÜ][a-zäöüß]+[.!?]?$/.test(v.trim())) nalaz = v;
    }
    // JSX tekst između oznaka, i unutar uvjeta {x && <span>…</span>}
    for (const m of kod.matchAll(/>([^<>]*)</g)) {
      if (/\{[^}]*$/.test(m[1]) || /^[^{]*\}/.test(m[1])) continue; // dio izraza, ne tekst
      const v = m[1].replace(/\{[^{}]*\}/g, " ").trim();
      if (/[A-Za-zÄÖÜäöüß]{3,}/.test(v) && !/[=;()&|]|^[,:]|^[\w$.]+$|\bnew\b/.test(v) && !nalaz) nalaz = v;
    }
    // JSX tekst: ono što ostane izvan {…} i <…>
    const jsx = kod.replace(/\{[^{}]*\}/g, " ").replace(/<[^<>]*>/g, " ");
    const kodRed =
      /^\s*[a-z_$][\w$]*\??:\s/.test(jsx) || // svojstvo objekta
      /(\{|\*\/\})\s*$/.test(jsx) || // blok / kraj komentara
      /\?\.|\s\?\s|&&|\|\||\bas\b/.test(jsx) || // izraz
      /=>|[;=(]|^\s*(return|const|let|if|else|case|export|function|type|break|default|await|throw|try|declare|interface)\b/.test(jsx);
    if (!nalaz && !kodRed && /^\s*[^\s=:;,(){}[\]<>/'"`|&?.!+\-*]/.test(jsx)) {
      const tekst = jsx.trim();
      if (/[A-Za-zÄÖÜäöüß]{3,}/.test(tekst) && !/^[a-z_$][\w$.]*,?$/.test(tekst) && !/^[A-Z][\w$]*,?$/.test(tekst)) nalaz = tekst;
    }
    if (nalaz) nalazi.push(`${rel}:${i + 1}: ${nalaz.slice(0, 90)}`);
  });
}

// ključevi koje koristi Worker (javne stranice) – isti izvor tekstova; T("…") / Tn("…") u worker/src
const WORKER = path.resolve(WEB, "../worker/src");
if (fs.existsSync(WORKER))
  for (const f of fs.readdirSync(WORKER).filter((f) => f.endsWith(".ts")))
    for (const m of fs.readFileSync(path.join(WORKER, f), "utf8").matchAll(/\b(?:T|Tn)\(\s*"([a-z0-9_.]+)"|"([a-z][a-z0-9_]*\.[a-z0-9_.]+)"/g)) koristeni.add(m[1] ?? m[2]);

// 78-00l: stari statični admin (B_App/admin, texte-admin.mjs) uklonjen – provjera admin/texte.js više ne postoji

const texteDir = path.join(WEB, "texte");
const adminDir = path.join(WEB, "texte-admin"); // 45-03j: ključevi admin.* odvojeni od igre
const deIgra = JSON.parse(fs.readFileSync(path.join(texteDir, "de-DE.json"), "utf8"));
const deAdmin = JSON.parse(fs.readFileSync(path.join(adminDir, "de-DE.json"), "utf8"));
const de = { ...deIgra, ...deAdmin };
const nekoristeni = Object.keys(de).filter((k) => !koristeni.has(k) && !DINAMICKI.some((p) => k.startsWith(p)));
const visak = [];
for (const f of fs.readdirSync(texteDir).filter((f) => f.endsWith(".json") && f !== "de-DE.json")) {
  const j = JSON.parse(fs.readFileSync(path.join(texteDir, f), "utf8"));
  for (const k of Object.keys(j)) if (!(k in deIgra) && !k.startsWith("_")) visak.push(`${f}: ${k}`); // _basis (44-01): osnova datoteke „samo razlike“
}
// 45-03j: datoteke igre bez admin.*, datoteke admina samo admin.* (i samo ključevi iz texte-admin/de-DE.json)
for (const k of Object.keys(deIgra)) if (k.startsWith("admin.")) visak.push(`de-DE.json: ${k} – pripada u texte-admin/`);
for (const k of Object.keys(deAdmin)) if (!k.startsWith("admin.")) visak.push(`texte-admin/de-DE.json: ${k} – pripada u texte/`);
for (const f of fs.readdirSync(adminDir).filter((f) => f.endsWith(".json") && f !== "de-DE.json")) {
  const j = JSON.parse(fs.readFileSync(path.join(adminDir, f), "utf8"));
  for (const k of Object.keys(j)) if (!(k in deAdmin) && !k.startsWith("_")) visak.push(`texte-admin/${f}: ${k}`);
}

// 4) sadržaj: svako vozilo mora imati tekst u de-DE (tekst po id-u). 64-01a: vozila iz pravila (izvor: baza, spiel_regeln)
// 78-00h3: data/spiel.json više nema – pravila izravno iz baze (javni RPC igre_liste + igra_daten, kao Worker); bez veze provjera se preskače
const sadrzaj = [];
const R = await (async () => {
  try {
    const env = envLokal(WEB);
    const rpc = async (fn, args = {}) => {
      const r = await fetch(`${env.NEXT_PUBLIC_SUPABASE_URL}/rest/v1/rpc/${fn}`, {
        method: "POST",
        headers: { apikey: env.NEXT_PUBLIC_SUPABASE_PUBLISHABLE_KEY, "Content-Type": "application/json" },
        body: JSON.stringify(args),
      });
      if (!r.ok) throw new Error(`${fn}: HTTP ${r.status}`);
      return r.json();
    };
    const igre = await rpc("igre_liste");
    return (await rpc("igra_daten", { p_igra: igre[0].id })).regeln;
  } catch (e) {
    console.warn(`texte: pravila iz baze nisu dostupna (${e.message}) – provjera vozila preskočena`);
    return null;
  }
})();
if (R) for (const f of [...R.fahrzeuge, R.jackpot]) if (!(`fahrzeug.${f.id}` in de)) sadrzaj.push(`pravila (baza): fahrzeug.${f.id}`);
// Erfolge (37-06): nazivi i tekstovi žive u bazi (admin → Erfolge), ne u datoteci jezika

console.log(`Tekstova u de-DE.json: ${Object.keys(deIgra).length} igra + ${Object.keys(deAdmin).length} admin`);
if (nalazi.length) console.log(`\nMoguć tekst u kodu (${nalazi.length}):\n  ` + nalazi.join("\n  "));
if (nekoristeni.length) console.log(`\nNekorišteni ključevi (${nekoristeni.length}):\n  ` + nekoristeni.join("\n  "));
if (sadrzaj.length) console.log(`\nSadržaj bez teksta u de-DE (${sadrzaj.length}) – dodati u texte/de-DE.json:\n  ` + sadrzaj.join("\n  "));
if (visak.length) console.log(`\nKljučevi kojih nema u de-DE (${visak.length}):\n  ` + visak.join("\n  "));
if (!nalazi.length && !nekoristeni.length && !visak.length && !sadrzaj.length) console.log("Sve u redu.");
process.exitCode = nalazi.length || visak.length || sadrzaj.length ? 1 : 0;
