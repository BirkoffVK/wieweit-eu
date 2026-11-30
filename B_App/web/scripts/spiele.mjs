// Sprint 10b – izdanja igre (glavna igra "de" i Regio igre de-regio-*) iz content/spiele.yaml.
// Zajedničko za build-data, plan-regio, supabase-tage, supabase-sync i pruefen.
// Koja se igra gradi: NEXT_PUBLIC_WIEWEIT_SPIEL (okolina ili web/.env.local; ista varijabla kao lib/server.ts), zadano "de".
// Lokalno: `npm run regio -- nord mobil` (scripts/spiel.mjs postavi varijablu i pokrene skriptu).
import fs from "node:fs";
import path from "node:path";
import * as yaml from "js-yaml";

export const SPIEL_RE = /^[a-z]{2}(-regio-[a-z0-9]+(-[a-z0-9]+)*)?$/;

const lies = (CONTENT, p) => yaml.load(fs.readFileSync(path.join(CONTENT, p), "utf8"));

export function spieleLaden(CONTENT) {
  const d = lies(CONTENT, "spiele.yaml");
  return { spiele: d.spiele ?? [], regioRegeln: d.regio_regeln ?? {}, domain: String(d.domain ?? "wieweit.com") }; // 44-04: domain
}

// okolina: process.env ima prednost pred web/.env.local
export function envLokal(WEB) {
  const p = path.join(WEB, ".env.local");
  const env = {};
  if (fs.existsSync(p))
    for (const z of fs.readFileSync(p, "utf8").split(/\r?\n/)) {
      const m = z.match(/^\s*([A-Z0-9_]+)\s*=\s*(.*?)\s*$/);
      if (m) env[m[1]] = m[2].replace(/^["']|["']$/g, "");
    }
  return { ...env, ...process.env };
}

// --spiel <id> (ili kratko ime regije: nord) > NEXT_PUBLIC_WIEWEIT_SPIEL > "de"
export function spielId(CONTENT, ENV = process.env) {
  const i = process.argv.indexOf("--spiel");
  let id = (i > 0 ? process.argv[i + 1] : null) || ENV.NEXT_PUBLIC_WIEWEIT_SPIEL || "de";
  const { spiele } = spieleLaden(CONTENT);
  if (!spiele.some((s) => s.id === id)) {
    const kurz = spiele.find((s) => s.regio === id);
    if (kurz) id = kurz.id;
  }
  if (!SPIEL_RE.test(id) || !spiele.some((s) => s.id === id))
    throw new Error(`nepoznata igra "${id}" – vidi content/spiele.yaml (${spiele.map((s) => s.id).join(", ")})`);
  return id;
}

// ---------- 44-07 (odluka Kresimira 29. 11. 2026): sadržaj po igri – JEDNO mjesto za putanje ----------
// Glavna igra „de“ zadržava postojeće putanje; druga glavna igra <id> (npr. hr) ima svoje datoteke po istom pravilu imena;
// Regio igra kao dosad (netz_<id>, karte_<id>, katalog-regio/<regija>, plan/<id>) – tekstovi kolodvora iz njezine glavne igre.
export const hauptVon = (spiele, sp) => (sp.art === "regio" ? spiele.find((s) => s.id === String(sp.id).replace(/-regio-.*$/, "")) ?? spiele.find((s) => s.art === "haupt") : sp);
export function spielPfade(CONTENT, id) {
  const { spiele } = spieleLaden(CONTENT);
  const sp = spiele.find((s) => s.id === id);
  if (!sp) throw new Error(`nepoznata igra ${id}`);
  const h = hauptVon(spiele, sp)?.id ?? "de";
  const de = h === "de";
  const regeln = de || !fs.existsSync(path.join(CONTENT, `regeln_${h}.yaml`)) ? "regeln.yaml" : `regeln_${h}.yaml`;
  return {
    haupt: h,
    orte: de ? ["routen/orte.yaml", "routen/orte_at.yaml", "routen/orte_ch.yaml"] : [`routen/orte_${h}.yaml`], // sve točke te zemlje (jezika)
    netz: `routen/netz_${sp.id}.yaml`,
    texte: `routen/texte_${h}.yaml`,
    karte: `karte_${sp.id}.json`,
    regeln,
    katalog: sp.art === "regio" ? `katalog-regio/${sp.regio}` : de ? "katalog" : `katalog-${h}`,
    plan: `plan/${sp.id}`,
    duell: `duell/${sp.id}`,
  };
}
export const hauptSpiele = (CONTENT) => spieleLaden(CONTENT).spiele.filter((s) => s.art === "haupt");

// Pravila Regio igre: regeln.yaml + regio_regeln; radar skaliran s ziel_km / 1000, km vozila i Rakete još i s 8 / 6 pitanja
function regioRegeln(basis, rr) {
  const ziel = rr.ziel_km ?? 400;
  const fragen = rr.fragen_pro_tag ?? 6;
  const m = ziel / (basis.ziel_km ?? 1000);
  // vozila i Raketa po odgovoru: manje pitanja → svako nosi veći dio trase (8 / 6)
  const q = m * ((basis.fragen_pro_tag ?? 8) / fragen);
  return {
    ...basis,
    fragen_pro_tag: fragen,
    rueckfahrt: rr.rueckfahrt ?? false,
    ziel_km: ziel,
    max_km_pro_partie: ziel,
    km_anteil_min: rr.km_anteil_min ?? basis.km_anteil_min,
    km_anteil_max: rr.km_anteil_max ?? basis.km_anteil_max,
    radar_ab_km: Math.round((basis.radar_ab_km / (basis.ziel_km ?? 1000)) * ziel),
    radar_km: Math.round(basis.radar_km * m),
    jackpot: { ...basis.jackpot, km: Math.round(basis.jackpot.km * q) },
    fahrzeuge: basis.fahrzeuge.map((f) => ({ ...f, km: Math.round(f.km * q) })),
  };
}

// Sve što build/plan trebaju za jednu igru.
export function spielKonfig(CONTENT, id) {
  const { spiele, regioRegeln: rr } = spieleLaden(CONTENT);
  const sp = spiele.find((s) => s.id === id);
  if (!sp) throw new Error(`nepoznata igra ${id}`);
  const P = spielPfade(CONTENT, id); // 44-07
  const basis = lies(CONTENT, P.regeln);
  const alt = lies(CONTENT, sp.art === "regio" ? spielPfade(CONTENT, P.haupt).orte[0] : P.orte[0]).orte;
  const info = { id: sp.id, name: sp.name, kurz: sp.kurz ?? sp.name, art: sp.art, pfad: sp.pfad, start: String(sp.start ?? "2026-11-16"), ...spracheZone(spiele, sp) };
  if (sp.art !== "regio") {
    return {
      ...info,
      laender: null,
      orte: alt,
      kanten: lies(CONTENT, P.netz).kanten,
      karte: P.karte,
      regeln: { ...basis, fragen_pro_tag: basis.fragen_pro_tag ?? 8, rueckfahrt: basis.rueckfahrt !== false }, // 20. 11.: glavna igra bez Rückfahrta
      // 44-07: trokut iz spiele.yaml (dreieck: { min_km, max_km, min_luft }), zadano kao glavna igra de
      dreieck: { minKm: sp.dreieck?.min_km ?? 700, maxKm: sp.dreieck?.max_km ?? 1000, minLuft: sp.dreieck?.min_luft ?? 450 },
      kleinMin: 15000,
    };
  }
  const neu = lies(CONTENT, "routen/orte_regio.yaml").orte ?? [];
  const orte = [...alt.filter((o) => sp.laender.includes(o.land)), ...neu.filter((o) => o.regio === sp.regio)];
  const netzDatei = P.netz;
  if (!fs.existsSync(path.join(CONTENT, netzDatei))) throw new Error(`nema ${netzDatei} – pokreni: python tools/netz.py regio`);
  return {
    ...info,
    regio: sp.regio,
    laender: sp.laender,
    orte,
    kanten: lies(CONTENT, netzDatei).kanten,
    karte: P.karte,
    regeln: regioRegeln(basis, rr),
    dreieck: { minKm: rr.dreieck_min_km ?? 300, maxKm: rr.dreieck_max_km ?? 400, minLuft: rr.dreieck_min_luft ?? 140 },
    schwierigkeit: rr.schwierigkeit ?? { leicht: 3, mittel: 2, schwer: 1 },
    kleinMin: 5000,
  };
}

// za izbor igre u aplikaciji
// Sprint 37: jezik i vremenska zona igre; Regio igra bez vlastitih polja nasljeđuje ih od glavne igre (art: haupt)
export function spracheZone(spiele, sp) {
  const haupt = spiele.find((s) => s.art === "haupt") ?? {};
  return {
    sprache: String(sp.sprache ?? haupt.sprache ?? "de-DE"),
    zeitzone: String(sp.zeitzone ?? haupt.zeitzone ?? "Europe/Berlin"),
  };
}

export const spieleListe = (CONTENT) =>
  // Test 24. 11. 2026: laender – Regio liga je otvorena kad je kolodvor dnevnog trokuta Bundeslige u njezinoj regiji
  spieleLaden(CONTENT).spiele.map((s) => ({
    id: s.id,
    name: s.name,
    kurz: s.kurz ?? s.name,
    art: s.art,
    pfad: s.pfad,
    ...(s.einstieg ? { einstieg: String(s.einstieg) } : {}), // 44-04: poddomena-ulaz (Worker)
    start: String(s.start ?? "2026-11-16"),
    ...spracheZone(spieleLaden(CONTENT).spiele, s),
    ...(Array.isArray(s.laender) ? { laender: s.laender } : {}),
  }));
