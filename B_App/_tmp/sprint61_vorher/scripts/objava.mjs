// Objava pitanja iz Kataloga (odluka Kresimira 20. 11. 2026): kad dan ode u Supabase (npm run supabase:tage),
// svako pitanje Kataloga iz tog dana dobiva u svojoj YAML datoteci unos u `veroeffentlicht` (datum, igra, dan –
// ostaje zauvijek, može ih biti više) i `freigabe: false`, pa ga plan više ne uzima automatski. Za ponovnu objavu
// freigabe se u editoru vraća na true. Pisanje ide preko editor/lib/katalog.mjs (isti format kao editor).
import fs from "node:fs";
import path from "node:path";
import { pathToFileURL } from "node:url";
import { katIdTeile, katPfad } from "./katalog.mjs";

// eintraege: [{ id, datum: "JJJJ-MM-DD", tag }]; vraća { geschrieben, neu, fehlt: [id] }
export async function objavaUpisati(CONTENT, spiel, eintraege, { trocken = false } = {}) {
  const lib = await import(pathToFileURL(path.resolve(CONTENT, "..", "editor", "lib", "katalog.mjs")).href);
  const proDatei = new Map();
  const fehlt = [];
  for (const e of eintraege) {
    const t = katIdTeile(e.id);
    if (!t) continue; // stara testna pitanja (kategorien, routenfragen) se ne bilježe
    const p = katPfad(CONTENT, t);
    if (!fs.existsSync(p)) {
      fehlt.push(e.id);
      continue;
    }
    if (!proDatei.has(p)) proDatei.set(p, []);
    proDatei.get(p).push(e);
  }
  let neu = 0;
  for (const [p, liste] of proDatei) {
    const d = lib.lesenYaml(p);
    const objave = (d.veroeffentlicht ?? []).map((o) => ({ ...o, datum: String(o.datum) }));
    for (const e of liste)
      if (!objave.some((o) => o.datum === e.datum && o.spiel === spiel)) {
        objave.push({ datum: e.datum, spiel, tag: e.tag });
        neu++;
      }
    objave.sort((a, b) => a.datum.localeCompare(b.datum));
    // veroeffentlicht odmah iza freigabe (čitljivo u datoteci)
    const out = {};
    for (const [k, v] of Object.entries(d)) {
      if (k === "veroeffentlicht") continue;
      out[k] = k === "freigabe" ? false : v;
      if (k === "freigabe") out.veroeffentlicht = objave;
    }
    if (!("freigabe" in out)) Object.assign(out, { freigabe: false, veroeffentlicht: objave });
    if (!trocken) lib.schreibenYaml(p, lib.FRAGE_KOPF, out);
  }
  return { geschrieben: proDatei.size, neu, fehlt };
}
