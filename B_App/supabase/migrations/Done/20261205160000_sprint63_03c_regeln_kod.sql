-- Sprint 63-03c (odluke Kresimira 4. 12. 2026): moderacija po šifri odgovora.
-- Alias („upis X je odgovor Y“) pokazuje na ŠIFRU ciljnog odgovora → odluka vrijedi za isti odgovor u svakom jeziku
-- (server veže alias uz odgovor po šifri, a ne po nazivu – Edge Function fahrt, frageMitExtras).
--   answer_rules.antwort_kod / answer_reviews.antwort_kod – šifra ciljnog odgovora (alias); puni okidač (Katalog po nazivu i aliasu)
--   answer_rules.sprache – jezik upisa igrača (upis je uvijek na nekom jeziku; sada de)
-- „dauerhaft“ (novi odgovor koji nije na popisu) dobiva šifru tek u 63-05 (dodjela šifre) – do tada antwort_kod prazan.
-- Pokretanje: Supabase → SQL Editor → cijela datoteka → Run (ponovno pokretanje je bezopasno). Zatim deploy funkcije fahrt.

begin;

alter table public.answer_rules add column if not exists antwort_kod text;
alter table public.answer_rules add column if not exists sprache text not null default 'de';
alter table public.answer_reviews add column if not exists antwort_kod text;
comment on column public.answer_rules.antwort_kod is 'Sprint 63-03c: šifra ciljnog odgovora (alias) – odluka vrijedi u svim jezicima';
comment on column public.answer_rules.sprache is 'Sprint 63-03c: jezik upisa igrača iz kojeg je odluka nastala';
comment on column public.answer_reviews.antwort_kod is 'Sprint 63-03c: šifra ciljnog odgovora (alias)';

create or replace function public.regel_kod()
returns trigger
language plpgsql security definer set search_path = ''
as $$
declare
  -- answer_rules ima stupac kind, answer_reviews status (PL/pgSQL ne prihvaća new.<stupac> kojeg u tablici nema – zato preko JSON-a)
  v_art text := coalesce(to_jsonb(new) ->> 'kind', to_jsonb(new) ->> 'status');
begin
  if v_art = 'alias' and new.canonical is not null and new.question_id like 'kat\_%' then
    new.antwort_kod := public.katalog_antwort_kod(new.question_id, new.canonical);
  elsif v_art <> 'dauerhaft' then
    new.antwort_kod := null;   -- falsch / heute / offen: bez ciljnog odgovora (dauerhaft zadržava šifru iz 63-05)
  end if;
  return new;
end;
$$;
drop trigger if exists answer_rules_kod on public.answer_rules;
create trigger answer_rules_kod before insert or update of kind, canonical, question_id on public.answer_rules
  for each row execute function public.regel_kod();
drop trigger if exists answer_reviews_kod on public.answer_reviews;
create trigger answer_reviews_kod before insert or update of status, canonical, question_id on public.answer_reviews
  for each row execute function public.regel_kod();

commit;

-- dopuna postojećih odluka i pregleda (okidač izračuna šifru)
update public.answer_rules set canonical = canonical where kind = 'alias' and antwort_kod is null;
update public.answer_reviews set canonical = canonical where status = 'alias' and antwort_kod is null;

-- provjera: select kind, count(*), count(antwort_kod) as s_kodom from public.answer_rules group by 1;
