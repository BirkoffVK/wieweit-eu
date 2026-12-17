// JIE (kopija NORD) dopuna: Claude/Sonnet izlaz (odgovori/claude[_ua]/<šifra>.txt) → uklanjanje duplikata prema bazi (sonnet/baza.json) i unutar pitanja,
// izbacivanje (izbaci.json: {šifra: [naziv…]}) → novo.json {šifra: [[naziv, alias…]]}. node spoji.mjs [claude|claude_ua …]
import fs from "node:fs";
const V4 = "C:/B_U_26/wieweit-eu/B_App/_tmp/dopuna_ir/jie";
const izvori = process.argv.slice(2).length ? process.argv.slice(2) : ["claude"];
export const norm = (s) => s.normalize("NFKD").toLowerCase().replace(/\p{M}/gu, "").replace(/ł/g, "l").replace(/ø/g, "o").replace(/æ/g, "ae").replace(/ð/g, "d").replace(/þ/g, "th").replace(/ß/g, "ss").replace(/[^a-z0-9+#]+/g, " ").trim();
const baza = JSON.parse(fs.readFileSync(`${V4}/sonnet/baza.json`, "utf8"));
const ima = new Map();
for (const a of baza) { const s = ima.get(a.frage_code) ?? ima.set(a.frage_code, new Set()).get(a.frage_code); for (const x of [a.name, ...(a.aliase || [])]) s.add(norm(x)); }
const izb = fs.existsSync(`${V4}/ciscenje/izbaci.json`) ? JSON.parse(fs.readFileSync(`${V4}/ciscenje/izbaci.json`, "utf8")) : {};
const out = {}, st = { pred: 0, dup: 0, cir: 0, izb: 0, novo: 0 };
for (const izv of izvori) for (const f of fs.readdirSync(`${V4}/odgovori/${izv}`).filter((f) => /^\d.*\.txt$/.test(f)).sort()) {
  const c = f.slice(0, -4), s = ima.get(c) ?? new Set(), iz = new Set((izb[c] || []).map(norm));
  for (const l of fs.readFileSync(`${V4}/odgovori/${izv}/${f}`, "utf8").split(/\r?\n/)) {
    if (!l.trim()) continue; st.pred++;
    let p = l.split("|").map((x) => x.trim()).filter(Boolean);
    if (/[\u0370-\u04FF]/.test(p[0])) { st.cir++; continue; }   // naziv mora biti latinica (ro); ćirilica/grčki ostaju kao aliasi
    if ((izb[c] || []).includes("*") || iz.has(norm(p[0]))) { st.izb++; continue; }
    if (p.some((x) => s.has(norm(x)))) { st.dup++; continue; }
    const al = [...new Set(p.slice(1).filter((x) => norm(x) !== norm(p[0])))].slice(0, 5);
    for (const x of [p[0], ...al]) s.add(norm(x));
    (out[c] ??= []).push([p[0], ...al]); st.novo++;
  }
}
fs.writeFileSync(`${V4}/ciscenje/novo_${izvori.join("+")}.json`, JSON.stringify(out, null, 0).replace(/\],\"/g, '],\n"'));
console.log(st, Object.keys(out).length, "pitanja");
