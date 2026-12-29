import fs from 'node:fs';const P=Object.fromEntries(JSON.parse(fs.readFileSync('posao.json','utf8')).map(x=>[x.id,x]));const rows=[];
const J=fs.readdirSync('ulaz').map(f=>f.replace('.tsv',''));
for(const s of J)for(const l of fs.readFileSync(`izlaz/${s}.tsv`,'utf8').replace(/^\uFEFF/,'').split(/\r?\n/).filter(Boolean)){const[id,n,t]=l.split('\t').map(x=>x.trim());const p=P[id];if(!p||!t)throw new Error(s+' '+id);
 rows.push({o:p.id,m:p.mx_id,s,n:n===p.name?'':n,t})}
if(rows.length!==57*36)throw new Error('redaka '+rows.length);
const d=JSON.stringify(rows);if(d.includes('$j$'))throw 1;
const F='C:/B_U_26/wieweit-eu/B_App/supabase/migrations/20261228123000_ko_na_kolodvori_meksika_prijevodi.sql';
fs.writeFileSync(F,`-- 28. 12. 2026 (Krešimir): 57 meksičkih kolodvora karte KO-NA – nazivi i opisi na 36 jezika (dosad samo es). Isti prijevodi i na karti MX.
-- Izvor: tekst s karte MX (mxs); prijevod Sonnet agenti, pregled Claude. Upisuje samo što nedostaje; postojeći opis i naziv ostaju.
begin;
create temp table _p on commit drop as select * from jsonb_to_recordset($j$${d}$j$::jsonb) as x(o text, m text, s text, n text, t text);
insert into public.netz_texte (karta, ort, sprache, name, gruss, text, qa)
select z.karta, z.ort, p.s, nullif(p.n, ''), '', p.t, 'ki'
  from _p p cross join lateral (values ('KO-NA', p.o), ('MX', p.m)) z(karta, ort)
  join public.netz_orte o on o.karta = z.karta and o.id = z.ort
on conflict (karta, ort, sprache) do update
  set text = case when coalesce(btrim(public.netz_texte.text), '') = '' then excluded.text else public.netz_texte.text end,
      name = coalesce(nullif(btrim(public.netz_texte.name), ''), excluded.name), geaendert = now()
  where coalesce(btrim(public.netz_texte.text), '') = '' or (nullif(btrim(public.netz_texte.name), '') is null and excluded.name is not null);
do $m$ begin
  if exists (select 1 from public.netz_orte o cross join (select distinct s from _p) j
              where o.karta = 'KO-NA' and o.aktiv
                and not exists (select 1 from public.netz_texte t where t.karta = o.karta and t.ort = o.id and t.sprache = j.s and coalesce(btrim(t.text), '') <> '')) then
    raise exception 'na KO-NA još fali neki opis';
  end if;
end $m$;
commit;
`);console.log(rows.length,fs.statSync(F).size);
