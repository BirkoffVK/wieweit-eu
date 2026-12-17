// 16. 12. 2026: ulazi za Sonnet agente (dugi rep IR lige) iz SVJEŽE baze – kao exyu/sonnet/ulaz.
// node ulaz.mjs <zielgruppe> <IR-xxx> <jezik> <mapa>   npr. node ulaz.mjs pl-V4 IR-V4 pl v4
// Piše <mapa>/sonnet/ulaz/<šifra>.txt (pitanje, granice, sve u igri s aliasima) i <mapa>/sonnet/baza.json (za uklanjanje duplikata).
import { execFileSync } from "node:child_process";
import fs from "node:fs";
import path from "node:path";
const [zg, ir, jez, mapa] = process.argv.slice(2);
const SB = "C:/B_U_26/wieweit-eu/B_App/supabase";
let qn = 0;
function q(sql) {
  // SQL preko datoteke (-f, apsolutna putanja): shell ne cijepa upit
  const f = path.resolve(mapa, `_q${qn++}.sql`).replace(/\\/g, "/");
  fs.mkdirSync(path.dirname(f), { recursive: true });
  fs.writeFileSync(f, sql);
  try {
    const out = execFileSync("npx", ["supabase", "db", "query", "--remote", "--read-only", "-o", "json", "-f", f], { cwd: SB, shell: true, maxBuffer: 1 << 28 }).toString();
    return JSON.parse(out.slice(out.indexOf("{"))).rows;
  } finally {
    fs.unlinkSync(f);
  }
}
const fr = q(`select f.code, t.frage, t.grenzen from katalog_fragen f join katalog_fragen_text t using (edition, zielgruppe, code)
  where f.zielgruppe='${zg}' and f.edition='03' and f.razina='ir:${ir}' and f.aktiv and t.sprache='${jez}' order by f.code`);
const an = q(`select a.frage_code, t.name, t.aliase from katalog_antworten a join katalog_antworten_text t using (edition, zielgruppe, code)
  where a.zielgruppe='${zg}' and a.edition='03' and a.aktiv and t.sprache='${jez}' and a.frage_code in (select code from katalog_fragen where zielgruppe='${zg}' and razina='ir:${ir}')
  order by a.frage_code, t.pv_monat desc nulls last`);
const po = new Map();
for (const a of an) (po.get(a.frage_code) ?? po.set(a.frage_code, []).get(a.frage_code)).push(a);
const dir = path.join(mapa, "sonnet", "ulaz");
fs.mkdirSync(dir, { recursive: true });
for (const f of fr) {
  const l = po.get(f.code) ?? [];
  const r = l.map((a) => [a.name, ...(a.aliase ?? [])].join(" | "));
  fs.writeFileSync(path.join(dir, `${f.code}.txt`), `Šifra: ${f.code}\nPitanje: ${f.frage}\nŠto vrijedi: ${f.grenzen ?? ""}\n\nVeć u igri (${l.length}):\n${r.join("\n")}\n`);
}
fs.writeFileSync(path.join(mapa, "sonnet", "baza.json"), JSON.stringify(an));
console.log(`${zg}: ${fr.length} pitanja, ${an.length} odgovora → ${dir}`);
