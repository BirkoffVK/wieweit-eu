// Sprint 105-01: tekstovi iz A_Doku/AA_Strategija/Pravne-stranice/{en,de,hr,xx-XX}/ → SQL koji puni NACRT svake stranice u bazi (recht_texte).
// Objavljene verzije se ne diraju: bez nacrta nastaje nova verzija, postojeći nacrt dobiva novi tekst ovih jezika. Bez prepravljanja koda.
// Pokretanje iz B_App: node tools/recht/nacrti.mjs <oznaka vremena, npr. 20261224200100>   → supabase/migrations/<oznaka>_recht_nacrti.sql
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const APP = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "../..");
const IZVOR = path.join(APP, "../A_Doku/AA_Strategija/Pravne-stranice");
const STRANICE = { "01": "impressum", "02": "terms", "03": "privacy", "04": "refunds", "05": "pricing" };
// prijevodi: ime mape = oznaka jezika (fr-FR …)
const PRIJEVODI = fs.readdirSync(IZVOR, { withFileTypes: true }).filter((d) => d.isDirectory() && /^[a-z]{2}-[A-Z]{2}$/.test(d.name)).map((d) => d.name).sort();
const JEZICI = { en: "en-GB", de: "de-DE", hr: "hr-HR", ...Object.fromEntries(PRIJEVODI.map((j) => [j, j])) };
const oznaka = process.argv[2];
if (!/^\d{14}$/.test(oznaka ?? "")) throw new Error("oznaka vremena: 14 znamenki");

const redci = [];
for (const [mapa, jezik] of Object.entries(JEZICI))
  for (const f of fs.readdirSync(path.join(IZVOR, mapa)).sort()) {
    const stranica = STRANICE[f.slice(0, 2)];
    if (!stranica) throw new Error(`nepoznata stranica: ${mapa}/${f}`);
    const tekst = fs.readFileSync(path.join(IZVOR, mapa, f), "utf8").replace(/\r\n/g, "\n").trim();
    if (tekst.includes("$recht$")) throw new Error(f);
    redci.push(`  ('${stranica}', '${jezik}', $recht$${tekst}$recht$)`);
  }
const sql = `-- Pravne stranice: tekst nacrta iz A_Doku/AA_Strategija/Pravne-stranice (tools/recht/nacrti.mjs). Ništa se ne objavljuje; objava je u adminu.
begin;
insert into public.recht_verzije (stranica, verzija)
select s, coalesce((select max(v.verzija) from public.recht_verzije v where v.stranica = s), 0) + 1
  from unnest(array[${Object.values(STRANICE).map((s) => `'${s}'`).join(", ")}]) s
 where not exists (select 1 from public.recht_verzije v where v.stranica = s and v.objavljeno_am is null);
insert into public.recht_texte (stranica, verzija, jezik, tekst)
select x.s, v.verzija, x.j, x.t
  from (values
${redci.join(",\n")}
  ) x (s, j, t)
  join public.recht_verzije v on v.stranica = x.s and v.objavljeno_am is null
on conflict (stranica, verzija, jezik) do update set tekst = excluded.tekst, geaendert = now();
commit;
`;
const cilj = path.join(APP, "supabase/migrations", `${oznaka}_recht_nacrti.sql`);
fs.writeFileSync(cilj, sql);
console.log(`${redci.length} tekstova → ${path.relative(APP, cilj)} (${Math.round(sql.length / 1024)} KB)`);
