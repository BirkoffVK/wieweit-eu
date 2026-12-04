// Sprint 10b – izdanja igre iz content/spiele.yaml (Sprint 60: samo glavne igre – Regio lige ukinute).
// Zajedničko za build-data, plan, supabase-tage, supabase-sync i pruefen.
// Koja se igra gradi: NEXT_PUBLIC_WIEWEIT_SPIEL (okolina ili web/.env.local; ista varijabla kao lib/server.ts), zadano "de".
import fs from "node:fs";
import path from "node:path";
import * as yaml from "js-yaml";

export const SPIEL_RE = /^[a-z]{2}$/;

const lies = (CONTENT, p) => yaml.load(fs.readFileSync(path.join(CONTENT, p), "utf8"));

export function spieleLaden(CONTENT) {
  const d = lies(CONTENT, "spiele.yaml");
  return { spiele: d.spiele ?? [], domain: String(d.domain ?? "wieweit.com") }; // 44-04: domain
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

// --spiel <id> > NEXT_PUBLIC_WIEWEIT_SPIEL > "de"
export function spielId(CONTENT, ENV = process.env) {
  const i = process.argv.indexOf("--spiel");
  let id = (i > 0 ? process.argv[i + 1] : null) || ENV.NEXT_PUBLIC_WIEWEIT_SPIEL || "de";
  const { spiele } = spieleLaden(CONTENT);
  if (!SPIEL_RE.test(id) || !spiele.some((s) => s.id === id))
    throw new Error(`nepoznata igra "${id}" – vidi content/spiele.yaml (${spiele.map((s) => s.id).join(", ")})`);
  return id;
}

// ---------- 44-07 (odluka Kresimira 29. 11. 2026): sadržaj po igri – JEDNO mjesto za putanje ----------
// Glavna igra „de“ zadržava postojeće putanje; druga glavna igra <id> (npr. hr) ima svoje datoteke po istom pravilu imena.
export const hauptVon = (spiele, sp) => sp;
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
    katalog: de ? "katalog" : `katalog-${h}`,
    plan: `plan/${sp.id}`,
    duell: `duell/${sp.id}`,
  };
}
export const hauptSpiele = (CONTENT) => spieleLaden(CONTENT).spiele.filter((s) => s.art === "haupt");

// Sve što build/plan trebaju za jednu igru.
export function spielKonfig(CONTENT, id) {
  const { spiele } = spieleLaden(CONTENT);
  const sp = spiele.find((s) => s.id === id);
  if (!sp) throw new Error(`nepoznata igra ${id}`);
  const P = spielPfade(CONTENT, id); // 44-07
  const basis = lies(CONTENT, P.regeln);
  return {
    id: sp.id,
    name: sp.name,
    kurz: sp.kurz ?? sp.name,
    art: sp.art,
    pfad: sp.pfad,
    start: String(sp.start ?? "2026-11-01"),
    ...spracheZone(spiele, sp),
    laender: null,
    orte: lies(CONTENT, P.orte[0]).orte,
    kanten: lies(CONTENT, P.netz).kanten,
    karte: P.karte,
    regeln: { ...basis, fragen_pro_tag: basis.fragen_pro_tag ?? 8 }, // Sprint 60: 8 pitanja, bez Rückfahrta
    // 44-07: raspon trase dana iz spiele.yaml (dreieck: { min_km, max_km, min_luft }), zadano kao glavna igra de
    dreieck: { minKm: sp.dreieck?.min_km ?? 700, maxKm: sp.dreieck?.max_km ?? 1000, minLuft: sp.dreieck?.min_luft ?? 450 },
    kleinMin: 15000,
  };
}

// za izbor igre u aplikaciji
// Sprint 37: jezik i vremenska zona igre; igra bez vlastitih polja nasljeđuje ih od glavne igre (art: haupt)
export function spracheZone(spiele, sp) {
  const haupt = spiele.find((s) => s.art === "haupt") ?? {};
  return {
    sprache: String(sp.sprache ?? haupt.sprache ?? "de-DE"),
    zeitzone: String(sp.zeitzone ?? haupt.zeitzone ?? "Europe/Berlin"),
  };
}

export const spieleListe = (CONTENT) =>
  spieleLaden(CONTENT).spiele.map((s) => ({
    id: s.id,
    name: s.name,
    kurz: s.kurz ?? s.name,
    art: s.art,
    pfad: s.pfad,
    ...(s.einstieg ? { einstieg: String(s.einstieg) } : {}), // 44-04: poddomena-ulaz (Worker)
    start: String(s.start ?? "2026-11-01"),
    ...spracheZone(spieleLaden(CONTENT).spiele, s),
    ...(Array.isArray(s.laender) ? { laender: s.laender } : {}),
  }));
