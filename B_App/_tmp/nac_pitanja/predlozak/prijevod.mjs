// 87-11: prijevod nacionalnog seta (zemlja s više jezika) → katalog_fragen_text + katalog_antworten_text na dodatnom jeziku.
//   node prijevod.mjs <k> <jezik>   npr. ch chi – ulaz <k>/final.json, prijevodi <k>/prijevod/izlaz/<jezik>_N.txt → SQL u migrations/
import fs from "node:fs";

const [, , k, jez] = process.argv;
const ZG = { ch: "de-CH", ca: "en-CA", be: "nl-BE", lu: "lb-LU", mt: "en-MT" }[k];
const DANAS = "2026-12-14";
const out = JSON.parse(fs.readFileSync(`${k}/final.json`, "utf8"));
const tr = {};
let q = null;
for (const f of fs.readdirSync(`${k}/prijevod/izlaz`).filter((f) => f.startsWith(`${jez}_`)).sort())
  for (const red of fs.readFileSync(`${k}/prijevod/izlaz/${f}`, "utf8").split(/\r?\n/)) {
    const s = red.split("\t");
    if (s[0] === "Q" && s.length >= 3) { q = s[1].trim(); tr[q] = { frage: s[2].trim(), grenzen: (s[3] ?? "").trim(), a: {} }; }
    else if (q && /^\d{3}$/.test((s[0] ?? "").trim()) && (s[1] ?? "").trim())
      tr[q].a[s[0].trim()] = { name: s[1].trim().slice(0, 200), aliase: (s[2] ?? "").split(";").map((x) => x.trim()).filter(Boolean) };
  }
const ft = [], at = [];
let failQ = [], failA = 0;
for (const x of out) {
  const t = tr[x.code];
  if (!t) { failQ.push(x.code); continue; }
  ft.push({ zielgruppe: ZG, edition: "03", code: x.code, sprache: jez, frage: t.frage, grenzen: t.grenzen || null, qa: "00", version: 1 });
  for (const a of x.antworten) {
    const ta = t.a[a.nr];
    if (!ta) { failA++; continue; }
    const al = [...new Set(ta.aliase.filter((z) => z.toLowerCase() !== ta.name.toLowerCase()))];
    at.push({ zielgruppe: ZG, edition: "03", code: `${x.code}_${a.nr}`, sprache: jez, name: ta.name, aliase: al, pv_monat: a.pv, pv_quelle: "schaetzung",
      pv_hinweis: `prijevod Haiku ${DANAS} (pv iz izvornog jezika)`, qa: "00", version: 1 });
  }
}
const lit = (o) => "$j$" + JSON.stringify(o) + "$j$";
let n = 0;
for (const [tab, rows] of [["katalog_fragen_text", ft], ["katalog_antworten_text", at]])
  for (let i = 0; i < rows.length; i += 2500) {
    n++;
    const d = rows.slice(i, i + 2500), st = Object.keys(d[0]);
    fs.writeFileSync(`../../../supabase/migrations/20261214230000_nac_${k}_ed03_${jez}_${String(n).padStart(2, "0")}.sql`,
      `-- 87-11 nacionalna pitanja ${k.toUpperCase()} ed_03: prijevod ${jez} – ${tab} (${d.length})\n` +
      `insert into public.${tab} (${st.join(", ")})\nselect ${st.join(", ")} from jsonb_populate_recordset(null::public.${tab}, ${lit(d)}::jsonb)\non conflict do nothing;\n`);
  }
const poceci = [...new Set(ft.map((x) => x.frage.split(" ")[0]))];
console.log(`${k} ${jez}: ${ft.length}/${out.length} pitanja, ${at.length} odgovora; bez prijevoda pitanja ${failQ.length} ${failQ.slice(0, 5)}, odgovora ${failA}; počeci ${poceci.slice(0, 5)}; SQL ${n}`);
