-- Sprint 65-07a (Kresimir 5. 12. 2026: sav sadržaj na jeziku igrača): tekst Erfolga s rezervom jezika.
-- Dosad: samo točan jezik (hr-HR), inače njemačka osnova – de-AT, de-CH, bs-BA, sr-ME … nisu dobili postojeći prijevod osnove.
-- Sada, za svako polje posebno (name, text, text_eins, hinweis):
--   1. točan jezik  2. lanac osnove iz ui_sprachen.basis (de-AT → de-DE, varijanta → osnova)  3. isti jezik bez zemlje (hr-* za hr-BA)
--   4. osnova Erfolga (erfolg_familien)
-- Izvor: 20261129120000_sprint44_09_erfolg_texte.sql (erfolg_text) – isti potpis, svi pozivi ostaju.
-- Pokretanje: Supabase → SQL Editor → cijela datoteka → Run (ponovno pokretanje je bezopasno).

create or replace function public.erfolg_text(p_familie text, p_sprache text, p_feld text)
returns text language sql stable security definer set search_path = ''
as $$
  with recursive kette(code, n) as (
    select p_sprache, 0
    union all
    select s.basis, k.n + 1
      from kette k join public.ui_sprachen s on s.code = k.code
     where s.basis is not null and k.n < 4
  ),
  kand as (
    select x.*, coalesce((select min(k.n) from kette k where k.code = x.sprache), 10) as rang
      from public.erfolg_texte x
     where x.familie = p_familie
       and (x.sprache in (select k.code from kette k) or left(x.sprache, 2) = left(p_sprache, 2))
  )
  select case p_feld
           when 'name' then coalesce((select k.name from kand k where k.name is not null order by k.rang, k.sprache limit 1), f.name)
           when 'text' then coalesce((select k.text from kand k where k.text is not null order by k.rang, k.sprache limit 1), f.text)
           when 'text_eins' then coalesce((select k.text_eins from kand k where k.text_eins is not null order by k.rang, k.sprache limit 1), f.text_eins)
           when 'hinweis' then coalesce((select k.hinweis from kand k where k.hinweis is not null order by k.rang, k.sprache limit 1), f.hinweis)
         end
    from public.erfolg_familien f
   where f.id = p_familie
$$;

-- provjera: select public.erfolg_text(id, 'de-AT', 'name'), public.erfolg_text(id, 'hr-BA', 'name') from public.erfolg_familien limit 5;
