// praznine (karta, jezik, kolodvor) + Wikidata + agenti (s ispravkama pregleda) → SQL u dijelovima ≤ 0,9 MB
import fs from "node:fs";
const dir = process.argv[2], van = process.argv[3];
const s = fs.readFileSync(dir + "/gap.json", "utf8");
const gap = JSON.parse(s.slice(s.indexOf("{"))).rows[0].g;
const wd = new Map(JSON.parse(fs.readFileSync(dir + "/wikidata_nazivi.json", "utf8")).map(([karta, id, l, n]) => [`${karta}|${id}|${l}`, n]));
const ag = JSON.parse(fs.readFileSync(dir + "/agenti_nazivi.json", "utf8"));
const redci = [];
let bez = 0;
for (const [karta, l, id] of gap) {
  const n = wd.get(`${karta}|${id}|${l}`) ?? ag[l]?.[id];
  if (n) redci.push([karta, id, l, n]);
  else bez++;
}
const q = (x) => `'${String(x).replace(/'/g, "''")}'`;
const glava = (i) => `-- 23. 12. 2026 (Kresimir: nazivi kolodvora ispravni za sve jezike i pisma) – nazivi, korak 3 (dio ${i}):
-- nazivi na jeziku i pismu igrača gdje ih nije bilo: Wikidata, inače Haiku + Sonnet pregled (transkripcija / egzonim). Samo prazni nazivi.
begin;
create temp table _n (karta text, ort text, sprache text, name text) on commit drop;
insert into _n values
`;
const rep = `;
update public.netz_texte t set name = n.name, geaendert = now()
  from _n n where t.karta = n.karta and t.ort = n.ort and t.sprache = n.sprache and nullif(btrim(t.name), '') is null;
insert into public.netz_texte (karta, ort, sprache, name, qa, geaendert)
select n.karta, n.ort, n.sprache, n.name, 'ki', now() from _n n
on conflict (karta, ort, sprache) do nothing;
commit;
`;
let dio = 1, buf = [], vel = 0;
const pisi = () => {
  if (!buf.length) return;
  fs.writeFileSync(`${van}/20261223230300_nazivi_03_dio${String(dio).padStart(2, "0")}.sql`, glava(dio) + buf.join(",\n") + rep);
  dio++; buf = []; vel = 0;
};
for (const r of redci) {
  const t = `(${r.map(q).join(", ")})`;
  if (vel + t.length > 850_000) pisi();
  buf.push(t); vel += t.length + 2;
}
pisi();
console.log("redaka:", redci.length, "bez naziva:", bez, "datoteka:", dio - 1);
