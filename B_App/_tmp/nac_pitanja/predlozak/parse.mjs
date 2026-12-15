import fs from "node:fs";
export function parse(dir) {
  const Q = []; let cur = null;
  for (const f of fs.readdirSync(dir).sort()) for (const l of fs.readFileSync(`${dir}/${f}`, "utf8").split(/\r?\n/)) {
    if (!l.trim() || l.startsWith("```")) continue;
    const s = l.split("\t");
    if (s[0] === "Q") { cur = { pod: s[1].trim(), frage: (s[2] ?? "").trim(), gr: (s[3] ?? "").trim(), a: [] }; Q.push(cur); }
    else if (cur && s.length >= 3 && /^[1-5]$/.test(s[2].trim())) cur.a.push({ n: s[0].trim(), al: s[1] ?? "", b: +s[2].trim(), j: (s[3] ?? "").trim() === "J" });
  }
  return Q;
}
