// Priprema Workera (Sprint 04f): izgled iz igre → src/daten.json, javni ključ → .dev.vars (samo za `wrangler dev`).
// Pokretanje: `npm run daten` (ili automatski kod `npm run dev` / `npm run deploy`) iz B_App/worker.
// 78-00i (Kresimir 10. 12. 2026: sav sadržaj u bazi, build samo za kod): daten.json nosi SAMO izgled i verziju objave koda –
//   cssVars (boje i ljestvice iz ../web/app/globals.css), kopfCss (../web/app/kopf.css), version (ključ cachea, ?v= na stil.css/fahrt.js).
//   Igre, kolodvori, obrisi, veze, slike, nazivi po jeziku, vozila i domena Worker čita iz baze (worker_daten, src/inhalt.ts);
//   ../web/data/* i ../web/public/daten/* se više ne čitaju.
// Ulaz još: ../web/.env.local (samo NEXT_PUBLIC_SUPABASE_* i NEXT_PUBLIC_PADDLE_* – tajni ključ se ne čita).
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const HIER = path.dirname(fileURLToPath(import.meta.url));
const W = path.resolve(HIER, "..");
const WEB = path.resolve(W, "../web");

// boje teme (svijetla i tamna) iz igre – iste varijable na stranicama Reisen
const css = fs.readFileSync(path.join(WEB, "app", "globals.css"), "utf8");
const bloecke = [...css.matchAll(/(:root, \[data-theme="hell"\]|\[data-theme="dunkel"\]) \{[^}]*\}/g)].map((m) => m[0]);
if (bloecke.length < 2) throw new Error("globals.css: nisu pronađeni blokovi boja (hell/dunkel)");
// 37-11c: ljestvice (veličine slova, zaobljenja, širina stupca --stupac) i zajednički CSS zaglavlja/navigacije/reda liga iz igre
const ljestvice = css.match(/^:root \{[^}]*--fs-xs[^}]*\}/m)?.[0];
if (!ljestvice) throw new Error("globals.css: nije pronađen blok :root s ljestvicama (--fs-xs …)");
const kopfCss = fs.readFileSync(path.join(WEB, "app", "kopf.css"), "utf8");

// .env.local: samo javne vrijednosti (NEXT_PUBLIC_*), nikad tajni ključevi
const envPfad = path.join(WEB, ".env.local");
const env = {};
if (fs.existsSync(envPfad)) {
  for (const z of fs.readFileSync(envPfad, "utf8").split(/\r?\n/)) {
    const m = z.match(/^\s*(NEXT_PUBLIC_(?:SUPABASE_URL|SUPABASE_PUBLISHABLE_KEY|PADDLE_CLIENT_TOKEN|PADDLE_PREIS_[A-Z_]+))\s*=\s*(.*?)\s*$/);
    if (m) env[m[1]] = m[2].replace(/^["']|["']$/g, "");
  }
}

const daten = {
  cssVars: [ljestvice, ...bloecke].join("\n"),
  kopfCss, // 37-11c: web/app/kopf.css – zaglavlje, navigacija, red liga (isti izvor kao igra)
  // Sprint 40c: verzija objave – ključ cachea (index.ts) i ?v= na stil.css/fahrt.js, da nakon deploya nitko ne vidi staru stranicu
  version: Date.now().toString(36),
  // Sprint 105-01: javni cjenik (/pricing/) čita cijene iz Paddlea u pregledniku – isti javni token i price ID-jevi kao igra
  paddle: {
    token: env.NEXT_PUBLIC_PADDLE_CLIENT_TOKEN ?? "",
    preise: {
      monat: env.NEXT_PUBLIC_PADDLE_PREIS_MONAT ?? "",
      jahr: env.NEXT_PUBLIC_PADDLE_PREIS_JAHR ?? "",
      familie_monat: env.NEXT_PUBLIC_PADDLE_PREIS_FAMILIE_MONAT ?? "",
      familie_jahr: env.NEXT_PUBLIC_PADDLE_PREIS_FAMILIE_JAHR ?? "",
    },
  },
};
fs.mkdirSync(path.join(W, "src"), { recursive: true });
fs.writeFileSync(path.join(W, "src", "daten.json"), JSON.stringify(daten));
console.log(`worker: src/daten.json (samo izgled i verzija, ${Math.round(JSON.stringify(daten).length / 1024)} KB; sadržaj iz baze – worker_daten)`);

// .dev.vars: samo javni ključ (publishable) – nikad sb_secret_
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
