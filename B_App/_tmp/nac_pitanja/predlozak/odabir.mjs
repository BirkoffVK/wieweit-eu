// 87-11: Sonnet pregled (<k>/odabir.json) → <k>/sirovo.json (prije toga kopija sirovo_haiku.json)
//   node odabir.mjs <k…>
import fs from "node:fs";

for (const k of process.argv.slice(2)) {
  if (!fs.existsSync(`${k}/sirovo_haiku.json`)) fs.copyFileSync(`${k}/sirovo.json`, `${k}/sirovo_haiku.json`);
  const Q = JSON.parse(fs.readFileSync(`${k}/sirovo_haiku.json`, "utf8"));
  const o = JSON.parse(fs.readFileSync(`${k}/odabir.json`, "utf8"));
  const van = new Set((o.van ?? []).map(Number));
  const out = [];
  let izb = 0, dop = 0;
  Q.forEach((q, i) => {
    if (van.has(i)) return;
    q = { ...q, frage: o.frage?.[i] ?? q.frage, gr: o.gr?.[i] ?? q.gr };
    const x = new Set((o.izbaci?.[i] ?? []).map((n) => n.toLowerCase()));
    q.a = q.a.filter((a) => !x.has(a.n.toLowerCase()) || (izb++, false));
    const ima = new Set(q.a.map((a) => a.n.toLowerCase()));
    for (const [n, al, b] of o.dopuna?.[i] ?? []) if (!ima.has(n.toLowerCase())) { q.a.push({ n, al: al ?? "", b: +b || 3, j: false }); ima.add(n.toLowerCase()); dop++; }
    out.push(q);
  });
  fs.writeFileSync(`${k}/sirovo.json`, JSON.stringify(out, null, 1));
  console.log(`${k}: ${Q.length} → ${out.length} pitanja · izbačeno ${izb} · dopuna ${dop}`);
}
