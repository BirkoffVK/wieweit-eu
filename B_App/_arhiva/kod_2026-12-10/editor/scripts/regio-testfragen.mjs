// TEST (odluka Kresimira 20. 11. 2026): za test cijele baze svaka Regio liga dobiva 300 testnih pitanja – kopije iz
// glavnog Kataloga (content/katalog/e01), sadržaj nije važan. Idu u zasebno testno izdanje e90, da se ne miješaju
// s pravim Regio pitanjima (e01): content/katalog-regio/<regija>/e90/…, id kat_<regija>_e90_GG_PP_QQ.
// Pitanja su odmah spremna za plan (status bereit, freigabe true, područje iz prijedloga 24 → 8) i nose `test: true`.
// Prije puštanja se brišu (mapa e90 u _tmp). Ponovno pokretanje prepisuje e90.
//   node scripts/regio-testfragen.mjs [--trocken]
import fs from "node:fs";
import path from "node:path";
import { B_APP, lesenYaml, schreibenYaml, FRAGE_KOPF, heute } from "../lib/katalog.mjs";

const TROCKEN = process.argv.includes("--trocken");
const REGIONEN = ["nord", "ost", "west", "suedwest", "bayern"];
const ANZAHL = 300;
// isti prijedlog kao editor (Područja → „Preuzmi prijedlog“)
// 27. 11. 2026 (odluka Kresimira, Sprint 37-10): isto kao editor (public/editor.js) i content/katalog/e01/gruppen.yaml
const PRIJEDLOG = {
  "01": "geografie", "02": "geografie", "05": "geografie",
  "04": "natur", "20": "natur", "21": "natur",
  "08": "essen", "09": "essen", "11": "essen",
  "15": "sport", "18": "sport", "19": "sport",
  "13": "kultur", "14": "kultur", "24": "kultur",
  "10": "wissenschaft", "16": "wissenschaft", "22": "wissenschaft",
  "06": "alltag", "07": "alltag", "12": "alltag",
  "03": "offen", "17": "offen", "23": "offen",
};
const QUELLE = path.join(B_APP, "content", "katalog", "e01");
const alle = [];
for (const g of fs.readdirSync(QUELLE).filter((x) => /^\d{2}$/.test(x)).sort())
  for (const f of fs.readdirSync(path.join(QUELLE, g)).filter((x) => /^\d{2}\.\d{2}\.\d{2}\.yaml$/.test(x)).sort()) alle.push(path.join(QUELLE, g, f));
const gruppenHaupt = lesenYaml(path.join(QUELLE, "gruppen.yaml")) ?? {};

REGIONEN.forEach((regio, r) => {
  // svaka peta (pomak po regiji) + nekoliko iz susjednog niza → sve grupe i područja, regije se razlikuju
  const izbor = [];
  for (let i = 0; izbor.length < ANZAHL && i < alle.length; i++) {
    const k = i * REGIONEN.length + r;
    if (k < alle.length) izbor.push(alle[k]);
    else izbor.push(alle[(k + 1) % alle.length]);
  }
  const ziel = path.join(B_APP, "content", "katalog-regio", regio, "e90");
  const gruppen = new Map(
    Object.keys(gruppenHaupt)
      .sort()
      .map((g) => [g, { ...gruppenHaupt[g], name: `TEST ${gruppenHaupt[g]?.name ?? g}`, bereich: gruppenHaupt[g]?.bereich ?? PRIJEDLOG[g] ?? null }])
  );
  if (!TROCKEN) {
    fs.mkdirSync(ziel, { recursive: true });
    schreibenYaml(path.join(ziel, "gruppen.yaml"), " TEST – grupe testnih Regio pitanja (izdanje e90), briše se prije puštanja.", gruppen);
  }
  const proBereich = {};
  for (const p of izbor) {
    const d = lesenYaml(p);
    const bereich = d.bereich ?? PRIJEDLOG[d.gruppe] ?? null;
    proBereich[bereich] = (proBereich[bereich] ?? 0) + 1;
    const out = {};
    for (const [k, v] of Object.entries(d)) {
      if (["veroeffentlicht", "entfernt", "umbenannt", "frage_quelle"].includes(k)) continue;
      out[k] = v;
      if (k === "code") Object.assign(out, { edition: "90", test: true });
    }
    Object.assign(out, {
      edition: "90",
      bereich,
      status: "bereit",
      freigabe: true,
      quelle: `TEST: kopija iz content/katalog/e01 (${d.code}) – briše se prije puštanja`,
      stand: heute(),
    });
    if (!TROCKEN) {
      fs.mkdirSync(path.join(ziel, d.gruppe), { recursive: true });
      schreibenYaml(path.join(ziel, d.gruppe, `${d.code}.yaml`), FRAGE_KOPF, out);
    }
  }
  console.log(`${regio}: ${izbor.length} testnih pitanja → katalog-regio/${regio}/e90 · po području: ${Object.entries(proBereich).map(([b, n]) => `${b} ${n}`).join(", ")}${TROCKEN ? " (--trocken)" : ""}`);
});
