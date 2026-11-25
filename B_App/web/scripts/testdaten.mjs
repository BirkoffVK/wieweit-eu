// Testni podaci za dev projekt. **Samo dev projekt – prije pravog puštanja se briše (--loeschen).**
// Odluke Kresimira 19. 11. 2026 (prva verzija) i 24. 11. 2026 (ova verzija):
// - oko 100 registriranih i 200 gostiju, vožnje od 1. 10. 2026 do danas, u svim ligama (Bundesliga + Regio)
// - broj vožnji raste od ~60 do ~250 dnevno (vikendom više, prvi dan ispod praga za statistiku)
// - za dane bez plana u bazi skripta stvara testne kopije dana iz plana lige (plan_version „testdaten“)
// - Regio liga se vozi samo na dan kad je otvorena (kolodvor trokuta Bundeslige u njezinoj regiji, odluka 24. 11.)
//   i samo uz Konto (registrirani igrači)
// - krivi upisi → kandidati za provjeru (admin), Spitznamen, Heimatbahnhof, Online-Status
// - Freundesligen (~20) i dueli (~600 završenih); s --ich <e-mail> tvoj račun ulazi u 4 lige i dobiva 3 izazova
// - dopuna 24. 11. (Kresimir: „testni podaci za mene“): s --ich i TVOJ račun dobiva vožnje od 1. 10. (Bundesliga skoro
//   svaki dan, Regio na otvorene dane; tvoji pravi dani i danas se ne diraju) i ~25 završenih duela; vožnje su označene
//   (hin_result.testdaten) i --loeschen ih briše
// - testna pitanja za duel u svih 24 tema (30 po temi, tekst „Testfrage …“, odgovori A–D, jedan točan; paket „testdaten“)
// - Bahnpunkte i Erfolge: na kraju jednom po igraču (okidači napretka su za vrijeme uvoza isključeni)
//
// Prije prvog pokretanja (jednom): SQL Editor dev projekta → supabase/testdaten/testdaten_hilfe.sql → Run.
//
// Pokretanje (Kresimir, iz B_App/web; tajni ključ iz .env.local, kao supabase:tage):
//   npm run data                                         ← svježi data/spiele/*.json
//   npm run testdaten -- --trocken                       ← samo plan i probni izračun, ništa se ne šalje
//   npm run testdaten -- --ich tvoja@adresa.de           ← sve: igrači, vožnje od 1. 10., lige, dueli, tvoj račun u ligama
//   npm run testdaten -- --von 2026-10-01 --registriert 100 --gaeste 200 --min 60 --max 250 --ligen 20 --duelle 600
//   npm run testdaten -- --ohne-duelle --ohne-ligen      ← samo igrači i vožnje
//   npm run testdaten -- --loeschen --ich tvoja@adresa.de ← briše SVE testne podatke (igrači, vožnje, testni dani, lige, dueli,
//                                                           testna pitanja; s --ich i tvoje testne vožnje i tvoj rang u duelu)
// Ponovno pokretanje dodaje samo ono što nedostaje (igrač koji je taj dan već vozio se preskače).
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import crypto from "node:crypto";
import { spawnSync } from "node:child_process";
import { createRequire } from "node:module";
import { fileURLToPath } from "node:url";
import { createClient } from "@supabase/supabase-js";
import { spieleLaden } from "./spiele.mjs";

const HIER = path.dirname(fileURLToPath(import.meta.url));
const WEB = path.resolve(HIER, "..");
const CONTENT = path.resolve(WEB, "../content");
const DOMAIN = "testdaten.wieweit.invalid";
const PLAN_VERSION = "testdaten";

// ---------- argumenti ----------
const argv = process.argv.slice(2);
const argS = (n, d) => {
  const i = argv.indexOf(`--${n}`);
  return i >= 0 && argv[i + 1] && !argv[i + 1].startsWith("--") ? argv[i + 1] : d;
};
const argN = (n, d) => Number(argS(n, d));
const TROCKEN = argv.includes("--trocken");
const LOESCHEN = argv.includes("--loeschen");
const VON = argS("von", "2026-10-01");
const REG = Math.max(10, Math.min(500, argN("registriert", 100)));
const GAST = Math.max(0, Math.min(1000, argN("gaeste", 200)));
const MIN = Math.max(5, argN("min", 60));
const MAX = Math.max(MIN, argN("max", 250));
const LIGEN_N = argv.includes("--ohne-ligen") ? 0 : Math.max(0, Math.min(100, argN("ligen", 20)));
const DUELLE_N = argv.includes("--ohne-duelle") ? 0 : Math.max(0, Math.min(5000, argN("duelle", 600)));
const ICH = argS("ich", null);
if (!/^\d{4}-\d{2}-\d{2}$/.test(VON)) throw new Error("--von mora biti JJJJ-MM-TT");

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
const tageZwischen = (a, b) => Math.round((Date.parse(`${b}T12:00:00Z`) - Date.parse(`${a}T12:00:00Z`)) / 86400000);
// lokalno vrijeme Berlin → ISO (dovoljno točno za test: CET/CEST po mjesecu; 1. 10.–25. 10. ljetno vrijeme)
const berlinIso = (iso, minuten) => {
  const m = Number(iso.slice(5, 7));
  const off = (m >= 4 && m <= 9) || (m === 10 && Number(iso.slice(8, 10)) < 25) ? 2 : 1;
  return new Date(Date.parse(`${iso}T00:00:00Z`) + (minuten - off * 60) * 60000).toISOString();
};
const berlinMinuten = () => {
  const [h, m] = new Intl.DateTimeFormat("en-GB", { timeZone: "Europe/Berlin", hour: "2-digit", minute: "2-digit", hourCycle: "h23" })
    .format(new Date())
    .split(":")
    .map(Number);
  return h * 60 + m;
};
const wochentag = (iso) => new Date(`${iso}T12:00:00Z`).getUTCDay(); // 0 = nedjelja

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

// ---------- slučajnost (ponovljiva) ----------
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
function mischen(rnd, xs) {
  const a = [...xs];
  for (let i = a.length - 1; i > 0; i--) {
    const j = Math.floor(rnd() * (i + 1));
    [a[i], a[j]] = [a[j], a[i]];
  }
  return a;
}
// k elemenata bez ponavljanja, s težinama
function stichprobe(rnd, xs, gew, k) {
  const pool = xs.map((x, i) => ({ x, w: gew[i] }));
  const out = [];
  while (out.length < k && pool.length) {
    const i = gewichtet(rnd, pool.map((p) => p.w));
    out.push(pool[i].x);
    pool.splice(i, 1);
  }
  return out;
}
const hash12 = (o) => crypto.createHash("sha256").update(JSON.stringify(o)).digest("hex").slice(0, 12);
const pad = (n) => String(n).padStart(3, "0");

async function inBloecken(tabelle, zeilen, n = 500) {
  for (let i = 0; i < zeilen.length; i += n) {
    const { error } = await sb.from(tabelle).insert(zeilen.slice(i, i + n));
    if (error) throw new Error(`${tabelle}: ${error.message}`);
  }
}
async function rpc(fn, args = {}) {
  const { data, error } = await sb.rpc(fn, args);
  if (error) throw new Error(`${fn}: ${error.message}`);
  return data;
}

// ---------- testni igrači ----------
async function alleNutzer() {
  const alle = [];
  for (let page = 1; page < 100; page++) {
    const { data, error } = await sb.auth.admin.listUsers({ page, perPage: 1000 });
    if (error) throw new Error(error.message);
    alle.push(...data.users);
    if (data.users.length < 1000) break;
  }
  return alle;
}
const istTest = (u) => u.user_metadata?.testdaten === true || (u.email ?? "").endsWith(`@${DOMAIN}`);
// ključ igrača: r001… registrirani, g001… gosti (stari igrači test001@… iz prve verzije → r001)
const nrVon = (u) => u.user_metadata?.nr ?? ((u.email ?? "").match(/^test(\d{3})@/) ? `r${(u.email ?? "").slice(4, 7)}` : null);

async function nutzerAnlegen() {
  const vorhanden = new Map((await alleNutzer()).filter(istTest).map((u) => [nrVon(u), u]));
  const liste = [];
  const neuGast = [];
  const soll = [
    ...Array.from({ length: REG }, (_, i) => ({ nr: `r${pad(i + 1)}`, email: `test${pad(i + 1)}@${DOMAIN}`, gast: false })),
    ...Array.from({ length: GAST }, (_, i) => ({ nr: `g${pad(i + 1)}`, email: `gast${pad(i + 1)}@${DOMAIN}`, gast: true })),
  ];
  for (const [k, s] of soll.entries()) {
    let u = vorhanden.get(s.nr);
    if (!u) {
      const { data, error } = await sb.auth.admin.createUser({ email: s.email, email_confirm: true, user_metadata: { testdaten: true, nr: s.nr } });
      if (error) throw new Error(`${s.email}: ${error.message}`);
      u = data.user;
    }
    if (s.gast && !u.is_anonymous) neuGast.push(u.id);
    liste.push({ id: u.id, nr: s.nr, gast: s.gast });
    if ((k + 1) % 50 === 0) console.log(`  igrači: ${k + 1}/${soll.length}`);
  }
  for (let i = 0; i < neuGast.length; i += 100) await rpc("testdaten_als_gast", { p_ids: neuGast.slice(i, i + 100) });
  if (neuGast.length) console.log(`  gosti označeni kao gosti (bez e-pošte): ${neuGast.length}`);
  return liste;
}

const VORNE = ["Bahn", "Zug", "Gleis", "Schienen", "Lok", "Tram", "Express", "Weichen", "Fahrplan", "Bummel", "Nacht", "Regio", "Speise", "Kurs", "Takt", "Pendel", "Strecken", "Ring", "Tunnel", "Brücken"];
const HINTEN = ["fan", "held", "fuchs", "wolf", "eule", "kenner", "profi", "maus", "pilot", "katze", "bär", "spatz", "igel", "otter", "luchs", "falke", "dachs", "biber", "möwe", "hase"];
async function profileSetzen(nutzer, D_de) {
  const rnd = zufall(9001);
  const orte = D_de.netz.orte.map((o) => o.id);
  const vergeben = new Set();
  let n = 0;
  for (const u of nutzer) {
    const p = {};
    if (rnd() < (u.gast ? 0.15 : 0.7)) {
      let name;
      do name = `${pick(rnd, VORNE)}${pick(rnd, HINTEN)}${rnd() < 0.5 ? Math.floor(rnd() * 99) + 1 : ""}`;
      while (vergeben.has(name.toLowerCase()) || name.length > 20);
      vergeben.add(name.toLowerCase());
      p.spitzname = name;
    }
    if (rnd() < 0.4) p.heimat_station = pick(rnd, orte);
    if (rnd() < 0.5) {
      p.online_zeigen = true;
      p.zuletzt_online = new Date(Date.now() - Math.floor(rnd() * 3 * 86400000)).toISOString();
    }
    if (!Object.keys(p).length) continue;
    let { error } = await sb.from("profiles").update(p).eq("id", u.id);
    if (error && p.spitzname) {
      // ime već postoji (pravi igrač) – bez imena
      delete p.spitzname;
      ({ error } = await sb.from("profiles").update(p).eq("id", u.id));
    }
    if (error) throw new Error(`profil ${u.nr}: ${error.message}`);
    n++;
  }
  console.log(`  profili: ${n} (Spitzname, Heimat, Online)`);
}

// ---------- jedna simulirana vožnja (samo Hinfahrt – od 20. 11. 2026 nema Rückfahrta) ----------
function simuliere(L, ctx, rnd, nutzer, tag, datum) {
  const { fahrt, felder, erkennen } = L;
  const { NETZ, FM, R } = ctx;
  const st = tag.stationen;
  const von = pick(rnd, st);
  const nach = pick(rnd, st.filter((x) => x !== von));
  const pfad = fahrt.hinPfad(NETZ, tag, von, nach);
  const faktor = pfad[pfad.length - 1].km / R.ziel_km;
  const fragen = fahrt.hinFragen(tag, pfad, tag.routenfragen);
  const folge = felder.feldFolge(NETZ, pfad);
  // 06:30–22:30; danas najkasnije do prije pola sata
  const bis = datum === heute() ? berlinMinuten() - 30 : 22.5 * 60;
  if (bis < 6.5 * 60 + 15) return null;
  let uhr = 6.5 * 60 + Math.floor(rnd() * Math.max(10, bis - 6.5 * 60 - 10));
  const start = berlinIso(datum, uhr);
  const zeilen = [];
  const erg = fragen.map((f, k) => {
    const zeit = () => berlinIso(datum, (uhr += 0.35 + rnd() * 0.25));
    const versuche = [];
    // krivi upisi iz malog skupa po pitanju (više igrača upiše isto – kao u stvarnosti, jedna odluka rješava sve)
    const falsch = () => {
      const pool = ctx.falschPool(f.id);
      const t = pool[Math.floor(Math.pow(rnd(), 1.8) * pool.length)];
      return { text: t, grund: "nicht auf der Liste", norm: erkennen.normalisieren(t), zeit: zeit() };
    };
    const leer = rnd() < 0.08;
    if (leer) {
      if (rnd() < 0.45) versuche.push(falsch());
      if (rnd() < 0.2) versuche.push(falsch());
    } else if (rnd() < 0.07) versuche.push(falsch());
    let idx = null;
    if (!leer && f.antworten?.length) {
      const gew = f.antworten.map((a) => Math.exp(-nutzer.a * (a?.s ?? 0.5)) + (a?.j ? 0.004 : 0));
      idx = gewichtet(rnd, gew);
    }
    const a = idx == null ? null : f.antworten[idx];
    const { fahrzeug, km } = fahrt.kmFuer(a, R, faktor);
    zeilen.push({
      direction: "hin",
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
    });
    return { antwort: idx, fahrzeug, km };
  });
  const hinEnde = fahrt.hinEndeBerechnen(fahrt.summe(erg), { netz: NETZ, pfad, folge, FM, R, von });
  const id = crypto.randomUUID();
  return {
    journey: {
      id,
      owner_id: nutzer.id,
      origin: von,
      destination: nach,
      status: "hin_completed",
      hin_started_at: start,
      hin_completed_at: berlinIso(datum, uhr),
      calc_version: fahrt.RECHEN_VERSION,
      hin_result: hinEnde,
      hin_request_id: crypto.randomUUID(),
    },
    zeilen: zeilen.map((z) => ({ ...z, journey_id: id })),
  };
}

// ---------- dan lige: iz baze ili testna kopija iz plana ----------
async function tagHolen(liga, datum, lfd) {
  const { data: off, error } = await sb
    .from("daily_offers")
    .select("id, plan_version, daily_offer_content(full_day)")
    .eq("country", liga.id)
    .eq("game_date", datum)
    .maybeSingle();
  if (error) throw new Error(error.message);
  if (off) {
    const c = Array.isArray(off.daily_offer_content) ? off.daily_offer_content[0] : off.daily_offer_content;
    if (!c?.full_day) return null;
    return { id: off.id, tag: c.full_day, kopie: off.plan_version === PLAN_VERSION };
  }
  const tag = planTag(liga, datum);
  const ohne = (f) => {
    const { antworten, ...rest } = f;
    return { ...rest, anzahl_antworten: antworten.length };
  };
  const oeffentlich = {
    ...tag,
    hin: tag.hin.map(ohne),
    rueck: (tag.rueck ?? []).map(ohne),
    routenfragen: Object.fromEntries(Object.entries(tag.routenfragen).map(([c, f]) => [c, ohne(f)])),
  };
  const newId = await rpc("upsert_day", {
    p: {
      country: liga.id,
      game_date: datum,
      // jedinstven po ligi i datumu (daily_offers_country_day_no_key); ne sudara se s planom (1…) ni sa starim kopijama (901…910)
      day_no: 900 + tageZwischen("2026-01-01", datum),
      stations: tag.stationen,
      plan_version: PLAN_VERSION,
      rules_version: liga.ctx.rulesVersion,
      status: "published",
      public_day: oeffentlich,
      full_day: tag,
    },
  });
  return { id: newId, tag, kopie: true };
}
// dan iz plana lige za datum (ciklično, i za datume prije Tag 1)
function planTag(liga, datum) {
  const T = liga.D.tage;
  const n = tageZwischen(liga.start, datum);
  const t = T[((n % T.length) + T.length) % T.length];
  const codes = [...new Set(Object.values(t.routenfrage?.je_ort ?? {}).flat())].sort();
  return { ...t, routenfragen: Object.fromEntries(codes.map((c) => [c, liga.D.routenfragen?.[c]]).filter(([, f]) => f)) };
}

// ---------- brisanje ----------
async function loeschen() {
  const nutzer = (await alleNutzer()).filter(istTest);
  const ids = nutzer.map((u) => u.id);
  console.log(`testdaten: brišem ${nutzer.length} testnih igrača (s njima vožnje, upise, članstva, duele) …`);
  const tageIds = new Map(); // offer id → country
  for (let i = 0; i < ids.length; i += 100) {
    const { data } = await sb.from("journeys").select("daily_offer_id, daily_offers(country)").in("owner_id", ids.slice(i, i + 100));
    for (const j of data ?? []) tageIds.set(j.daily_offer_id, j.daily_offers?.country ?? "de");
  }
  // dueli s testnim igračima (i otvoreni izazovi tvom računu) i lige testnih vlasnika
  let duelleWeg = 0;
  let ligenWeg = 0;
  for (let i = 0; i < ids.length; i += 50) {
    const dio = ids.slice(i, i + 50);
    const { data: d1 } = await sb.from("duelle").delete().in("spieler_a", dio).select("id");
    const { data: d2 } = await sb.from("duelle").delete().in("spieler_b", dio).select("id");
    duelleWeg += (d1?.length ?? 0) + (d2?.length ?? 0);
    const { data: l } = await sb.from("ligen").delete().in("besitzer", dio).select("id");
    ligenWeg += l?.length ?? 0;
  }
  console.log(`  duela: ${duelleWeg}, liga: ${ligenWeg}`);
  for (const [k, u] of nutzer.entries()) {
    const { error } = await sb.auth.admin.deleteUser(u.id);
    if (error) throw new Error(`${u.email ?? u.id}: ${error.message}`);
    if ((k + 1) % 50 === 0) console.log(`  obrisano ${k + 1}/${nutzer.length}`);
  }
  // upisi za pregled koji su nakon brisanja ostali bez ijednog upisa (bili su samo testni)
  if (tageIds.size) {
    const offerIds = [...tageIds.keys()];
    const revIds = [];
    for (let i = 0; i < offerIds.length; i += 100) {
      const { data: rev } = await sb.from("answer_reviews").select("id").in("daily_offer_id", offerIds.slice(i, i + 100));
      revIds.push(...(rev ?? []).map((r) => r.id));
    }
    const mitUpisom = new Set();
    for (let i = 0; i < revIds.length; i += 200) {
      const { data } = await sb.from("answer_entries").select("review_id").in("review_id", revIds.slice(i, i + 200));
      for (const e of data ?? []) mitUpisom.add(e.review_id);
    }
    const leer = revIds.filter((id) => !mitUpisom.has(id));
    for (let i = 0; i < leer.length; i += 200) await sb.from("answer_reviews").delete().in("id", leer.slice(i, i + 200));
    console.log(`  upisa za pregled bez vožnji obrisano: ${leer.length}`);
  }
  // testne vožnje pravih računa (--ich) – označene u hin_result
  {
    const { data: jt } = await sb.from("journeys").select("id, daily_offer_id").filter("hin_result->>testdaten", "eq", "true");
    for (const j of jt ?? []) tageIds.set(j.daily_offer_id, "?");
    for (let i = 0; i < (jt ?? []).length; i += 200) await sb.from("journeys").delete().in("id", jt.slice(i, i + 200).map((j) => j.id));
    console.log(`  testnih vožnji pravih računa obrisano: ${(jt ?? []).length}`);
  }
  if (ICH) {
    const u = (await alleNutzer()).find((x) => (x.email ?? "").toLowerCase() === ICH.toLowerCase());
    if (u) await sb.from("duell_wertung").delete().eq("user_id", u.id);
  }
  {
    const { data: fq } = await sb.from("duell_fragen").delete().eq("paket", "testdaten").select("id");
    console.log(`  testnih pitanja za duel obrisano: ${fq?.length ?? 0}`);
  }
  // testni dani (kopije iz plana) u svim ligama
  const { data: testTage, error } = await sb.from("daily_offers").select("id").eq("plan_version", PLAN_VERSION);
  if (error) throw new Error(error.message);
  for (let i = 0; i < (testTage ?? []).length; i += 100) {
    const dio = testTage.slice(i, i + 100).map((t) => t.id);
    const { error: e2 } = await sb.from("daily_offers").delete().in("id", dio);
    if (e2) throw new Error(e2.message);
    for (const id of dio) tageIds.delete(id);
  }
  console.log(`  testnih dana obrisano: ${(testTage ?? []).length}`);
  // pravi dani: statistika ponovno samo iz pravih vožnji
  const danas = heute();
  const { data: datumi } = await sb.from("daily_offers").select("id, game_date").in("id", [...tageIds.keys()]);
  for (const t of datumi ?? []) await sb.rpc("stats_berechnen", { p_offer: t.id, p_min: 50, p_k: 100, p_final: t.game_date < danas });
  // napredak pravih igrača (lige i dueli s testnim igračima su nestali)
  const { error: ef } = await sb.rpc("fortschritt_alle");
  if (ef) console.log(`  napredak pravih igrača nije preračunat (${ef.message}) – preračuna se sam pri sljedećoj vožnji`);
  console.log(`testdaten: gotovo – statistika ponovno izračunata za ${tageIds.size} pravih dana.`);
  console.log("Pomoćne funkcije ostaju u bazi; za brisanje vidi supabase/testdaten/testdaten_hilfe.sql.");
}

// ---------- testna pitanja za duel: svih 24 tema (Kresimir 24. 11.: tekst nije bitan, bitno je da se zna točan) ----------
const THEMEN = {
  "01": ["Deutsche Städte & Regionen", "geografie"], "02": ["DACH-Nachbarn & Europa", "geografie"], "03": ["Verkehr, Bahn & Autobahn", "alltag"],
  "04": ["Natur, Berge & Gewässer", "natur"], "05": ["Reisen & Urlaub", "alltag"], "06": ["Handwerk, Werkzeuge & Baustelle", "alltag"],
  "07": ["Berufe & Arbeitswelt", "alltag"], "08": ["Haushalt, Küche & Garten", "alltag"], "09": ["Essen, Trinken & Supermarkt", "essen"],
  "10": ["Auto, Technik & Garage", "alltag"], "11": ["Gesundheit, Körper & Apotheke", "wissenschaft"], "12": ["Kleidung, Mode & Accessoires", "alltag"],
  "13": ["Fernsehen, Serien & Kino", "kultur"], "14": ["Musik & Festivals", "kultur"], "15": ["Kindheit, Schule & Spiele", "alltag"],
  "16": ["Digitales, Internet & Gaming", "alltag"], "17": ["Traditionen, Feste & Jahreszeiten", "kultur"], "18": ["Fußball & Bundesliga", "sport"],
  "19": ["Sportarten & Olympia", "sport"], "20": ["Tierwelt & Haustiere", "natur"], "21": ["Pflanzen, Bäume & Wald", "natur"],
  "22": ["Wissenschaft, Chemie & Weltall", "wissenschaft"], "23": ["Geschichte & Politik", "kultur"], "24": ["Sprache, Redewendungen & Bücher", "kultur"],
};
async function duellFragenTest() {
  const rnd = zufall(2468);
  const zeilen = [];
  for (const [tt, [name, bereich]] of Object.entries(THEMEN))
    for (let n = 1; n <= 30; n++) {
      const richtig = Math.floor(rnd() * 4);
      zeilen.push({
        id: `duell_testdaten_${tt}_${pad(n)}`,
        liga: "de",
        paket: "testdaten",
        typ: "dazu",
        frage: `Testfrage ${name} Nr. ${n}: Welche Antwort ist richtig?`,
        bereich,
        thema: tt,
        schwierigkeit: pick(rnd, ["leicht", "mittel", "schwer"]),
        antworten: ["A", "B", "C", "D"].map((b, i) => ({ text: `Antwort ${b}`, richtig: i === richtig, erklaerung: `Testerklärung: ${i === richtig ? "richtig" : "falsch"}.` })),
        quelle: "testdaten",
        test: true,
        aktiv: true,
      });
    }
  for (let i = 0; i < zeilen.length; i += 300) {
    const { error } = await sb.from("duell_fragen").upsert(zeilen.slice(i, i + 300), { onConflict: "id" });
    if (error) throw new Error(`duell_fragen: ${error.message}`);
  }
  console.log(`  testna pitanja za duel: ${zeilen.length} (24 teme × 30)`);
}

// ---------- dueli ----------
function duellBauen(rnd, fragenNachThema, a, b, ende, fertig, skill) {
  const id = crypto.randomUUID();
  const themen = [...fragenNachThema.keys()];
  const runden = [];
  const antworten = [];
  const benutzt = new Set();
  const gewaehlt = [];
  let pa = 0;
  let pb = 0;
  let t = Date.parse(ende) - 20 * 60000 - Math.floor(rnd() * 3 * 3600000);
  const startIso = new Date(t - 5 * 60000).toISOString();
  for (let nr = 1; nr <= 5; nr++) {
    const angebot = mischen(rnd, themen.filter((x) => !gewaehlt.includes(x))).slice(0, 3);
    const bereich = pick(rnd, angebot);
    gewaehlt.push(bereich);
    const qs = mischen(rnd, fragenNachThema.get(bereich).filter((q) => !benutzt.has(q.id))).slice(0, 3);
    for (const q of qs) benutzt.add(q.id);
    const mischung = qs.map(() => mischen(rnd, [0, 1, 2, 3]));
    runden.push({
      duell_id: id,
      nr,
      angebot,
      bereich,
      gewaehlt_von: nr % 2 ? a : b,
      fragen: qs.map((q) => q.id),
      mischung,
      erstellt: new Date(t).toISOString(),
      gewaehlt: new Date(t + 4000).toISOString(),
    });
    for (const [pos0, q] of qs.entries()) {
      const richtigIdx = q.antworten.findIndex((x) => x.richtig);
      const anzeigeRichtig = mischung[pos0].indexOf(richtigIdx);
      for (const u of fertig ? [a, b] : [a]) {
        const zeit = 2000 + Math.floor(rnd() * 12000);
        const timeout = rnd() < 0.04;
        const richtig = !timeout && rnd() < skill(u);
        const andere = [0, 1, 2, 3].filter((x) => x !== anzeigeRichtig);
        const gezeigt = new Date((t += 1500));
        antworten.push({
          duell_id: id,
          runde: nr,
          pos: pos0 + 1,
          user_id: u,
          frage_id: q.id,
          gezeigt_um: gezeigt.toISOString(),
          beantwortet_um: timeout ? null : new Date(gezeigt.getTime() + zeit).toISOString(),
          antwort: timeout ? null : richtig ? anzeigeRichtig : pick(rnd, andere),
          richtig,
          zeit_ms: timeout ? null : zeit,
        });
        t += zeit;
        if (richtig) u === a ? pa++ : pb++;
      }
    }
  }
  return { id, runden, antworten, pa, pb, startIso };
}

async function duelleAnlegen(nutzer, ligenMitglieder, ichId, datumi) {
  const { data: alt } = await sb.from("duelle").select("id").in("spieler_a", nutzer.slice(0, 200).map((u) => u.id)).limit(1);
  const { data: fq, error } = await sb.from("duell_fragen").select("id, thema, bereich, antworten, liga").eq("aktiv", true).eq("liga", "de");
  if (error) throw new Error(`duell_fragen: ${error.message}`);
  const fragenNachThema = new Map();
  for (const q of fq ?? []) {
    const th = q.thema ?? q.bereich;
    if (!Array.isArray(q.antworten) || q.antworten.filter((x) => x.richtig).length !== 1) continue;
    fragenNachThema.set(th, [...(fragenNachThema.get(th) ?? []), q]);
  }
  for (const [th, qs] of fragenNachThema) if (qs.length < 6) fragenNachThema.delete(th);
  if (fragenNachThema.size < 5) {
    console.log(`  dueli preskočeni: premalo pitanja u duell_fragen (${fragenNachThema.size} tema) – najprije npm run supabase:duell`);
    return;
  }
  const rnd = zufall(31337);
  const skillMap = new Map(nutzer.map((u) => [u.id, 0.4 + rnd() * 0.45]));
  const skill = (id) => skillMap.get(id) ?? 0.6;
  const k = { start: 1000, kNeu: 32, k: 16, grenze: 20 };
  const wertung = new Map();
  const w = (id) => wertung.get(id) ?? wertung.set(id, { rating: k.start, duelle: 0, siege: 0, remis: 0, niederlagen: 0 }).get(id);

  if (alt?.length) console.log("  završeni dueli već postoje – preskačem (za novo: --loeschen)");
  else {
    // završeni dueli: više prema kraju razdoblja; 15 % u Freundesligi (oba člana iste lige)
    const plan = [];
    for (let i = 0; i < DUELLE_N; i++) {
      const tagIdx = Math.min(datumi.length - 2, Math.floor(Math.pow(rnd(), 0.6) * (datumi.length - 1)));
      const datum = datumi[Math.max(0, tagIdx)];
      const ende = berlinIso(datum, 8 * 60 + Math.floor(rnd() * 14 * 60));
      let a, b, ligaId = null, art = "zufall";
      const lm = ligenMitglieder.filter((l) => l.mitglieder.length >= 2);
      if (lm.length && rnd() < 0.15) {
        const l = pick(rnd, lm);
        [a, b] = mischen(rnd, l.mitglieder.filter((m) => m !== ichId)).slice(0, 2);
        ligaId = l.id;
        art = "liga";
      }
      if (!a || !b) {
        a = pick(rnd, nutzer).id;
        do b = pick(rnd, nutzer).id;
        while (b === a);
        ligaId = null;
        art = "zufall";
      }
      plan.push({ a, b, ende, art, ligaId });
    }
    plan.sort((x, y) => x.ende.localeCompare(y.ende));
    const duelle = [];
    const runden = [];
    const antworten = [];
    for (const p of plan) {
      const d = duellBauen(rnd, fragenNachThema, p.a, p.b, p.ende, true, skill);
      const wa = w(p.a);
      const wb = w(p.b);
      const erg = d.pa > d.pb ? "a" : d.pb > d.pa ? "b" : "remis";
      const sa = erg === "a" ? 1 : erg === "b" ? 0 : 0.5;
      const ea = 1 / (1 + Math.pow(10, (wb.rating - wa.rating) / 400));
      const ka = wa.duelle < k.grenze ? k.kNeu : k.k;
      const kb = wb.duelle < k.grenze ? k.kNeu : k.k;
      const va = wa.rating;
      const vb = wb.rating;
      wa.rating = Math.round(wa.rating + ka * (sa - ea));
      wb.rating = Math.round(wb.rating + kb * (1 - sa - (1 - ea)));
      for (const [x, s] of [[wa, sa], [wb, 1 - sa]]) {
        x.duelle++;
        if (s === 1) x.siege++;
        else if (s === 0) x.niederlagen++;
        else x.remis++;
      }
      duelle.push({
        id: d.id, art: p.art, liga_id: p.ligaId, spieler_a: p.a, spieler_b: p.b, status: "beendet", runde: 5, am_zug: null, frist: null,
        bestaetigt_a: true, bestaetigt_b: true, punkte_a: d.pa, punkte_b: d.pb, ergebnis: erg,
        elo_a_vorher: va, elo_a_nachher: wa.rating, elo_b_vorher: vb, elo_b_nachher: wb.rating,
        erstellt: d.startIso, beendet: p.ende, modus: "ganz",
      });
      runden.push(...d.runden);
      antworten.push(...d.antworten);
    }
    await inBloecken("duelle", duelle, 300);
    await inBloecken("duell_runden", runden, 500);
    await inBloecken("duell_antworten", antworten, 1000);
    const wz = [...wertung.entries()].map(([user_id, x]) => ({ user_id, ...x, aktualisiert: new Date().toISOString() }));
    for (let i = 0; i < wz.length; i += 300) {
      const { error: e } = await sb.from("duell_wertung").upsert(wz.slice(i, i + 300), { onConflict: "user_id" });
      if (e) throw new Error(`duell_wertung: ${e.message}`);
    }
    console.log(`  dueli: ${duelle.length} završenih, ${antworten.length} odgovora, rang za ${wz.length} igrača`);
  }

  // tvoj račun: 3 izazova iz zajedničke Freundeslige (izazivač je već odigrao svih 15 pitanja – status „angefragt“)
  if (ichId) {
    const { data: offene } = await sb.from("duelle").select("id").eq("spieler_b", ichId).eq("status", "angefragt");
    const izazoviPostoje = (offene?.length ?? 0) >= 3;
    if (izazoviPostoje) console.log("  izazovi za tvoj račun već postoje");
    const mitIch = ligenMitglieder.filter((l) => l.mitglieder.includes(ichId));
    const reg = new Set(nutzer.filter((u) => !u.gast).map((u) => u.id));
    const izazivaci = [];
    for (const l of mitIch)
      for (const m of l.mitglieder) if (m !== ichId && reg.has(m) && !izazivaci.some((x) => x.a === m)) izazivaci.push({ a: m, liga: l.id });
    const duelle = [];
    const runden = [];
    const antworten = [];
    for (const z of izazoviPostoje ? [] : izazivaci.slice(0, 3)) {
      const d = duellBauen(rnd, fragenNachThema, z.a, ichId, new Date(Date.now() - 30 * 60000).toISOString(), false, skill);
      duelle.push({
        id: d.id, art: "liga", liga_id: z.liga, spieler_a: z.a, spieler_b: ichId, status: "angefragt", runde: 1, am_zug: ichId,
        frist: new Date(Date.now() + 23 * 3600000).toISOString(), bestaetigt_a: true, bestaetigt_b: false, punkte_a: d.pa, punkte_b: 0,
        erstellt: d.startIso, modus: "ganz",
      });
      runden.push(...d.runden);
      antworten.push(...d.antworten);
    }
    if (duelle.length) {
      await inBloecken("duelle", duelle);
      await inBloecken("duell_runden", runden);
      await inBloecken("duell_antworten", antworten);
    }
    if (!izazoviPostoje) console.log(`  izazovi za tvoj račun: ${duelle.length}`);

    // tvoji završeni dueli protiv testnih igrača (rang od tvoje sadašnje vrijednosti, kronološki)
    const testIds = new Set(nutzer.map((u) => u.id));
    const { data: meine } = await sb.from("duelle").select("spieler_a, spieler_b").eq("status", "beendet").or(`spieler_a.eq.${ichId},spieler_b.eq.${ichId}`);
    const schon = (meine ?? []).filter((d) => testIds.has(d.spieler_a) || testIds.has(d.spieler_b)).length;
    if (schon >= 20) return console.log(`  tvoji završeni dueli već postoje (${schon})`);
    skillMap.set(ichId, 0.68);
    const plan = Array.from({ length: 25 }, () => {
      const tagIdx = Math.min(datumi.length - 2, Math.floor(Math.pow(rnd(), 0.5) * (datumi.length - 1)));
      const gegner = pick(rnd, nutzer).id;
      return rnd() < 0.5 ? { a: ichId, b: gegner, ende: berlinIso(datumi[tagIdx], 9 * 60 + Math.floor(rnd() * 12 * 60)) } : { a: gegner, b: ichId, ende: berlinIso(datumi[tagIdx], 9 * 60 + Math.floor(rnd() * 12 * 60)) };
    }).sort((x, y) => x.ende.localeCompare(y.ende));
    const beteiligt = [...new Set(plan.flatMap((p) => [p.a, p.b]))];
    const { data: wz0 } = await sb.from("duell_wertung").select("*").in("user_id", beteiligt);
    for (const r of wz0 ?? []) wertung.set(r.user_id, { rating: r.rating, duelle: r.duelle, siege: r.siege, remis: r.remis, niederlagen: r.niederlagen });
    const d2 = [];
    const r2 = [];
    const a2 = [];
    for (const p of plan) {
      const d = duellBauen(rnd, fragenNachThema, p.a, p.b, p.ende, true, skill);
      const wa = w(p.a);
      const wb = w(p.b);
      const erg = d.pa > d.pb ? "a" : d.pb > d.pa ? "b" : "remis";
      const sa = erg === "a" ? 1 : erg === "b" ? 0 : 0.5;
      const ea = 1 / (1 + Math.pow(10, (wb.rating - wa.rating) / 400));
      const va = wa.rating;
      const vb = wb.rating;
      wa.rating = Math.round(wa.rating + (wa.duelle < k.grenze ? k.kNeu : k.k) * (sa - ea));
      wb.rating = Math.round(wb.rating + (wb.duelle < k.grenze ? k.kNeu : k.k) * (1 - sa - (1 - ea)));
      for (const [x, s] of [[wa, sa], [wb, 1 - sa]]) {
        x.duelle++;
        if (s === 1) x.siege++;
        else if (s === 0) x.niederlagen++;
        else x.remis++;
      }
      d2.push({
        id: d.id, art: "zufall", liga_id: null, spieler_a: p.a, spieler_b: p.b, status: "beendet", runde: 5, am_zug: null, frist: null,
        bestaetigt_a: true, bestaetigt_b: true, punkte_a: d.pa, punkte_b: d.pb, ergebnis: erg,
        elo_a_vorher: va, elo_a_nachher: wa.rating, elo_b_vorher: vb, elo_b_nachher: wb.rating, erstellt: d.startIso, beendet: p.ende, modus: "ganz",
      });
      r2.push(...d.runden);
      a2.push(...d.antworten);
    }
    await inBloecken("duelle", d2, 300);
    await inBloecken("duell_runden", r2, 500);
    await inBloecken("duell_antworten", a2, 1000);
    const wz = beteiligt.map((user_id) => ({ user_id, ...w(user_id), aktualisiert: new Date().toISOString() }));
    const { error: ew } = await sb.from("duell_wertung").upsert(wz, { onConflict: "user_id" });
    if (ew) throw new Error(`duell_wertung: ${ew.message}`);
    console.log(`  tvoji završeni dueli: ${d2.length} (rang ${w(ichId).rating})`);
  }
}

// ---------- Freundesligen ----------
const LIGA_NAMEN = ["Stammtisch Nord", "Büro 3. Stock", "Familie Weber", "Zugfreunde Köln", "Pendler S1", "Lehrerzimmer", "Kegelclub Ulm",
  "Uni-Gruppe Mainz", "Laufgruppe Isar", "WG Kreuzberg", "Schachclub", "Chor Alt", "Nachbarn Hofweg", "Bahnhofsviertel", "Kaffeerunde",
  "Team Vertrieb", "Abi 2005", "Freitagsrunde", "Fußballeltern", "Gartenverein", "Skatbrüder", "Nachtschicht", "Bücherclub", "Radtreff"];
async function ligenAnlegen(nutzer, ichId, datumi) {
  const ids = nutzer.map((u) => u.id);
  const vorhanden = [];
  for (let i = 0; i < ids.length; i += 100) {
    const { data } = await sb.from("ligen").select("id, liga_mitglieder(user_id)").in("besitzer", ids.slice(i, i + 100));
    vorhanden.push(...(data ?? []).map((l) => ({ id: l.id, mitglieder: (l.liga_mitglieder ?? []).map((m) => m.user_id) })));
  }
  const rnd = zufall(2024);
  const reg = nutzer.filter((u) => !u.gast);
  let liste = vorhanden;
  if (vorhanden.length) console.log(`  Freundesligen već postoje: ${vorhanden.length}`);
  else {
    liste = [];
    for (let i = 0; i < LIGEN_N; i++) {
      const besitzer = pick(rnd, reg).id;
      const seit = datumi[Math.floor(rnd() * Math.max(1, datumi.length - 10))];
      const { data: l, error } = await sb
        .from("ligen")
        .insert({ name: LIGA_NAMEN[i % LIGA_NAMEN.length] + (i >= LIGA_NAMEN.length ? ` ${Math.floor(i / LIGA_NAMEN.length) + 1}` : ""), besitzer, created_at: berlinIso(seit, 19 * 60) })
        .select("id")
        .single();
      if (error) throw new Error(`liga: ${error.message}`);
      const andere = stichprobe(rnd, nutzer.filter((u) => u.id !== besitzer), nutzer.filter((u) => u.id !== besitzer).map((u) => (u.gast ? 0.6 : 1)), 2 + Math.floor(rnd() * 13));
      const zeilen = [
        { liga_id: l.id, user_id: besitzer, rolle: "besitzer", beigetreten_at: berlinIso(seit, 19 * 60) },
        ...andere.map((u) => ({ liga_id: l.id, user_id: u.id, rolle: "mitglied", beigetreten_at: berlinIso(plusTage(seit, Math.floor(rnd() * 5)), 20 * 60) })),
      ];
      await inBloecken("liga_mitglieder", zeilen);
      liste.push({ id: l.id, mitglieder: zeilen.map((z) => z.user_id) });
    }
    console.log(`  Freundesligen: ${liste.length} (${liste.reduce((s, l) => s + l.mitglieder.length, 0)} članstava)`);
  }
  if (ichId) {
    let dazu = 0;
    for (const l of liste.slice(0, 4))
      if (!l.mitglieder.includes(ichId)) {
        const { error } = await sb.from("liga_mitglieder").insert({ liga_id: l.id, user_id: ichId, rolle: "mitglied" });
        if (error) throw new Error(`liga (tvoj račun): ${error.message}`);
        l.mitglieder.push(ichId);
        dazu++;
      }
    console.log(`  tvoj račun u testnim ligama: +${dazu}`);
  }
  return liste;
}

// ---------- glavni tok ----------
async function main() {
  if (LOESCHEN) return loeschen();

  const L = libLaden();
  // lige: content/spiele.yaml + data/spiele/<id>.json (puni podaci s odgovorima)
  const ligen = spieleLaden(CONTENT).spiele.map((s) => {
    const p = path.join(WEB, "data", "spiele", `${s.id}.json`);
    if (!fs.existsSync(p)) throw new Error(`nema data/spiele/${s.id}.json – najprije npm run data`);
    const D = JSON.parse(fs.readFileSync(p, "utf8"));
    const alleNamen = [...new Set(D.tage.flatMap((t) => [...t.hin, ...(t.rueck ?? [])]).flatMap((f) => f.antworten.map((a) => a.n)))];
    const pools = new Map();
    const ctx = {
      NETZ: D.netz,
      FM: L.felder.feldMap(D.felder),
      R: D.regeln,
      rulesVersion: hash12(D.regeln),
      // po pitanju 6 stalnih „krivih“ odgovora (odgovori iz drugih pitanja), ponovljivo po ID-u pitanja
      falschPool: (qid) => {
        if (!pools.has(qid)) {
          const r = zufall(hashZahl(qid));
          pools.set(qid, Array.from({ length: 6 }, () => alleNamen[Math.floor(r() * alleNamen.length)]));
        }
        return pools.get(qid);
      },
    };
    return { id: s.id, art: s.art, laender: s.laender ?? [], start: String(s.start ?? D.spiel?.start ?? "2026-11-16"), D, ctx };
  });
  const DE = ligen.find((l) => l.id === "de");
  const REGIO = ligen.filter((l) => l.art === "regio");
  const danas = heute();
  const datumi = Array.from({ length: tageZwischen(VON, danas) + 1 }, (_, i) => plusTage(VON, i));
  // Regio otvorena: kolodvor trokuta Bundeslige toga dana u regiji lige (isto pravilo kao public.regio_offen)
  const offeneRegio = (deTag) => {
    const bl = deTag.stationen.map((id) => DE.ctx.FM[id]?.bl?.replace(/^DE-/, "")).filter(Boolean); // „DE-BY“ → „BY“
    return REGIO.filter((r) => r.laender.some((x) => bl.includes(x)));
  };
  // broj vožnji Bundeslige po danu: rast MIN → MAX, vikend +15 %, šum ±10 %; prvi dan ispod praga statistike
  const rndPlan = zufall(777);
  const anzahl = datumi.map((d, i) => {
    const t = datumi.length > 1 ? i / (datumi.length - 1) : 1;
    const wt = wochentag(d);
    return Math.round((MIN + (MAX - MIN) * Math.pow(t, 1.3)) * (wt === 0 || wt === 6 ? 1.15 : 1) * (0.9 + rndPlan() * 0.2));
  });
  anzahl[0] = Math.min(anzahl[0], 25);

  console.log(`testdaten: ${datumi.length} dana (${VON} – ${danas}), ${REG} registriranih + ${GAST} gostiju, Bundesliga ${anzahl[0]} → ${anzahl[anzahl.length - 1]} vožnji/dan`);
  console.log(`  lige: ${ligen.map((l) => `${l.id} (${l.D.tage.length} dana u planu)`).join(", ")}`);

  if (TROCKEN) {
    const rnd = zufall(1);
    const tag = planTag(DE, VON);
    const v = Array.from({ length: 50 }, (_, i) => simuliere(L, DE.ctx, rnd, { id: `t${i}`, a: 1.5 + rnd() * 4.5 }, tag, plusTage(danas, -1))).filter(Boolean);
    const pz = v.map((x) => x.journey.hin_result.proz).sort((a, b) => a - b);
    console.log(
      `probno (50 vožnji, ${VON}): Hin % min ${pz[0].toFixed(1)} · medijan ${pz[25].toFixed(1)} · max ${pz[pz.length - 1].toFixed(1)} · radar ${
        v.filter((x) => x.journey.hin_result.radar).length
      } · pitanja bez odgovora s krivim upisom ${v.flatMap((x) => x.zeilen).filter((z) => !z.canonical && z.attempts.length).length}`
    );
    const regioTage = datumi.map((d) => offeneRegio(planTag(DE, d)).length);
    console.log(`  Regio: otvorene lige po danu (iz plana) min ${Math.min(...regioTage)} · max ${Math.max(...regioTage)}`);
    for (const r of REGIO) {
      const rt = planTag(r, danas);
      const rv = simuliere(L, r.ctx, rnd, { id: "x", a: 3 }, rt, plusTage(danas, -1));
      console.log(`  ${r.id}: probna vožnja ${rv ? `${rv.journey.hin_result.proz.toFixed(1)} %, ${rv.zeilen.length} pitanja` : "–"}`);
    }
    console.log("testdaten: --trocken, ništa nije poslano");
    return;
  }

  // pomoćne funkcije u bazi?
  {
    const { error } = await sb.rpc("testdaten_trigger", { p_an: true });
    if (error) throw new Error(`nema pomoćnih funkcija (${error.message}) – SQL Editor: supabase/testdaten/testdaten_hilfe.sql → Run`);
  }
  let ichId = null;
  if (ICH) {
    const u = (await alleNutzer()).find((x) => (x.email ?? "").toLowerCase() === ICH.toLowerCase());
    if (!u) throw new Error(`--ich: nema računa s e-poštom ${ICH}`);
    ichId = u.id;
  }

  const nutzer = await nutzerAnlegen();
  await profileSetzen(nutzer, DE.D);
  // osobine igrača (ponovljivo): sklonost rijetkom, aktivnost, od kada igra, domaća Regio liga
  const rndN = zufall(4711);
  const regioVonLand = (land) => REGIO.find((r) => r.laender.includes(land))?.id ?? null;
  for (const u of nutzer) {
    u.a = 1.5 + rndN() * 4.5;
    u.aktiv = u.gast ? 0.15 + rndN() * 0.45 : 0.5 + rndN() * 0.45;
    u.ab = u.gast ? Math.floor(Math.pow(rndN(), 0.7) * datumi.length) : Math.floor(Math.pow(rndN(), 2) * datumi.length * 0.6);
    u.heimRegio = regioVonLand(String(pick(rndN, DE.D.felder).bl ?? "").replace(/^DE-/, ""));
  }

  await rpc("testdaten_trigger", { p_an: false });
  try {
    let lfd = 0;
    let gesamt = 0;
    for (const [i, datum] of datumi.entries()) {
      const de = await tagHolen(DE, datum, lfd++);
      if (!de) {
        console.log(`  ${datum}: Bundesliga bez sadržaja dana – preskačem`);
        continue;
      }
      const rnd = zufall(hashZahl(datum));
      const kandidaten = nutzer.filter((u) => u.ab <= i);
      const spieler = stichprobe(rnd, kandidaten, kandidaten.map((u) => u.aktiv), Math.min(anzahl[i], kandidaten.length));
      const zeilenLog = [];
      // Bundesliga + danas otvorene Regio lige
      const runden = [{ liga: DE, off: de, spieler }];
      for (const r of offeneRegio(de.tag)) {
        const off = await tagHolen(r, datum, lfd++);
        if (!off) continue;
        const sp = spieler.filter((u) => !u.gast && rnd() < (u.heimRegio === r.id ? 0.75 : 0.18));
        runden.push({ liga: r, off, spieler: sp });
      }
      const rndIch = zufall(hashZahl(`ich:${datum}`));
      for (const { liga, off, spieler: sp } of runden) {
        const { data: vec } = await sb.from("journeys").select("owner_id").eq("daily_offer_id", off.id);
        const zauzeto = new Set((vec ?? []).map((j) => j.owner_id));
        const voznje = sp.filter((u) => !zauzeto.has(u.id)).map((u) => simuliere(L, liga.ctx, rnd, u, off.tag, datum)).filter(Boolean);
        // tvoj račun: Bundesliga skoro svaki dan, Regio na otvorene dane; danas i tvoji pravi dani ostaju netaknuti
        if (ichId && datum < danas && !zauzeto.has(ichId) && rndIch() < (liga.id === "de" ? 0.9 : 0.6)) {
          const v = simuliere(L, liga.ctx, rndIch, { id: ichId, a: 3.2 }, off.tag, datum);
          if (v) {
            v.journey.hin_result = { ...v.journey.hin_result, testdaten: true }; // oznaka za --loeschen
            voznje.push(v);
          }
        }
        await inBloecken("journeys", voznje.map((v) => ({ ...v.journey, daily_offer_id: off.id })), 200);
        await inBloecken("journey_answers", voznje.flatMap((v) => v.zeilen), 1000);
        await rpc("stats_berechnen", {
          p_offer: off.id,
          p_min: liga.ctx.R.seltenheit_min_fahrten ?? 50,
          p_k: liga.ctx.R.seltenheit_k ?? 100,
          p_final: datum < danas,
        });
        gesamt += voznje.length;
        zeilenLog.push(`${liga.id === "de" ? "B" : liga.id.replace("de-regio-", "")}${off.kopie ? "*" : ""} ${voznje.length}`);
      }
      console.log(`  ${datum}: ${zeilenLog.join(" · ")}`);
    }
    console.log(`  vožnji ukupno: ${gesamt} (* = testna kopija dana iz plana)`);

    const ligenListe = LIGEN_N || ichId ? await ligenAnlegen(nutzer, ichId, datumi) : [];
    if (DUELLE_N || ichId) {
      await duellFragenTest();
      await duelleAnlegen(nutzer, ligenListe, ichId, datumi);
    }
  } finally {
    await rpc("testdaten_trigger", { p_an: true });
  }

  // Bahnpunkte i Erfolge: jednom po igraču (testni + tvoj račun)
  const fuer = [...nutzer.map((u) => u.id), ...(ichId ? [ichId] : [])];
  for (const [k, id] of fuer.entries()) {
    const { error } = await sb.rpc("fortschritt_berechnen", { p_user: id });
    if (error) console.log(`  napredak ${id}: ${error.message}`);
    if ((k + 1) % 100 === 0) console.log(`  napredak: ${k + 1}/${fuer.length}`);
  }
  console.log("testdaten: gotovo. Brisanje: npm run testdaten -- --loeschen");
}

main().catch(async (e) => {
  console.error(e instanceof Error ? e.message : e);
  if (sb && !TROCKEN && !LOESCHEN)
    try {
      await sb.rpc("testdaten_trigger", { p_an: true });
    } catch {}
  process.exit(1);
});
