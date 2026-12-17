// 17. 12. 2026 (kopija jie/ciscenje/spoji.mjs, opće): Sonnet izlaz <mapa>/odgovori/claude/<šifra>.txt → bez duplikata (baza + unutar pitanja),
// bez izbaci.json → <mapa>/ciscenje/novo_claude.json. Naziv mora biti latinica (az, tr); ostala pisma ostaju aliasi.
// node spoji_reg.mjs <mapa>
import fs from "node:fs";
const M = `C:/B_U_26/wieweit-eu/B_App/_tmp/dopuna_ir/${process.argv[2]}`;
const norm = (s) => s.normalize("NFKD").toLowerCase().replace(/\p{M}/gu, "").replace(/ı/g, "i").replace(/ə/g, "e").replace(/ł/g, "l").replace(/ø/g, "o").replace(/æ/g, "ae").replace(/ß/g, "ss").replace(/[^\p{L}\p{N}+#]+/gu, " ").trim();
const baza = JSON.parse(fs.readFileSync(`${M}/sonnet/baza.json`, "utf8"));
const ima = new Map();
for (const a of baza) { const s = ima.get(a.frage_code) ?? ima.set(a.frage_code, new Set()).get(a.frage_code); for (const x of [a.name, ...(a.aliase || [])]) s.add(norm(x)); }
const izb = fs.existsSync(`${M}/ciscenje/izbaci.json`) ? JSON.parse(fs.readFileSync(`${M}/ciscenje/izbaci.json`, "utf8")) : {};
const out = {}, st = { pred: 0, dup: 0, pismo: 0, izb: 0, novo: 0 };
for (const f of fs.readdirSync(`${M}/odgovori/claude`).filter((f) => /^\d.*\.txt$/.test(f)).sort()) {
  const c = f.slice(0, -4), s = ima.get(c) ?? new Set(), iz = new Set((izb[c] || []).map(norm));
  for (const l of fs.readFileSync(`${M}/odgovori/claude/${f}`, "utf8").split(/\r?\n/)) {
    if (!l.trim()) continue; st.pred++;
    const p = l.split("|").map((x) => x.trim()).filter(Boolean);
    if (/[\u0370-\u04FF\u0530-\u058F\u10A0-\u10FF]/.test(p[0])) { st.pismo++; continue; }
    if ((izb[c] || []).includes("*") || iz.has(norm(p[0]))) { st.izb++; continue; }
    if (p.some((x) => s.has(norm(x)))) { st.dup++; continue; }
    const al = [...new Set(p.slice(1).filter((x) => norm(x) !== norm(p[0])))].slice(0, 5);
    for (const x of [p[0], ...al]) s.add(norm(x));
    (out[c] ??= []).push([p[0], ...al]); st.novo++;
  }
}
fs.writeFileSync(`${M}/ciscenje/novo_claude.json`, JSON.stringify(out, null, 0).replace(/\],\"/g, '],\n"'));
console.log(st, Object.keys(out).length, "pitanja");
