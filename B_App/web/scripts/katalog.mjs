// Sprint 09e – pitanja iz Kataloga (content/katalog, uređuje ih editor) u obliku kategorije za plan, build i provjeru.
// Odluke Kresimira 19. 11. 2026 (A_Doku/AC_Sprint/09_Editor_Aplikacija.md):
//   - id u igri: kat_GG_PP_QQ (isti ključ u bazi: answer_rules, statistika, moderacija)
//   - u plan idu samo pitanja sa `status: bereit`; miješa se sa starim kategorijama dok Katalog ne preuzme sve
//   - pitanje iz Kataloga ide u igru samo jednom; isti dan najviše jedno iz iste podgrupe (basis = podgrupa)
//   - težina: ručna `schwierigkeit` ili percentili 4 : 2 : 1 iz `leichtigkeit` (lakoća 1–10)
//   - početna rijetkost iz posjećenosti: udio = pv / zbroj pv pitanja, r = 1 − ln(1 + 100·udio)/ln(101),
//     ograničeno na 0,05–0,95; bez posjećenosti = 0,95 (rijetko). Konačno odlučuju odgovori igrača.
//   - područje: `bereich` pitanja ili grupe (content/katalog/gruppen.yaml)
import fs from "node:fs";
import path from "node:path";
import * as yaml from "js-yaml";

// Izdanja (odluka Kresimira 20. 11. 2026): content/katalog/e<NN>/GG/GG.PP.QQ.yaml, id kat_e<NN>_GG_PP_QQ.
// Regio (Sprint 10b): content/katalog-regio/<regio>/e<NN>/…, id kat_<regio>_e<NN>_GG_PP_QQ (gruppen.yaml regije,
// područje grupe inače iz content/katalog/e<NN>/gruppen.yaml).
// Objava: u plan idu samo `status: bereit` + `freigabe: true`; supabase:tage pri objavi upisuje `veroeffentlicht`
// i stavlja freigabe: false (pitanje se ne vraća automatski).
// 44-07 (odluka Kresimira 29. 11. 2026): druga glavna igra <id> (npr. hr) – content/katalog-<id>/e<NN>/…, id kat_<id>_e<NN>_GG_PP_QQ.
// Prefiks id-a: 2 slova = glavna igra, dulje = regija (nord, ost …). Glavna igra „de“ ostaje bez prefiksa (content/katalog/).
const istHaupt = (p) => /^[a-z]{2}$/.test(p);
export const hauptOrdner = (spiel = "de") => (spiel === "de" ? ["katalog"] : [`katalog-${spiel}`]);
export const katId = (code, praefix = null, edition = "01") =>
  "kat_" + (praefix ? praefix + "_" : "") + "e" + edition + "_" + String(code).replace(/\./g, "_");
// kat_[praefix_]eNN_GG_PP_QQ → { regio, spiel, edition, code } (null ako nije pitanje Kataloga)
export function katIdTeile(id) {
  const m = String(id).match(/^kat_(?:([a-z]+)_)?e(\d{2})_(\d{2})_(\d{2})_(\d{2})$/);
  if (!m) return null;
  const p = m[1] ?? null;
  return { regio: p && !istHaupt(p) ? p : null, spiel: p && istHaupt(p) ? p : null, edition: m[2], code: `${m[3]}.${m[4]}.${m[5]}` };
}
export const katPfad = (CONTENT, t) =>
  path.join(CONTENT, ...(t.regio ? ["katalog-regio", t.regio] : hauptOrdner(t.spiel ?? "de")), `e${t.edition}`, t.code.slice(0, 2), `${t.code}.yaml`);
const ANTEIL = { leicht: 4 / 7, mittel: 6 / 7 };

function seltenheiten(antworten) {
  const summe = antworten.reduce((s, a) => s + (a.pv_monat ?? 0), 0);
  return antworten.map((a) => {
    if (a.pv_monat == null || summe <= 0) return 0.95;
    const r = 1 - Math.log(1 + (100 * a.pv_monat) / summe) / Math.log(101);
    return Math.round(Math.min(0.95, Math.max(0.05, r)) * 1000) / 1000;
  });
}
const top5 = (antworten) => {
  const pv = antworten.map((a) => a.pv_monat).filter((x) => x != null).sort((a, b) => b - a).slice(0, 5);
  return pv.length ? pv[Math.floor(pv.length / 2)] : 0;
};

// Vraća { alle: [{ datei, k }], bereit: [...], ohneBereich: [code] }; k ima oblik kategorije (id, frage, grenzen,
// bereich, schwierigkeit, basis, typ, kurzliste, komplett, routen, quelle, antworten[{id, name, aliase, seltenheit_start, jackpot}]).
// spiel = glavna igra (44-07; kod Regio igre glavna igra te regije) – zadano de
export function katalogLaden(CONTENT, regio = null, spiel = "de") {
  const basis = regio ? path.join(CONTENT, "katalog-regio", regio) : path.join(CONTENT, ...hauptOrdner(spiel));
  const praefix = regio ?? (spiel === "de" ? null : spiel);
  if (!fs.existsSync(basis)) return { alle: [], bereit: [], ohneBereich: [] };
  const gLaden = (p) => (fs.existsSync(p) ? yaml.load(fs.readFileSync(p, "utf8")) ?? {} : {});
  const gruppenJe = {}; // izdanje → gruppen
  const roh = [];
  for (const e of fs.readdirSync(basis).sort()) {
    const dir = path.join(basis, e);
    const em = e.match(/^e(\d{2})$/);
    if (!em || !fs.statSync(dir).isDirectory()) continue;
    const ed = em[1];
    const gruppen = gLaden(path.join(CONTENT, ...hauptOrdner(spiel), e, "gruppen.yaml"));
    // Regio: vlastiti gruppen.yaml (uvoz/editor) – područje grupe iz njega, inače iz glavnog Kataloga
    if (regio)
      for (const [g, x] of Object.entries(gLaden(path.join(dir, "gruppen.yaml"))))
        gruppen[g] = { ...(gruppen[g] ?? {}), ...x, bereich: x?.bereich ?? gruppen[g]?.bereich ?? null };
    gruppenJe[ed] = gruppen;
    for (const g of fs.readdirSync(dir).sort()) {
      const gd = path.join(dir, g);
      if (!/^\d{2}$/.test(g) || !fs.statSync(gd).isDirectory()) continue;
      for (const f of fs.readdirSync(gd).sort()) {
        if (!/^\d{2}\.\d{2}\.\d{2}\.yaml$/.test(f)) continue;
        const datei = path.join(gd, f);
        const q = yaml.load(fs.readFileSync(datei, "utf8"));
        if (q && q.code) roh.push({ datei, q, ed });
      }
    }
  }
  // težina po percentilima lakoće (svi uvezeni s ocjenom → stabilno kad se statusi mijenjaju)
  const mitL = roh.filter((x) => Number.isFinite(x.q.leichtigkeit));
  mitL.sort((a, b) => b.q.leichtigkeit - a.q.leichtigkeit || top5(b.q.antworten ?? []) - top5(a.q.antworten ?? []) || a.q.code.localeCompare(b.q.code));
  const stufe = new Map();
  mitL.forEach((x, i) => {
    const p = (i + 0.5) / mitL.length;
    stufe.set(x.datei, p < ANTEIL.leicht ? "leicht" : p < ANTEIL.mittel ? "mittel" : "schwer");
  });

  const alle = roh.map(({ datei, q, ed }) => {
    const gruppen = gruppenJe[ed] ?? {};
    // odgovori „Neaktivno“ (Excel QA: spojeni u alias drugog odgovora ili uljezi) ne ulaze u igru
    const ant = (q.antworten ?? []).filter((a) => a.status !== "Neaktivno");
    const s = seltenheiten(ant);
    const antworten = ant
      .map((a, i) => ({
        id: String(a.code).toLowerCase(),
        name: a.name,
        aliase: a.aliase ?? [],
        seltenheit_start: s[i],
        ...(a.jackpot ? { jackpot: true } : {}),
      }))
      .sort((x, y) => x.seltenheit_start - y.seltenheit_start);
    const k = {
      id: katId(q.code, praefix, ed),
      edition: ed,
      code: q.code,
      frage: q.frage,
      grenzen: q.grenzen ?? "",
      bereich: q.bereich ?? gruppen?.[q.gruppe]?.bereich ?? null,
      schwierigkeit: q.schwierigkeit ?? stufe.get(datei) ?? "mittel",
      basis: katId(q.untergruppe ?? q.code.slice(0, 5), praefix, ed),
      typ: q.typ ?? "geschlossen",
      ...(q.kurzliste ? { kurzliste: true } : {}),
      ...(q.komplett ? { komplett: true } : {}),
      ...(q.modus ? { modus: q.modus } : {}),
      routen: [regio ? `${spiel}-regio-${regio}` : spiel],
      quelle: regio ? "katalog-regio" : "katalog",
      ...(regio ? { regio } : {}),
      status: q.status,
      stand: q.stand,
      antworten,
    };
    return { datei, k, freigabe: q.freigabe === true }; // objava ne ide u podatke igre
  });
  const bereit = alle.filter((x) => x.k.status === "bereit" && x.freigabe);
  return { alle, bereit, ohneBereich: bereit.filter((x) => !x.k.bereich).map((x) => x.k.id) };
}
