-- Sprint 63-03b (odluke Kresimira 4. 12. 2026): statistika odgovora po šifri.
-- Nalaz: bodovanje vožnje NE koristi statistiku igrača (45-P4: uvijek rijetkost s popisa) – answer_daily_stats služi samo za prikaz
-- („Im Vergleich“, udio istog odgovora, Reisen, znanje igrača). Dan pripada jednoj igri = jednom jeziku, pa je unutar dana tekst odgovora
-- 1 : 1 sa šifrom. Zato: ključ brojanja ostaje (preračun se ne mijenja), a svaki redak statistike dobiva šifru odgovora –
-- pregledi preko dana i jezika (znanje igrača, admin, buduće igre na drugim jezicima) rade po šifri.
--   answer_daily_stats.antwort_kod – puni okidač pri svakom upisu / promjeni (stats_berechnen, apply_recalc, brojači); dopuna postojećih redaka
-- Odgovor priznat u moderaciji („dauerhaft“) dobiva šifru tek u 63-05 (do tada antwort_kod prazan).
-- Pokretanje: Supabase → SQL Editor → cijela datoteka → Run (ponovno pokretanje je bezopasno).

begin;

alter table public.answer_daily_stats add column if not exists antwort_kod text;
comment on column public.answer_daily_stats.antwort_kod is 'Sprint 63-03b: šifra odgovora (Katalog GG.PP.QQ_NNN) – ista u svakom jeziku';
create index if not exists answer_daily_stats_kod_idx on public.answer_daily_stats (antwort_kod) where antwort_kod is not null;

-- šifra iz dana igre (puni dan: antworten[].k po nazivu ili aliasu), inače po nazivu iz Kataloga
create or replace function public.answer_daily_stats_kod()
returns trigger
language plpgsql security definer set search_path = ''
as $$
begin
  select a ->> 'k' into new.antwort_kod
    from public.daily_offer_content c
    cross join lateral jsonb_array_elements(c.full_day -> 'fragen') q
    cross join lateral jsonb_array_elements(q -> 'antworten') a
   where c.daily_offer_id = new.daily_offer_id and q ->> 'id' = new.question_id
     and (a ->> 'n' = new.canonical or (a -> 'a') ? new.canonical)
   order by (a ->> 'n' = new.canonical) desc
   limit 1;
  if new.antwort_kod is null and new.question_id like 'kat\_%' then
    new.antwort_kod := public.katalog_antwort_kod(new.question_id, new.canonical);
  end if;
  return new;
end;
$$;
drop trigger if exists answer_daily_stats_kod on public.answer_daily_stats;
create trigger answer_daily_stats_kod before insert or update of canonical, question_id on public.answer_daily_stats
  for each row execute function public.answer_daily_stats_kod();

commit;

-- dopuna postojećih redaka (okidač izračuna šifru)
update public.answer_daily_stats set canonical = canonical where antwort_kod is null;

-- provjera: select count(*) as redaka, count(antwort_kod) as s_kodom from public.answer_daily_stats;
