-- Kresimir 12. 12. 2026: engleske varijante dobivaju vlastite oznake jezika sadržaja (kao at / chd / chf / chi):
-- en-US → us, en-AU → au, en-CA → cae; Kanada kao Švicarska: osnovni cae + dodatni caf (francuski, sadržaj radi druga sesija).
-- Razlog: duel bira pitanja po jeziku (duell_quelle_jezik) – sa zajedničkim 'en' duel UK-a miješao je pitanja en-US / en-AU / en-CA.
-- en ostaje jezik en-GB. Sučelje ostaje en-US / en-AU / en-CA / fr-CA. Jedna transakcija.
begin;
set local statement_timeout = '20min';

-- jezici sadržaja; oznake uređaja prelaze s en / fr na nove (uređaj en-US bez američke igre i dalje dobiva igru na 'en' – igra_fuer_geraet)
insert into public.jezici (kod, naziv, ui_sprache, geraet, reihenfolge, lernen)
select x.kod, x.naziv, x.ui, array[x.ui], (select max(reihenfolge) from public.jezici) + x.n, false
  from (values ('us', 'English (United States)', 'en-US', 1),
               ('au', 'English (Australia)', 'en-AU', 2),
               ('cae', 'English (Canada)', 'en-CA', 3),
               ('caf', 'Français (Canada)', 'fr-CA', 4)) x(kod, naziv, ui, n);
update public.jezici set geraet = array_remove(array_remove(array_remove(geraet, 'en-US'), 'en-AU'), 'en-CA') where kod = 'en';
update public.jezici set geraet = array_remove(geraet, 'fr-CA') where kod = 'fr';

-- skupine
update public.zielgruppen set sprache = 'us' where id = 'en-US';
update public.zielgruppen set sprache = 'au' where id = 'en-AU';
update public.zielgruppen set sprache = 'cae', dodatni_jezici = array['caf'] where id = 'en-CA';

-- Vožnja: pitanja i odgovori skupine na njezinu oznaku
update public.katalog_fragen_text t set sprache = z.sprache
  from public.zielgruppen z where z.id in ('en-US', 'en-AU', 'en-CA') and t.zielgruppe = z.id and t.sprache = 'en';
update public.katalog_antworten_text t set sprache = z.sprache
  from public.zielgruppen z where z.id in ('en-US', 'en-AU', 'en-CA') and t.zielgruppe = z.id and t.sprache = 'en';

-- Duel: pitanja, tekst pitanja, tekstovi opcija
update public.duell_texte t set sprache = z.sprache
  from public.duell_fragen f join public.zielgruppen z on z.id = f.zielgruppe
 where f.zielgruppe in ('en-US', 'en-AU', 'en-CA') and t.code = f.id and t.sprache = 'en';
update public.duell_texte t set sprache = z.sprache
  from public.duell_optionen o join public.duell_fragen f on f.id = o.frage_id join public.zielgruppen z on z.id = f.zielgruppe
 where f.zielgruppe in ('en-US', 'en-AU', 'en-CA') and t.code = o.code and t.sprache = 'en';
update public.duell_fragen f set sprache = z.sprache
  from public.zielgruppen z where f.zielgruppe in ('en-US', 'en-AU', 'en-CA') and z.id = f.zielgruppe and f.sprache = 'en';

-- karta SAD: jezik karte i tekstovi kolodvora
update public.karte set jezik = 'us' where kod = 'US';
update public.netz_texte set sprache = 'us' where karta = 'US' and sprache = 'en';

-- duel: izvor → jezik
create or replace function public.duell_quelle_jezik(p_zielgruppe text)
 returns text
 language sql
 immutable
 set search_path to ''
as $function$
  select case p_zielgruppe
           when 'de-DE' then 'de'
           when 'de-AT' then 'at'
           when 'de-CH' then 'chd'
           when 'hr-HR' then 'hr'
           when 'en-GB' then 'en'
           when 'en-US' then 'us'
           when 'en-AU' then 'au'
           when 'en-CA' then 'cae'
           when 'sr-RS' then 'sr'
           when 'bs-BA' then 'bs'
           else nullif(split_part(p_zielgruppe, '-', 1), '')
         end;
$function$;

-- provjera: nijedan redak en-US / en-AU / en-CA više na 'en'
do $$
begin
  if exists (select 1 from public.duell_fragen where zielgruppe in ('en-US', 'en-AU', 'en-CA') and sprache = 'en')
     or exists (select 1 from public.katalog_fragen_text where zielgruppe in ('en-US', 'en-AU', 'en-CA') and sprache = 'en')
     or exists (select 1 from public.katalog_antworten_text where zielgruppe in ('en-US', 'en-AU', 'en-CA') and sprache = 'en') then
    raise exception 'us/au/cae: ostali retci na en';
  end if;
end $$;

commit;
