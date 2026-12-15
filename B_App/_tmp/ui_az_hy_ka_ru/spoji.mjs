// 14. 12. 2026: prijevod sučelja az / hy / ka / ru – provjera (svaki ključ, valjan JSON, iste zamjene {…} kao de) → SQL u migrations/
//   node spoji.mjs ru [az hy ka]
import fs from "node:fs";

const UI = { ru: "ru-RU", az: "az-AZ", hy: "hy-AM", ka: "ka-GE", ca: "ca-ES", lb: "lb-LU" };
const zam = (v) => [...new Set(JSON.stringify(v).match(/\{[a-z_]+\}/g) ?? [])].sort().join(",");
const de = {};
for (let i = 1; i <= 4; i++)
  for (const l of fs.readFileSync(`ulaz_${i}.tsv`, "utf8").split(/\r?\n/).slice(1)) {
    const s = l.split("\t");
    if (s.length >= 2 && s[0]) de[s[0]] = JSON.parse(s[1]);
  }
for (const j of process.argv.slice(2)) {
  const tr = {}, krivo = [];
  for (let i = 1; i <= 4; i++) {
    const f = `izlaz_${j}_${i}.tsv`;
    if (!fs.existsSync(f)) { krivo.push(`${f} nema`); continue; }
    for (const l of fs.readFileSync(f, "utf8").split(/\r?\n/)) {
      const t = l.indexOf("\t");
      if (t < 0) continue;
      const k = l.slice(0, t).trim(), v = l.slice(t + 1).trim();
      if (!(k in de)) continue;
      try { tr[k] = JSON.parse(v); } catch { krivo.push(`${k}: JSON`); }
    }
  }
  const fali = Object.keys(de).filter((k) => !(k in tr));
  const zamjene = Object.keys(tr).filter((k) => zam(tr[k]) !== zam(de[k]));
  for (const k of zamjene) delete tr[k];
  const q = (x) => "$$" + x + "$$";
  const rows = Object.entries(tr).map(([k, v]) => `(${q(k)}, ${q(UI[j])}, ${q("spiel")}, ${q(JSON.stringify(v))}::jsonb, ${q("import")})`);
  fs.writeFileSync(`../../supabase/migrations/20261214380000_ui_${j}.sql`,
    `-- 14. 12. 2026: sučelje igre na ${UI[j]} (Sonnet agenti u pretplati, provjera ključeva i zamjena {…})\n` +
    `insert into public.ui_texte (schluessel, sprache, bereich, wert, qa) values\n${rows.join(",\n")}\non conflict (bereich, schluessel, sprache) do nothing;\n`);
  console.log(`${j}: ${rows.length}/${Object.keys(de).length} · nedostaje ${fali.length} ${fali.slice(0, 5)} · krive zamjene ${zamjene.length} ${zamjene.slice(0, 5)} · ${krivo.slice(0, 5)}`);
}
