// 92-02 / 92-04: sudari po jeziku – dva RAZLIČITA odgovora istog pitanja dobiju isti ključ.
// Uspoređuje stari modul (bez liste) i novi (modulFuer). Sudar koji postoji i prije (isti naziv dvaput u popisu) se ne broji.
//   node sudari.ts [daten/<skupina>_<jezik>.json …]   (iz B_App/_tmp/razlikovna)
import { readFileSync, readdirSync } from "node:fs";
import { modulFuer } from "../../web/lib/erkennen.ts";
import type { SprachModul } from "../../web/lib/erkennen.ts";
import { ALLGEMEIN } from "../../web/lib/erkennen/allgemein.ts";
import { latKostur } from "../../web/lib/erkennen/pismo.ts";

const BASIS: Record<string, string> = { cls: "es", cos: "es", mxs: "es", ars: "es", pes: "es", ves: "es", brp: "pt", bef: "fr", chd: "de", chf: "fr", chi: "it", at: "de", us: "en", au: "en", cae: "en", caf: "fr" };
const STARI: Record<string, SprachModul> = {}; // modul bez liste: vlastiti ili opći
const feld = process.env.FELD ?? "normalisieren"; // normalisieren | stamm (92-04: stamm(skelett)) | lat (92-03: latinični kostur, staro = normalisieren)
let jetztNeu = false;
const key = (M: SprachModul, s: string) =>
  feld === "stamm" ? M.stamm(M.skelett(s)) : feld === "lat" && jetztNeu ? latKostur(M.normalisieren(s)) : M.normalisieren(s);

const dateien = process.argv.slice(2).length ? process.argv.slice(2) : readdirSync("daten").map((f) => "daten/" + f);
for (const d of dateien) {
  const j0 = d.replace(/^.*_/, "").replace(".json", "");
  const j = BASIS[j0] ?? j0.slice(0, 2);
  const neu = modulFuer(j), alt = STARI[j] ?? (["de", "hr", "sr", "bs", "sl", "en"].includes(j) ? modulFuer(j) : ALLGEMEIN);
  const Q: Record<string, [string, string, string[]][]> = JSON.parse(readFileSync(d, "utf8"));
  let n = 0, sudar = 0; const prim: string[] = [];
  for (const A of Object.values(Q)) {
    const kn = new Map<string, [string, string][]>(), ka = new Map<string, Set<string>>();
    for (const [c, name, al] of A) {
      n++;
      for (const r of [name, ...al]) {
        jetztNeu = false; const a = key(alt, r); jetztNeu = true; const b = key(neu, r);
        if (b) (kn.get(b) ?? kn.set(b, []).get(b)!).push([c, r]);
        if (a) (ka.get(a) ?? ka.set(a, new Set()).get(a)!).add(c);
      }
    }
    const alteParen = new Set<string>();
    for (const cs of ka.values()) for (const x of cs) for (const y of cs) if (x < y) alteParen.add(x + "|" + y);
    const gezaehlt = new Set<string>();
    for (const [k, l] of kn) {
      for (const [x, rx] of l) for (const [y, ry] of l) {
        if (!(x < y) || alteParen.has(x + "|" + y) || gezaehlt.has(x + "|" + y)) continue;
        gezaehlt.add(x + "|" + y); sudar++;
        if (prim.length < 15) prim.push(`${k} ← ${rx} | ${ry}`);
      }
    }
  }
  console.log(`${d.replace("daten/", "")}\t${n}\t${sudar}\t${(100 * sudar / Math.max(n, 1)).toFixed(2)} %`);
  for (const p of prim) console.log("   ", p);
}
