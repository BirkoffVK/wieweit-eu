// Sprint 65-00a (Kresimir 5. 12. 2026): tekstovi sučelja igre i admina – izvor je baza (ui_texte), datoteke su zrcalo.
// Pri svakom buildu (igra: prebuild / build:alle; admin: vorbereiten):
//   1. novi ključevi iz koda (web/texte/de-DE.json, web/texte-admin/de-DE.json) → baza (ui_texte_sync; postojeći tekst se NE prepisuje,
//      ključ kojeg u kodu više nema → neaktivan)
//   2. sve iz baze → web/texte/<jezik>.json i web/texte-admin/<jezik>.json (ui_texte_export) – igra, Worker i admin ih čitaju kao i dosad.
// PRAVILO: novi ključ = upis u de-DE.json; postojeći tekst (i njemački) mijenja se SAMO u adminu (Übersetzung › Sučelje) – promjena u
// datoteci bi se pri sljedećem buildu prepisala iz baze.
// Bez veze s bazom (ili bez tajnog ključa) datoteke ostaju kakve jesu, uz upozorenje.
//
// Prvo punjenje (jednom, Kresimir, iz B_App/web):   npm run supabase:texte      ← svi postojeći jezici iz datoteka u bazu, pa zrcalo
// Potrebno u .env.local: NEXT_PUBLIC_SUPABASE_URL i SUPABASE_SECRET_KEY (sb_secret_…).
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { envLokal } from "./spiele.mjs";

const WEB = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const ORDNER = { spiel: path.join(WEB, "texte"), admin: path.join(WEB, "texte-admin") };
export const MENUE = path.join(WEB, "data", "ui-sprachen-menue.json"); // 66-01: nema datoteke (SQL 66-01 nije izveden) = svi jezici

const lesen = (p) => JSON.parse(fs.readFileSync(p, "utf8"));
const dateien = (dir) => fs.readdirSync(dir).filter((f) => /^[a-z]{2}-[A-Z]{2}\.json$/.test(f));

// zapis u istom obliku kao dosad (uvlaka i kraj retka postojeće datoteke), redoslijed ključeva = redoslijed njemačkog izvora
function schreiben(p, obj) {
  let ind = 1;
  let nl = "\n";
  if (fs.existsSync(p)) {
    const alt = fs.readFileSync(p, "utf8");
    ind = /\n( +)"/.exec(alt)?.[1].length ?? 1;
    nl = alt.includes("\r\n") ? "\r\n" : "\n";
  }
  const neu = JSON.stringify(obj, null, ind).replace(/\n/g, nl) + nl;
  if (!fs.existsSync(p) || fs.readFileSync(p, "utf8") !== neu) {
    fs.writeFileSync(p, neu);
    return true;
  }
  return false;
}

async function rpc(env, fn, args) {
  const r = await fetch(`${env.NEXT_PUBLIC_SUPABASE_URL}/rest/v1/rpc/${fn}`, {
    method: "POST",
    headers: { apikey: env.SUPABASE_SECRET_KEY, Authorization: `Bearer ${env.SUPABASE_SECRET_KEY}`, "Content-Type": "application/json" },
    body: JSON.stringify(args),
  });
  if (!r.ok) throw new Error(`${fn}: HTTP ${r.status} ${(await r.text()).slice(0, 200)}`);
  return r.json();
}

export async function texteSync({ importieren = false } = {}) {
  const env = envLokal(WEB);
  if (!env.NEXT_PUBLIC_SUPABASE_URL || !env.SUPABASE_SECRET_KEY?.startsWith("sb_secret_")) {
    console.warn("texte: nema NEXT_PUBLIC_SUPABASE_URL / SUPABASE_SECRET_KEY u web/.env.local – tekstovi iz postojećih datoteka (zrcalo)");
    return false;
  }
  try {
    if (importieren) {
      // de-DE najprije (ostali jezici uzimaju samo ključeve koje izvor ima)
      for (const bereich of ["spiel", "admin"]) {
        const fs_ = dateien(ORDNER[bereich]).sort((a, b) => (a === "de-DE.json" ? -1 : b === "de-DE.json" ? 1 : a.localeCompare(b)));
        let n = 0;
        for (const f of fs_) {
          const { _basis, ...texte } = lesen(path.join(ORDNER[bereich], f));
          const code = f.slice(0, -5);
          const basis = typeof _basis === "string" ? _basis : ["de-AT", "de-CH"].includes(code) ? "de-DE" : null;
          n += await rpc(env, "ui_texte_import", { p_bereich: bereich, p_sprache: code, p_basis: basis, p_texte: texte });
        }
        console.log(`texte: prvo punjenje ${bereich} – ${fs_.length} jezika, ${n} tekstova upisano`);
      }
    }
    // 1. novi ključevi iz koda → baza
    const master = {};
    for (const bereich of ["spiel", "admin"]) {
      master[bereich] = lesen(path.join(ORDNER[bereich], "de-DE.json"));
      const r = await rpc(env, "ui_texte_sync", { p_bereich: bereich, p_master: master[bereich] });
      if (r.neu || r.inaktiv || r.wieder) console.log(`texte: ${bereich} – novih ključeva ${r.neu}, neaktivnih ${r.inaktiv}, ponovno aktivnih ${r.wieder}`);
      // 65-00b: za NOVE ključeve i prijevodi koje je razvoj upisao u datoteke ostalih jezika (postojeće se ne dira)
      const neuKeys = new Set(r.neu_keys ?? []);
      if (neuKeys.size)
        for (const f of dateien(ORDNER[bereich]).filter((x) => x !== "de-DE.json")) {
          const { _basis, ...texte } = lesen(path.join(ORDNER[bereich], f));
          const nur = Object.fromEntries(Object.entries(texte).filter(([k]) => neuKeys.has(k)));
          if (Object.keys(nur).length)
            await rpc(env, "ui_texte_import", { p_bereich: bereich, p_sprache: f.slice(0, -5), p_basis: typeof _basis === "string" ? _basis : null, p_texte: nur });
        }
    }
    // 2. baza → datoteke (zrcalo)
    const ex = await rpc(env, "ui_texte_export", {});
    if (!ex?.spiel?.["de-DE"]) throw new Error("baza nema njemački izvor – pokreni najprije `npm run supabase:texte`");
    let geaendert = 0;
    for (const bereich of ["spiel", "admin"]) {
      const reihenfolge = Object.keys(ex[bereich]["de-DE"] ?? {});
      const pos = Object.fromEntries(Object.keys(master[bereich]).map((k, i) => [k, i]));
      reihenfolge.sort((a, b) => (pos[a] ?? 1e9) - (pos[b] ?? 1e9) || a.localeCompare(b));
      for (const s of ex.sprachen.filter((x) => x[bereich] || ex[bereich][x.code])) {
        const texte = ex[bereich][s.code] ?? {};
        const obj = s.basis ? { _basis: s.basis } : {};
        for (const k of reihenfolge) if (k in texte) obj[k] = texte[k];
        if (schreiben(path.join(ORDNER[bereich], `${s.code}.json`), obj)) geaendert++;
      }
    }
    // 66-01: jezici u izborniku (kvačica u Übersetzung › Jezici u igri) → data/ui-sprachen-menue.json (build igre i Worker)
    if (ex.sprachen.some((s) => "im_menue" in s)) {
      const menue = ex.sprachen.filter((s) => s.spiel && s.im_menue).map((s) => s.code);
      schreiben(MENUE, menue.includes("de-DE") ? menue : ["de-DE", ...menue]);
    }
    console.log(`texte: datoteke iz baze (${ex.sprachen.length} jezika${geaendert ? `, promijenjeno ${geaendert}` : ", bez promjena"})`);
    return true;
  } catch (e) {
    console.warn(`texte: baza ne odgovara (${e.message}) – tekstovi iz postojećih datoteka (zrcalo)`);
    return false;
  }
}

// izravno pokretanje: node scripts/texte-sync.mjs [--import]
if (process.argv[1] && path.resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  const ok = await texteSync({ importieren: process.argv.includes("--import") });
  if (!ok && process.argv.includes("--import")) process.exit(1);
}
