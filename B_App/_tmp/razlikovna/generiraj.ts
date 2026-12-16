// 92-07: prvi upis razlikovnih riječi bez admina – isti izračun (razlikovneRijeci) i iste funkcije baze kao Edge radnja `razlikovne`.
//   node generiraj.ts it-IT:it [es-ES:es …] [--upis]   (bez --upis: samo brojke, ništa se ne piše)
import { execSync } from "node:child_process";
import { writeFileSync } from "node:fs";
import { razlikovneRijeci } from "../../web/lib/erkennen.ts";
import type { Frage } from "../../web/lib/typen.ts";

const upis = process.argv.includes("--upis");
const B = new URL("../../", import.meta.url).pathname.replace(/^\/([A-Z]:)/, "$1");
function upit(sql: string) {
  writeFileSync("gen.sql", sql, "utf8");
  const t = execSync(`npx supabase db query --remote --yes -f "${process.cwd()}/gen.sql"`, { cwd: B, encoding: "utf8", maxBuffer: 1 << 28, stdio: ["ignore", "pipe", "ignore"] });
  return JSON.parse(t.slice(t.indexOf("{"))).rows;
}
const esc = (s: string) => s.replace(/'/g, "''");

for (const par of process.argv.slice(2).filter((x) => !x.startsWith("--"))) {
  const [zg, spr] = par.split(":");
  const modul = String(upit(`select ui_sprache from public.jezici where kod = '${esc(spr)}'`)[0]?.ui_sprache ?? spr).slice(0, 2);
  let od = "", fragen = 0, antworten = 0, sRijecima = 0, rijeci = 0, bajtova = 0, geaendert = 0;
  const t0 = Date.now();
  for (;;) {
    const d = upit(`select public.admin_kurz_quelle('${esc(zg)}', '${esc(spr)}', '${esc(od)}', 200) x`)[0].x;
    const daten: { e: string; c: string; r: string[] }[] = [];
    for (const f of d.fragen) {
      const frage = { id: f.q, frage: "", grenzen: "", typ: "", bereich: "", sprache: modul, antworten: f.a.map((x: any) => ({ n: x.n, a: x.a, s: 0 })) } as Frage;
      const R = razlikovneRijeci(frage);
      f.a.forEach((x: any, i: number) => {
        antworten++;
        const r = R.get(i) ?? [];
        if (r.length) { sRijecima++; rijeci += r.length; bajtova += r.join("").length; }
        if (!x.h) daten.push({ e: x.e, c: x.c, r });
      });
    }
    fragen += d.fragen.length;
    if (upis)
      for (let i = 0; i < daten.length; ) {
        let j = i, vel = 0;
        while (j < daten.length && vel < 700_000) vel += JSON.stringify(daten[j++]).length;
        geaendert += upit(`select public.admin_kurz_setzen('${esc(zg)}', '${esc(spr)}', '${esc(JSON.stringify(daten.slice(i, j)))}'::jsonb) n`)[0].n;
        i = j;
      }
    if (d.kraj || !d.weiter || d.weiter === od) break;
    od = d.weiter;
  }
  console.log(`${zg}:${spr} (modul ${modul})\tpitanja ${fragen}\todgovora ${antworten}\ts riječima ${sRijecima} (${(100 * sRijecima / Math.max(antworten, 1)).toFixed(0)} %)\triječi ${rijeci}\t≈ ${(bajtova / 1024).toFixed(0)} KB${upis ? `\tpromijenjeno ${geaendert}` : ""}\t${((Date.now() - t0) / 1000).toFixed(0)} s${antworten ? "" : "	PRAZNO"}`);
}
