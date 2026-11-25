// Učitava dane iz data/spiele/<igra>.json u Supabase (Sprint 02a, 10b): javni dio (bez odgovora) u daily_offers,
// puni dan s odgovorima u daily_offer_content (čita samo server).
//
// Pokretanje (Kresimir, iz B_App/web):
//   npm run data                         ← najprije svježi podaci (data/spiele/*.json – sve igre)
//   npm run supabase:tage -- --trocken   ← samo pregled, ništa se ne šalje (piše data/supabase-tage.json)
//   npm run supabase:tage                ← šalje dane od danas nadalje
//   npm run supabase:tage -- --alle      ← i prošle dane (dan sa službenim vožnjama baza ne mijenja)
//   npm run supabase:tage -- --entwurf   ← status draft (nije vidljiv igračima)
//   npm run supabase:tage -- --spiel de  ← izdanje igre (Sprint 10a, spiele.id; zadano "de"; Regio: de-regio-<ime> ili nord)
//   npm run supabase:tage -- --spiel nord --test  ← Regio i s testnim danima (posuđena opća pitanja, plan:regio --opce)
//
// Objava (odluka Kresimira 20. 11. 2026): za svaki uspješno poslan dan (status published, bez --test) pitanja iz
// Kataloga dobivaju u YAML-u `veroeffentlicht` (datum, igra, dan) i `freigabe: false` – scripts/objava.mjs.
// Promjene u content/katalog… treba commitati (git: Kresimir). --trocken samo ispiše koliko bi se upisalo.
//
// Potrebno u .env.local (ne ide u git): NEXT_PUBLIC_SUPABASE_URL i SUPABASE_SECRET_KEY (sb_secret_…).
// Tajni ključ nikad ne smije imati prefiks NEXT_PUBLIC_ (tada bi završio u pregledniku).
import fs from "node:fs";
import path from "node:path";
import crypto from "node:crypto";
import { fileURLToPath } from "node:url";
import { spielId } from "./spiele.mjs";
import { objavaUpisati } from "./objava.mjs";

const HIER = path.dirname(fileURLToPath(import.meta.url));
const WEB = path.resolve(HIER, "..");

const heute = () => new Intl.DateTimeFormat("sv-SE", { timeZone: "Europe/Berlin" }).format(new Date());

const args = new Set(process.argv.slice(2));
const TROCKEN = args.has("--trocken");
const ALLE = args.has("--alle");
const STATUS = args.has("--entwurf") ? "draft" : "published";
const TEST = args.has("--test");
// Sprint 10a: izdanje igre = daily_offers.country (mora postojati u public.spiele); 10b: iz content/spiele.yaml
const SPIEL = spielId(path.resolve(WEB, "../content"), {});

function envLaden() {
  const p = path.join(WEB, ".env.local");
  const env = {};
  if (fs.existsSync(p)) {
    for (const z of fs.readFileSync(p, "utf8").split(/\r?\n/)) {
      const m = z.match(/^\s*([A-Z0-9_]+)\s*=\s*(.*?)\s*$/);
      if (m) env[m[1]] = m[2].replace(/^["']|["']$/g, "");
    }
  }
  return { ...env, ...process.env };
}

const hash = (o) => crypto.createHash("sha256").update(JSON.stringify(o)).digest("hex").slice(0, 12);

// pitanje bez popisa odgovora (za preglednik): ostaje samo broj odgovora
const ohneAntworten = (f) => {
  const { antworten, ...rest } = f;
  return { ...rest, anzahl_antworten: antworten.length };
};

const spielPfad = path.join(WEB, "data", "spiele", `${SPIEL}.json`);
if (!fs.existsSync(spielPfad)) throw new Error(`nema data/spiele/${SPIEL}.json – najprije 'npm run data'`);
const D = JSON.parse(fs.readFileSync(spielPfad, "utf8"));
const rulesVersion = hash(D.regeln);
// Tag 1 = start igre (isto kao Spiel.tsx i lib/server.ts)
const [SJ, SM, SD] = (D.spiel?.start ?? "2026-11-16").split("-").map(Number);
const START = Date.UTC(SJ, SM - 1, SD);
const datumFuerTag = (n) => new Date(START + (n - 1) * 86400000).toISOString().slice(0, 10);
const testTage = D.tage.filter((t) => t.test_opce).length;
if (testTage && !TEST)
  throw new Error(`${SPIEL}: ${testTage} testnih dana s posuđenim općim pitanjima (plan:regio --opce) – ne šaljem; za probu: --test`);

const danas = heute();
const tage = D.tage
  .map((t) => {
    // lokalna pitanja koja se toga dana mogu pojaviti (po šifri)
    const codes = [...new Set(Object.values(t.routenfrage?.je_ort ?? {}).flat())].sort();
    const routenfragen = Object.fromEntries(codes.map((c) => [c, D.routenfragen[c]]).filter(([, f]) => f));
    const full = { ...t, routenfragen };
    const oeffentlich = {
      ...t,
      hin: t.hin.map(ohneAntworten),
      rueck: t.rueck.map(ohneAntworten),
      routenfragen: Object.fromEntries(Object.entries(routenfragen).map(([c, f]) => [c, ohneAntworten(f)])),
    };
    return {
      country: SPIEL,
      game_date: datumFuerTag(t.tag),
      day_no: t.tag,
      stations: t.stationen,
      plan_version: hash(full),
      rules_version: rulesVersion,
      status: STATUS,
      public_day: oeffentlich,
      full_day: full,
      _katalog: [...t.hin, ...t.rueck].map((f) => f.id).filter((id) => String(id).startsWith("kat_")),
    };
  })
  .filter((p) => ALLE || p.game_date >= danas);

const CONTENT = path.resolve(WEB, "../content");
const OBJAVA = STATUS === "published" && !TEST;
const objavaEintraege = (liste) => liste.flatMap((p) => p._katalog.map((id) => ({ id, datum: p.game_date, tag: p.day_no })));

// kontrola: u javnom dijelu ne smije ostati nijedan odgovor
for (const p of tage) {
  const s = JSON.stringify(p.public_day);
  if (s.includes('"antworten"')) throw new Error(`Tag ${p.day_no}: public_day sadrži odgovore`);
}

const kb = (o) => `${Math.round(JSON.stringify(o).length / 1024)} KB`;
if (!tage.length) {
  console.log(`supabase:tage: nema dana od ${danas} (u planu ${D.tage.length} dana; --alle za prošle)`);
  process.exit(0);
}
console.log(`supabase:tage: ${tage.length} dana (${tage[0].game_date} … ${tage[tage.length - 1].game_date}), status ${STATUS}, pravila ${rulesVersion}`);

if (TROCKEN) {
  const pregled = tage.map((p) => ({
    tag: p.day_no,
    datum: p.game_date,
    stanice: p.stations.join(" · "),
    plan_version: p.plan_version,
    javno: kb(p.public_day),
    puno: kb(p.full_day),
  }));
  fs.writeFileSync(path.join(WEB, "data", "supabase-tage.json"), JSON.stringify(pregled, null, 2));
  console.table(pregled);
  if (OBJAVA) {
    const o = await objavaUpisati(CONTENT, SPIEL, objavaEintraege(tage), { trocken: true });
    console.log(`supabase:tage: objava bi se upisala za ${o.geschrieben} pitanja Kataloga (${o.neu} novih unosa)${o.fehlt.length ? ` · nema datoteke: ${o.fehlt.join(", ")}` : ""}`);
  }
  console.log("supabase:tage: --trocken, ništa nije poslano (pregled: data/supabase-tage.json)");
  process.exit(0);
}

const env = envLaden();
const URL_ = env.NEXT_PUBLIC_SUPABASE_URL;
const KEY = env.SUPABASE_SECRET_KEY;
if (!URL_ || !KEY) throw new Error("u .env.local nedostaje NEXT_PUBLIC_SUPABASE_URL ili SUPABASE_SECRET_KEY");
if (!KEY.startsWith("sb_secret_")) throw new Error("SUPABASE_SECRET_KEY mora počinjati sa sb_secret_");

let greske = 0;
const poslano = [];
for (const { _katalog, ...p } of tage) {
  const res = await fetch(`${URL_}/rest/v1/rpc/upsert_day`, {
    method: "POST",
    headers: { apikey: KEY, "Content-Type": "application/json" },
    body: JSON.stringify({ p }),
  });
  if (res.ok) {
    poslano.push({ ...p, _katalog });
    console.log(`  Tag ${p.day_no} (${p.game_date}) ✓ id ${await res.text()}`);
  } else {
    greske++;
    console.log(`  Tag ${p.day_no} (${p.game_date}) ✗ ${res.status} ${await res.text()}`);
  }
}
if (OBJAVA && poslano.length) {
  const o = await objavaUpisati(CONTENT, SPIEL, objavaEintraege(poslano));
  if (o.geschrieben) console.log(`supabase:tage: objava upisana u ${o.geschrieben} pitanja Kataloga (${o.neu} novih unosa) – commitati content/katalog…`);
  if (o.fehlt.length) console.log(`supabase:tage: pozor – nema datoteke za ${o.fehlt.join(", ")}`);
}
if (greske) {
  console.log(`supabase:tage: ${greske} greš${greske === 1 ? "ka" : "ke"}`);
  process.exit(1);
}
console.log("supabase:tage: gotovo");
