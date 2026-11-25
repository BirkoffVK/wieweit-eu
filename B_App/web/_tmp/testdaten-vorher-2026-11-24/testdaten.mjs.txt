// Testni podaci za dev projekt (odluka Kresimira 19. 11. 2026): povijest od ~10 dana s do 200 testnih igrača,
// da se vide statistike od 20 vožnji naviše (histogram, „Im Vergleich“, top 5, Schwerste Frage, stanice, sitemap)
// i da admin ima upise za test moderacije / LLM-pomoći. **Samo dev projekt – kod pravog puštanja se briše.**
//
// Pokretanje (Kresimir, iz B_App/web; tajni ključ iz .env.local, kao supabase:tage):
//   npm run data                                    ← svjež data/spiel-voll.json
//   npm run testdaten -- --trocken                  ← samo plan, ništa se ne šalje
//   npm run testdaten                               ← 10 zatvorenih dana do prekjučer, 15–200 igrača po danu
//   npm run testdaten -- --tage 10 --max 200        ← isto, izričito
//   npm run testdaten -- --heute 40                 ← dodatno 40 testnih vožnji danas (za „Im Vergleich“ u igri)
//   npm run testdaten -- --loeschen                 ← briše SVE testne podatke (igrači, vožnje, testni dani, upisi bez vožnji)
//
// Kako:
// - testni igrači: auth korisnici `testNNN@testdaten.wieweit.invalid` (user_metadata.testdaten = true); dio ima Heimatbahnhof
// - dani: postojeći dani iz baze ostaju (testne vožnje se samo dodaju); za datume prije Tag 1 skripta stvara testne kopije
//   dana iz plana (plan_version „testdaten“, Tag 901 …) – igra ih ne vidi, samo stranice Reisen i statistika
// - vožnja se računa ISTOM logikom kao server (web/lib → privremeno prevedeno u CommonJS): pitanja, km, polja, Endstation,
//   radar, Rückfahrt, Streckenmeister; česti odgovori češće, rijetki rjeđe (svaki igrač ima svoju „sklonost rijetkom“)
// - dio polja prazan ili s krivim upisom → okidač iz 04a stvara kandidate → admin ima posla
// - nakon svakog dana: stats_berechnen(final) – konačna rijetkost i sažetak kao nakon ponoći
// - jučer se ne dira (inače bi ponoćni/satni posao preračunao prave vožnje obitelji); danas samo uz --heute
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import crypto from "node:crypto";
import { spawnSync } from "node:child_process";
import { createRequire } from "node:module";
import { fileURLToPath } from "node:url";
import { createClient } from "@supabase/supabase-js";

const HIER = path.dirname(fileURLToPath(import.meta.url));
const WEB = path.resolve(HIER, "..");
const DOMAIN = "testdaten.wieweit.invalid";
const PLAN_VERSION = "testdaten";

// ---------- argumenti ----------
const argv = process.argv.slice(2);
const arg = (n, d) => {
  const i = argv.indexOf(`--${n}`);
  return i >= 0 && argv[i + 1] && !argv[i + 1].startsWith("--") ? Number(argv[i + 1]) : d;
};
const TROCKEN = argv.includes("--trocken");
const LOESCHEN = argv.includes("--loeschen");
const TAGE = Math.max(1, Math.min(30, arg("tage", 10)));
const MAX = Math.max(20, Math.min(500, arg("max", 200)));
const MIN = Math.max(1, Math.min(MAX, arg("min", 15)));
const HEUTE_N = Math.max(0, Math.min(500, arg("heute", 0)));

// ---------- okruženje ----------
function envLaden() {
  const p = path.join(WEB, ".env.local");
  const env = {};
  if (fs.existsSync(p))
    for (const z of fs.readFileSync(p, "utf8").split(/\r?\n/)) {
      const m = z.match(/^\s*([A-Z0-9_]+)\s*=\s*(.*?)\s*$/);
      if (m) env[m[1]] = m[2].replace(/^["']|["']$/g, "");
    }
  return { ...env, ...process.env };
}
const env = envLaden();
const URL_ = env.NEXT_PUBLIC_SUPABASE_URL;
const KEY = env.SUPABASE_SECRET_KEY;
if (!TROCKEN) {
  if (!URL_ || !KEY) throw new Error("u .env.local nedostaje NEXT_PUBLIC_SUPABASE_URL ili SUPABASE_SECRET_KEY");
  if (!KEY.startsWith("sb_secret_")) throw new Error("SUPABASE_SECRET_KEY mora počinjati sa sb_secret_");
}
const sb = TROCKEN ? null : createClient(URL_, KEY, { auth: { persistSession: false, autoRefreshToken: false } });

// ---------- datumi (Europe/Berlin) ----------
const heute = () => new Intl.DateTimeFormat("sv-SE", { timeZone: "Europe/Berlin" }).format(new Date());
const plusTage = (iso, n) => {
  const d = new Date(`${iso}T12:00:00Z`);
  d.setUTCDate(d.getUTCDate() + n);
  return d.toISOString().slice(0, 10);
};
// lokalno vrijeme Berlin → ISO (dovoljno točno za test: CET/CEST po mjesecu)
const berlinIso = (iso, minuten) => {
  const m = Number(iso.slice(5, 7));
  const off = m >= 4 && m <= 10 ? 2 : 1;
  return new Date(Date.parse(`${iso}T00:00:00Z`) + (minuten - off * 60) * 60000).toISOString();
};

const berlinMinuten = () => {
  const [h, m] = new Intl.DateTimeFormat("en-GB", { timeZone: "Europe/Berlin", hour: "2-digit", minute: "2-digit", hourCycle: "h23" })
    .format(new Date())
    .split(":")
    .map(Number);
  return h * 60 + m;
};

// ---------- logika igre (web/lib → CommonJS u privremenoj mapi) ----------
function libLaden() {
  const out = path.join(os.tmpdir(), "wieweit-testdaten-lib");
  const tsc = path.join(WEB, "node_modules", "typescript", "bin", "tsc");
  const r = spawnSync(
    process.execPath,
    [tsc, ...["typen", "erkennen", "netz", "felder", "fahrt"].map((f) => path.join(WEB, "lib", `${f}.ts`)),
      "--module", "commonjs", "--target", "es2022", "--moduleResolution", "node", "--skipLibCheck", "--esModuleInterop",
      "--rootDir", path.join(WEB, "lib"), "--outDir", out],
    { encoding: "utf8" }
  );
  if (r.status !== 0) throw new Error(`prevođenje web/lib nije uspjelo:\n${r.stdout}\n${r.stderr}`);
  const req = createRequire(path.join(out, "x.js"));
  return { fahrt: req("./fahrt.js"), felder: req("./felder.js"), erkennen: req("./erkennen.js") };
}

// ---------- slučajnost (ponovljiva po danu) ----------
function zufall(seed) {
  let s = seed >>> 0 || 1;
  return () => ((s = (s * 1664525 + 1013904223) >>> 0) / 4294967296);
}
const hashZahl = (t) => parseInt(crypto.createHash("sha256").update(t).digest("hex").slice(0, 8), 16);
const pick = (rnd, xs) => xs[Math.floor(rnd() * xs.length)];
function gewichtet(rnd, gew) {
  const sum = gew.reduce((a, b) => a + b, 0);
  let x = rnd() * sum;
  for (let i = 0; i < gew.length; i++) if ((x -= gew[i]) <= 0) return i;
  return gew.length - 1;
}

// ---------- testni igrači ----------
async function testNutzerAlle() {
  const alle = [];
  for (let page = 1; page < 50; page++) {
    const { data, error } = await sb.auth.admin.listUsers({ page, perPage: 1000 });
    if (error) throw new Error(error.message);
    alle.push(...data.users.filter((u) => (u.email ?? "").endsWith(`@${DOMAIN}`)));
    if (data.users.length < 1000) break;
  }
  return alle;
}

async function nutzerAnlegen(n) {
  const vorhanden = new Map((await testNutzerAlle()).map((u) => [u.email, u.id]));
  const ids = [];
  for (let i = 1; i <= n; i++) {
    const email = `test${String(i).padStart(3, "0")}@${DOMAIN}`;
    let id = vorhanden.get(email);
    if (!id) {
      const { data, error } = await sb.auth.admin.createUser({ email, email_confirm: true, user_metadata: { testdaten: true } });
      if (error) throw new Error(`${email}: ${error.message}`);
      id = data.user.id;
    }
    ids.push(id);
    if (i % 50 === 0) console.log(`  igrači: ${i}/${n}`);
  }
  return ids;
}

// ---------- brisanje ----------
async function loeschen() {
  const nutzer = await testNutzerAlle();
  console.log(`testdaten: brišem ${nutzer.length} testnih igrača (s njima i njihove vožnje i upise) …`);
  // dani na kojima su testni igrači vozili (za ponovni izračun statistike pravih dana)
  const tageIds = new Set();
  for (let i = 0; i < nutzer.length; i += 100) {
    const { data } = await sb.from("journeys").select("daily_offer_id").in("owner_id", nutzer.slice(i, i + 100).map((u) => u.id));
    for (const j of data ?? []) tageIds.add(j.daily_offer_id);
  }
  for (const [k, u] of nutzer.entries()) {
    const { error } = await sb.auth.admin.deleteUser(u.id);
    if (error) throw new Error(`${u.email}: ${error.message}`);
    if ((k + 1) % 50 === 0) console.log(`  obrisano ${k + 1}/${nutzer.length}`);
  }
  // upisi za pregled koji su nakon brisanja ostali bez ijednog upisa (bili su samo testni)
  if (tageIds.size) {
    const { data: rev } = await sb.from("answer_reviews").select("id").in("daily_offer_id", [...tageIds]);
    const ids = (rev ?? []).map((r) => r.id);
    const mitUpisom = new Set();
    for (let i = 0; i < ids.length; i += 200) {
      const { data } = await sb.from("answer_entries").select("review_id").in("review_id", ids.slice(i, i + 200));
      for (const e of data ?? []) mitUpisom.add(e.review_id);
    }
    const leer = ids.filter((id) => !mitUpisom.has(id));
    for (let i = 0; i < leer.length; i += 200) await sb.from("answer_reviews").delete().in("id", leer.slice(i, i + 200));
    console.log(`  upisa za pregled bez vožnji obrisano: ${leer.length}`);
  }
  // testni dani (kopije iz plana)
  const { data: testTage, error } = await sb.from("daily_offers").select("id, game_date").eq("plan_version", PLAN_VERSION);
  if (error) throw new Error(error.message);
  for (const t of testTage ?? []) {
    const { error: e2 } = await sb.from("daily_offers").delete().eq("id", t.id);
    if (e2) throw new Error(`${t.game_date}: ${e2.message}`);
    tageIds.delete(t.id);
  }
  console.log(`  testnih dana obrisano: ${(testTage ?? []).length}`);
  // pravi dani: statistika ponovno samo iz pravih vožnji
  for (const id of tageIds) await sb.rpc("stats_berechnen", { p_offer: id, p_min: 50, p_k: 100, p_final: true });
  console.log(`testdaten: gotovo – statistika ponovno izračunata za ${tageIds.size} pravih dana.`);
}

// ---------- jedna simulirana vožnja ----------
function simuliere(L, ctx, rnd, nutzer, tag, datum) {
  const { fahrt, felder, erkennen } = L;
  const { NETZ, FM, R, alleNamen } = ctx;
  const st = tag.stationen;
  const von = pick(rnd, st);
  const nach = pick(rnd, st.filter((x) => x !== von));
  const pfad = fahrt.hinPfad(NETZ, tag, von, nach);
  const faktor = pfad[pfad.length - 1].km / R.ziel_km;
  const fragen = fahrt.hinFragen(tag, pfad, tag.routenfragen);
  const folge = felder.feldFolge(NETZ, pfad);
  // 07:00–21:00; danas najkasnije do prije pola sata
  const jetzt = datum === heute() ? berlinMinuten() - 30 : 21 * 60;
  let uhr = 7 * 60 + Math.floor(rnd() * Math.max(10, jetzt - 7 * 60));
  const start = berlinIso(datum, uhr);

  const beantworten = (liste, fak, richtung) =>
    liste.map((f, k) => {
      const zeit = () => berlinIso(datum, (uhr += 0.4));
      const versuche = [];
      // krivi upisi iz malog skupa po pitanju (više igrača upiše isto – kao u stvarnosti, jedna odluka rješava sve)
      const falsch = () => {
        const pool = ctx.falschPool(f.id);
        const t = pool[Math.floor(Math.pow(rnd(), 1.8) * pool.length)];
        return { text: t, grund: "nicht auf der Liste", norm: erkennen.normalisieren(t), zeit: zeit() };
      };
      const leer = rnd() < 0.07;
      if (leer) {
        if (rnd() < 0.4) versuche.push(falsch());
        if (rnd() < 0.15) versuche.push(falsch());
      } else if (rnd() < 0.06) versuche.push(falsch());
      let idx = null;
      if (!leer && f.antworten?.length) {
        const gew = f.antworten.map((a) => Math.exp(-nutzer.a * (a?.s ?? 0.5)) + (a?.j ? 0.004 : 0));
        idx = gewichtet(rnd, gew);
      }
      const a = idx == null ? null : f.antworten[idx];
      const { fahrzeug, km } = fahrt.kmFuer(a, R, fak);
      return {
        erg: { antwort: idx, fahrzeug, km },
        zeile: {
          direction: richtung,
          position: k + 1,
          question_id: f.id,
          raw_answer: a ? a.n : "",
          normalized: a ? erkennen.normalisieren(a.n) : "",
          canonical: a ? a.n : null,
          answer_index: idx,
          recognition: a ? "exakt" : "keine Antwort",
          vehicle: fahrzeug,
          km: Math.round(km * 100) / 100,
          attempts: versuche,
          answered_at: zeit(),
          rules_version: ctx.rulesVersion,
          confirmed: false,
        },
      };
    });

  const hin = beantworten(fragen, faktor, "hin");
  const hinEnde = fahrt.hinEndeBerechnen(fahrt.summe(hin.map((x) => x.erg)), { netz: NETZ, pfad, folge, FM, R, von });
  const hinFertig = berlinIso(datum, uhr);
  let rueck = null;
  let rueckEnde = null;
  let rueckStart = null;
  // Rückfahrt: 4 h kasnije (poslije 19:30 → 1 h), start do 23:30
  const warten = uhr > 19.5 * 60 ? 60 : 4 * 60;
  if (rnd() < nutzer.rueck && uhr + warten <= 23.5 * 60) {
    const rPfad = fahrt.rueckPfadAus(NETZ, pfad, von, hinEnde);
    if (rPfad) {
      uhr += warten + Math.floor(rnd() * 60);
      if (uhr > 23.5 * 60) uhr = 23.5 * 60 - 5;
      rueckStart = berlinIso(datum, uhr);
      const rFak = rPfad[rPfad.length - 1].km / R.ziel_km;
      const rFragen = fahrt.rueckFragen(tag, rPfad, pfad, tag.routenfragen);
      const rFolge = felder.feldFolge(NETZ, rPfad);
      const hinSet = fahrt.hinSetAus(hinEnde, von);
      rueck = beantworten(rFragen, rFak, "rueck");
      rueckEnde = fahrt.rueckEndeBerechnen(fahrt.summe(rueck.map((x) => x.erg)), { netz: NETZ, rPfad, rFolge, FM, R, von, hinEnde, hinSet });
    }
  }
  const id = crypto.randomUUID();
  return {
    journey: {
      id,
      owner_id: nutzer.id,
      origin: von,
      destination: nach,
      status: rueckEnde ? "completed" : "hin_completed",
      hin_started_at: start,
      hin_completed_at: hinFertig,
      rueck_started_at: rueckStart,
      rueck_completed_at: rueckEnde ? berlinIso(datum, uhr) : null,
      calc_version: fahrt.RECHEN_VERSION,
      hin_result: hinEnde,
      rueck_result: rueckEnde,
      hin_request_id: crypto.randomUUID(),
      rueck_request_id: rueckEnde ? crypto.randomUUID() : null,
    },
    zeilen: [...hin, ...(rueck ?? [])].map((x) => ({ ...x.zeile, journey_id: id })),
  };
}

// ---------- glavni tok ----------
async function main() {
  if (LOESCHEN) return loeschen();

  const D = JSON.parse(fs.readFileSync(path.join(WEB, "data", "spiel-voll.json"), "utf8"));
  const L = libLaden();
  const ctx = {
    NETZ: D.netz,
    FM: L.felder.feldMap(D.felder),
    R: D.regeln,
    rulesVersion: crypto.createHash("sha256").update(JSON.stringify(D.regeln)).digest("hex").slice(0, 12),
    alleNamen: [...new Set(D.tage.flatMap((t) => [...t.hin, ...t.rueck]).flatMap((f) => f.antworten.map((a) => a.n)))],
  };
  // po pitanju 6 stalnih „krivih“ odgovora (odgovori iz drugih pitanja), ponovljivo po ID-u pitanja
  const pools = new Map();
  ctx.falschPool = (qid) => {
    if (!pools.has(qid)) {
      const r = zufall(hashZahl(qid));
      pools.set(qid, Array.from({ length: 6 }, () => ctx.alleNamen[Math.floor(r() * ctx.alleNamen.length)]));
    }
    return pools.get(qid);
  };

  // dani: TAGE zatvorenih dana do prekjučer (+ danas uz --heute)
  const bis = plusTage(heute(), -2);
  const datumi = Array.from({ length: TAGE }, (_, i) => plusTage(bis, i - TAGE + 1));
  const muster = [0.08, 0.3, 0.6, 1, 0.45, 0.9, 0.2, 0.75, 1, 0.55];
  const anzahl = datumi.map((_, i) => Math.max(MIN, Math.round(MAX * muster[i % muster.length])));
  anzahl[0] = MIN; // barem jedan dan ispod praga (zu wenig Fahrten)
  const plan = datumi.map((d, i) => ({ datum: d, spieler: anzahl[i] }));
  if (HEUTE_N) plan.push({ datum: heute(), spieler: HEUTE_N });

  console.log(`testdaten: ${plan.length} dana, do ${MAX} igrača (${plan.map((p) => `${p.datum.slice(5)}:${p.spieler}`).join(", ")})`);
  if (TROCKEN) {
    // probni izračun jednog dana bez slanja
    const t = D.tage[0];
    const tag = { ...t, routenfragen: Object.fromEntries([...new Set(Object.values(t.routenfrage.je_ort).flat())].map((c) => [c, D.routenfragen[c]]).filter(([, f]) => f)) };
    const rnd = zufall(1);
    const v = Array.from({ length: 50 }, (_, i) => simuliere(L, ctx, rnd, { id: `t${i}`, a: 1.5 + rnd() * 4.5, rueck: 0.6 }, tag, bis));
    const pz = v.map((x) => x.journey.hin_result.proz).sort((a, b) => a - b);
    console.log(
      `probno (50 vožnji, Tag 1): Hin % min ${pz[0].toFixed(1)} · medijan ${pz[25].toFixed(1)} · max ${pz[49].toFixed(1)} · radar ${
        v.filter((x) => x.journey.hin_result.radar).length
      } · Rück ${v.filter((x) => x.journey.rueck_result).length} · kandidata ${v.flatMap((x) => x.zeilen).filter((z) => !z.canonical && z.attempts.length).length}`
    );
    console.log("testdaten: --trocken, ništa nije poslano");
    return;
  }

  // igrači i njihove osobine (ponovljivo)
  const ids = await nutzerAnlegen(MAX);
  const rndN = zufall(4711);
  const nutzer = ids.map((id) => ({ id, a: 1.5 + rndN() * 4.5, rueck: 0.4 + rndN() * 0.4, heimat: rndN() < 0.3 ? pick(rndN, D.netz.orte).id : null }));
  for (const n of nutzer.filter((x) => x.heimat)) await sb.from("profiles").update({ heimat_station: n.heimat }).eq("id", n.id);
  console.log(`  Heimatbahnhof postavljen za ${nutzer.filter((x) => x.heimat).length} igrača`);

  let testTagNr = 0;
  for (const [pi, p] of plan.entries()) {
    // dan iz baze ili testna kopija iz plana
    let { data: off, error } = await sb.from("daily_offers").select("id, plan_version, daily_offer_content(full_day)").eq("country", "de").eq("game_date", p.datum).maybeSingle();
    if (error) throw new Error(error.message);
    let tag;
    if (off) {
      const c = Array.isArray(off.daily_offer_content) ? off.daily_offer_content[0] : off.daily_offer_content;
      tag = c?.full_day;
      if (!tag) throw new Error(`${p.datum}: nema sadržaja dana`);
    } else {
      testTagNr++;
      const t = D.tage[(D.tage.length - TAGE + pi + D.tage.length) % D.tage.length];
      const codes = [...new Set(Object.values(t.routenfrage.je_ort).flat())].sort();
      tag = { ...t, routenfragen: Object.fromEntries(codes.map((c) => [c, D.routenfragen[c]]).filter(([, f]) => f)) };
      const ohne = (f) => {
        const { antworten, ...rest } = f;
        return { ...rest, anzahl_antworten: antworten.length };
      };
      const oeffentlich = { ...tag, hin: tag.hin.map(ohne), rueck: tag.rueck.map(ohne), routenfragen: Object.fromEntries(Object.entries(tag.routenfragen).map(([c, f]) => [c, ohne(f)])) };
      const { data: newId, error: e2 } = await sb.rpc("upsert_day", {
        p: {
          country: "de",
          game_date: p.datum,
          day_no: 900 + testTagNr,
          stations: tag.stationen,
          plan_version: PLAN_VERSION,
          rules_version: ctx.rulesVersion,
          status: "published",
          public_day: oeffentlich,
          full_day: tag,
        },
      });
      if (e2) throw new Error(`${p.datum}: ${e2.message}`);
      off = { id: newId, plan_version: PLAN_VERSION };
    }
    // igrači ovog dana: nasumičan podskup bez onih koji su taj dan već vozili
    const { data: vec } = await sb.from("journeys").select("owner_id").eq("daily_offer_id", off.id);
    const zauzeto = new Set((vec ?? []).map((j) => j.owner_id));
    const rnd = zufall(hashZahl(p.datum));
    const kandidaten = nutzer.filter((n) => !zauzeto.has(n.id)).sort(() => rnd() - 0.5).slice(0, p.spieler);
    const voznje = kandidaten.map((n) => simuliere(L, ctx, rnd, n, tag, p.datum));
    const js = voznje.map((v) => ({ ...v.journey, daily_offer_id: off.id }));
    for (let i = 0; i < js.length; i += 200) {
      const { error: e3 } = await sb.from("journeys").insert(js.slice(i, i + 200));
      if (e3) throw new Error(`${p.datum} journeys: ${e3.message}`);
    }
    const zs = voznje.flatMap((v) => v.zeilen);
    for (let i = 0; i < zs.length; i += 1000) {
      const { error: e4 } = await sb.from("journey_answers").insert(zs.slice(i, i + 1000));
      if (e4) throw new Error(`${p.datum} answers: ${e4.message}`);
    }
    if (p.datum < heute()) {
      const { error: e5 } = await sb.rpc("stats_berechnen", { p_offer: off.id, p_min: ctx.R.seltenheit_min_fahrten ?? 50, p_k: ctx.R.seltenheit_k ?? 100, p_final: true });
      if (e5) throw new Error(`${p.datum} stats: ${e5.message}`);
    }
    console.log(`  ${p.datum}${off.plan_version === PLAN_VERSION ? " (testna kopija)" : ""}: ${js.length} vožnji, ${zs.length} odgovora`);
  }
  console.log("testdaten: gotovo. Brisanje: npm run testdaten -- --loeschen");
}

main().catch((e) => {
  console.error(e instanceof Error ? e.message : e);
  process.exit(1);
});
