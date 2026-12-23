with jez(l, pismo) as (values ('az','lat'),('bg','cyr'),('bs','lat'),('cs','lat'),('da','lat'),('de','lat'),('el','grc'),('en','lat'),('es','lat'),('et','lat'),('fi','lat'),('fr','lat'),('ga','lat'),('hr','lat'),('hu','lat'),('hy','arm'),('is','lat'),('it','lat'),('ka','geo'),('lt','lat'),('lv','lat'),('mk','cyr'),('mt','lat'),('nb','lat'),('nl','lat'),('pl','lat'),('pt','lat'),('ro','lat'),('ru','cyr'),('sk','lat'),('sl','lat'),('sq','lat'),('sr','lat'),('sv','lat'),('tr','lat'),('uk','cyr')),
st as (
  select o.karta, o.id, o.name, o.wikidata,
    case when o.name ~ '[\u0400-\u04FF]' then 'cyr' when o.name ~ '[\u0370-\u03FF]' then 'grc' when o.name ~ '[\u10A0-\u10FF]' then 'geo' when o.name ~ '[\u0530-\u058F]' then 'arm' else 'lat' end as pismo
    from public.netz_orte o join public.karte k on k.kod = o.karta where o.aktiv and k.aktiv
),
gap as (
  select st.karta, j.l, st.id, st.wikidata, st.name, st.pismo from st cross join jez j
   where st.pismo <> j.pismo
     and not exists (select 1 from public.netz_texte x where x.karta = st.karta and x.ort = st.id and x.sprache = j.l and nullif(btrim(x.name), '') is not null)
)
select jsonb_agg(jsonb_build_array(gap.karta, gap.l, gap.id, gap.wikidata, gap.name)) g from gap;