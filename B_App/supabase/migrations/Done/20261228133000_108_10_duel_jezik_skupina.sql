-- 28. 12. 2026 (Krešimir: „uključi sve duele što ima“): jezik duela skupine – popravak prije uključivanja ed_04.
-- Prije je svaka es-… skupina bila 'es', a fr-CAE 'fr': Španjolska i Francuska dobile bi pitanja Latinske Amerike i Québeca, a mxs, ars, cls, cos,
-- pes, ves i caf nisu mogli imati svoj duel. Isto i regije SAD-a, Kanade i Australije (en-USNE …). fr-BE i pt-BR nemaju svoj duel, ostaju fr / pt.
-- Funkcija je immutable i u dva indeksa → indeksi se grade iznova u istoj transakciji.
begin;
set local lock_timeout = '3s';
create or replace function public.duell_quelle_jezik(p_zielgruppe text)
 returns text
 language sql
 immutable
 set search_path to ''
as $function$
  select case
           when p_zielgruppe = 'de-DE' then 'de'
           when p_zielgruppe = 'de-AT' then 'at'
           when p_zielgruppe = 'de-CH' then 'chd'
           when p_zielgruppe ~ '^en-US' then 'us'
           when p_zielgruppe ~ '^en-AU' then 'au'
           when p_zielgruppe ~ '^en-CA' then 'cae'
           when p_zielgruppe = 'fr-CAE' then 'caf'
           when p_zielgruppe in ('es-MX', 'es-MXCA', 'es-GT', 'es-HN', 'es-SV', 'es-NI', 'es-CR', 'es-PA') then 'mxs'
           when p_zielgruppe in ('es-AR', 'es-UY', 'es-PY', 'es-KONUS') then 'ars'
           when p_zielgruppe in ('es-CO', 'es-EC', 'es-ANDI') then 'cos'
           when p_zielgruppe in ('es-PE', 'es-BO') then 'pes'
           when p_zielgruppe = 'es-CL' then 'cls'
           when p_zielgruppe = 'es-VE' then 'ves'
           else nullif(split_part(p_zielgruppe, '-', 1), '')
         end;
$function$;
reindex index public.duell_fragen_jezik_idx;
reindex index public.duell_fragen_jezik_sve_idx;
do $$
begin
  -- jedino fr-BE i pt-BR smiju odstupati od jezika skupine
  if exists (select 1 from public.zielgruppen z where public.duell_quelle_jezik(z.id) is distinct from z.sprache and z.id not in ('fr-BE', 'pt-BR')) then
    raise exception 'jezik skupine se ne slaže';
  end if;
end $$;
commit;
