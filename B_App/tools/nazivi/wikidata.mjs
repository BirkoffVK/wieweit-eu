// nazivi kolodvora (gradova) iz Wikidate: rdfs:label na jezicima igre – za praznine u pismu igrača
import fs from "node:fs";
const dir = process.argv[2];
const s = fs.readFileSync(dir + "/gap.json", "utf8");
const g = JSON.parse(s.slice(s.indexOf("{"))).rows[0].g;
const qs = [...new Set(g.map((x) => x[3]).filter((q) => /^Q\d+$/.test(q ?? "")))];
const JEZ = ["az","bg","bs","cs","da","de","el","en","es","et","fi","fr","ga","hr","hu","hy","is","it","ka","lt","lv","mk","mt","nb","nl","pl","pt","ro","ru","sk","sl","sq","sr","sv","tr","uk"];
const out = {};
for (let i = 0; i < qs.length; i += 150) {
  const dio = qs.slice(i, i + 150);
  const q = `SELECT ?q ?l WHERE { VALUES ?q { ${dio.map((x) => "wd:" + x).join(" ")} } ?q rdfs:label ?l . FILTER(LANG(?l) IN (${JEZ.map((j) => `"${j}"`).join(",")}${`,"sr-el","sr-latn"`})) }`;
  for (let pokusaj = 0; ; pokusaj++) {
    const r = await fetch("https://query.wikidata.org/sparql", { method: "POST", headers: { Accept: "application/sparql-results+json", "Content-Type": "application/x-www-form-urlencoded", "User-Agent": "WieWeit-nazivi/1.0" }, body: new URLSearchParams({ query: q }) });
    if (r.ok) {
      for (const b of (await r.json()).results.bindings) {
        const id = b.q.value.split("/").pop(), lang = b.l["xml:lang"];
        (out[id] ??= {})[lang] = b.l.value;
      }
      break;
    }
    if (pokusaj > 3) throw new Error("wikidata " + r.status);
    await new Promise((ok) => setTimeout(ok, 3000 * (pokusaj + 1)));
  }
  process.stdout.write(`${Math.min(i + 150, qs.length)}/${qs.length} `);
}
fs.writeFileSync(dir + "/wikidata.json", JSON.stringify(out));
console.log("\nQ s nazivima:", Object.keys(out).length);
