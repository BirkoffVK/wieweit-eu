-- Provjera naziva kolodvora (23. 12. 2026): svi nazivi na jeziku i u pismu igrača. Pokretanje (iz B_App/web):
--   npx supabase db query --remote --read-only -f "C:/B_U_26/wieweit-eu/B_App/tools/nazivi_provjera.sql"
-- 1) praznine: karta × jezik × kolodvor bez naziva na tom jeziku, a izvorni naziv je u drugom pismu – mora biti 0
--    (nova karta ili novi kolodvor: dopuniti po A_Doku/AC_Sprint/Sprint-103/103_Nazivi_kolodvora_pisma.md)
with jez(l, pismo) as (values ('az','lat'),('bg','cyr'),('bs','lat'),('cs','lat'),('da','lat'),('de','lat'),('el','grc'),('en','lat'),('es','lat'),('et','lat'),('fi','lat'),('fr','lat'),('ga','lat'),('hr','lat'),('hu','lat'),('hy','arm'),('is','lat'),('it','lat'),('ka','geo'),('lt','lat'),('lv','lat'),('mk','cyr'),('mt','lat'),('nb','lat'),('nl','lat'),('pl','lat'),('pt','lat'),('ro','lat'),('ru','cyr'),('sk','lat'),('sl','lat'),('sq','lat'),('sr','lat'),('sv','lat'),('tr','lat'),('uk','cyr')),
st as (
  select o.karta, o.id, o.name, o.wikidata,
    case when o.name ~ '[\u0400-\u04FF]' then 'cyr' when o.name ~ '[\u0370-\u03FF]' then 'grc' when o.name ~ '[\u10A0-\u10FF]' then 'geo' when o.name ~ '[\u0530-\u058F]' then 'arm' else 'lat' end as pismo
    from public.netz_orte o join public.karte k on k.kod = o.karta where o.aktiv and k.aktiv
),
gap as (
  select st.karta, j.l, st.id, st.wikidata from st cross join jez j
   where st.pismo <> j.pismo
     and not exists (select 1 from public.netz_texte x where x.karta = st.karta and x.ort = st.id and x.sprache = j.l and nullif(btrim(x.name), '') is not null)
)
select count(*) praznina, count(distinct (karta, id)) kolodvora, count(distinct id) razl_kolodvora,
  count(*) filter (where exists (select 1 from public.netz_texte y where y.ort = gap.id and y.sprache = gap.l and nullif(btrim(y.name), '') is not null)) ima_drugdje,
  count(*) filter (where wikidata is null) bez_q,
  (select string_agg(l || ':' || n, ' ' order by n desc) from (select l, count(*) n from gap group by l) a) po_jeziku
from gap;

-- 2) revizija: naziv u pismu svog jezika, ćirilični jezici samo slovima svoje azbuke, bez zagrada
--    (dopuštene iznimke: „S:t Michel“ (sv), „Дробета – Турну Северин“ (bg))
with n as (
  select x.karta, x.ort, x.sprache, x.name,
    case when x.name ~ '[\u0400-\u04FF]' then 'cyr' when x.name ~ '[\u0370-\u03FF\u1F00-\u1FFF]' then 'grc' when x.name ~ '[\u10A0-\u10FF]' then 'geo' when x.name ~ '[\u0530-\u058F]' then 'arm' else 'lat' end as p,
    case when x.sprache in ('bg','mk','ru','uk') then 'cyr' when x.sprache = 'el' then 'grc' when x.sprache = 'ka' then 'geo' when x.sprache = 'hy' then 'arm' else 'lat' end as z
  from public.netz_texte x join public.netz_orte o on o.karta = x.karta and o.id = x.ort and o.aktiv join public.karte k on k.kod = x.karta and k.aktiv
  where nullif(btrim(x.name), '') is not null
), los as (
  select n.*, case
    when n.p <> n.z then 'pismo'
    when n.sprache = 'mk' and lower(n.name) ~ '[^абвгдѓежзѕијклљмнњопрстќуфхцчџш \-''’.ʼ/]' then 'mk slova'
    when n.sprache = 'bg' and lower(n.name) ~ '[^абвгдежзийклмнопрстуфхцчшщъьюя \-''’.ʼ/]' then 'bg slova'
    when n.sprache = 'ru' and lower(n.name) ~ '[^абвгдеёжзийклмнопрстуфхцчшщъыьэюя \-''’.ʼ/]' then 'ru slova'
    when n.sprache = 'uk' and lower(n.name) ~ '[^абвгґдеєжзиіїйклмнопрстуфхцчшщьюя \-''’.ʼ/]' then 'uk slova'
    when n.name ~ '[()\[\];:]' then 'znakovi'
  end as razlog from n
)
select (select count(*) from n) svih,
       (select count(*) from los where razlog is not null) losih,
       (select jsonb_agg(jsonb_build_array(karta, ort, sprache, name, razlog)) from (select * from los where razlog is not null order by razlog, sprache limit 400) x) primjeri;
