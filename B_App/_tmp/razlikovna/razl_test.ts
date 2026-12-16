// 92-05: svaka razlikovna riječ (izračun razlikovneRijeci) kao unos → mora voditi na svoj odgovor (ili točan naziv drugog odgovora)
//   node razl_test.ts daten/<skupina>_<jezik>.json …
import { readFileSync } from "node:fs";
import { erkennen, indexBauen, razlikovneRijeci } from "../../web/lib/erkennen.ts";
const BASIS: Record<string, string> = { cls: "es", cos: "es", mxs: "es", ars: "es", pes: "es", ves: "es", brp: "pt", bef: "fr", chd: "de", chf: "fr", chi: "it", at: "de", us: "en", au: "en", cae: "en", caf: "fr" };
for (const d of process.argv.slice(2)) {
  const j0 = d.replace(/^.*_/, "").replace(".json", ""), j = BASIS[j0] ?? j0.slice(0, 2);
  const Q: Record<string, [string, string, string[]][]> = JSON.parse(readFileSync(d, "utf8"));
  let odg = 0, sR = 0, rijeci = 0, ok = 0, exaktDrugi = 0, krivo = 0, ms = 0; const prim: string[] = [];
  const t0 = Date.now();
  for (const A of Object.values(Q)) {
    const frage = { id: "", frage: "", grenzen: "", typ: "", bereich: "", sprache: j, antworten: A.map(([, n, a]) => ({ n, a, s: 0 })) } as any;
    const R = razlikovneRijeci(frage);
    const idx = indexBauen(frage);
    odg += A.length; sR += R.size;
    for (const [i, ws] of R) for (const w of ws) {
      rijeci++;
      const r = erkennen(w, idx);
      if ("idx" in r && r.idx === i) ok++;
      else if (r.typ === "treffer" && r.grund === "exakt") exaktDrugi++;
      else { krivo++; if (prim.length < 10) prim.push(`${w} → ${r.typ} ${"idx" in r ? A[r.idx][1] : ""} (${r.grund}) | ${A[i][1]}`); }
    }
  }
  console.log(`${d}\todgovora ${odg}\ts razlikovnom ${sR} (${(100 * sR / odg).toFixed(0)} %)\triječi ${rijeci}\tok ${ok}\ttočan drugi ${exaktDrugi}\tostalo ${krivo}\t${Date.now() - t0} ms`);
  for (const p of prim) console.log("   ", p);
}
