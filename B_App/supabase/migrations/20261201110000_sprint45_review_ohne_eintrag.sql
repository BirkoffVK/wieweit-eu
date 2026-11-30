-- Sprint 45 (ispravak, nalaz Kresimira 30. 11. 2026: broj uz „Inhalte“ ne odgovara broju prijava koje se mogu riješiti).
-- Prijava odgovora (answer_reviews) koja čeka odluku, a više nema NIJEDAN upis igrača (answer_entries), ne može se riješiti: ne pokazuju je ni
-- paketi KI-Prüfunga ni „Für dich“, ali je brojač otvorenih broji. Takve prijave nastaju kad nestane vožnja iz koje je upis došao
-- (brisanje računa, „Tag zurücksetzen“, brisanje detalja starijih od 15 dana kad prijava više ne čeka …). 30. 11. 2026: 21 takva.
--   1. Okidač: kad nestane zadnji upis prijave koja još čeka, nestaje i prijava (nema igrača na kojeg bi se odluka odnosila).
--      Riješene prijave (heute / dauerhaft / alias / falsch) ostaju – one su odluke, ne posao.
--   2. Čišćenje postojećih prijava bez upisa.
-- Greška u okidaču nikad ne sprječava brisanje upisa (vlastiti blok exception → fortschritt_fehler).
-- Pokretanje: Supabase → SQL Editor → cijela datoteka → Run (ponovno pokretanje je bezopasno).

create or replace function public.review_trg_ohne_eintrag()
returns trigger
language plpgsql security definer set search_path = ''
as $$
begin
  begin
    delete from public.answer_reviews r
     where r.id = old.review_id and r.status = 'pending'
       and not exists (select 1 from public.answer_entries e where e.review_id = r.id);
  exception when others then
    perform public.fs_fehler(null, 'review ohne eintrag ' || old.review_id, sqlerrm);
  end;
  return null;
end;
$$;
revoke all on function public.review_trg_ohne_eintrag() from public, anon, authenticated;

drop trigger if exists review_ohne_eintrag on public.answer_entries;
create trigger review_ohne_eintrag after delete on public.answer_entries
  for each row execute function public.review_trg_ohne_eintrag();

-- čišćenje (jednom): prijave koje čekaju, a nemaju nijedan upis
delete from public.answer_reviews r
 where r.status = 'pending'
   and not exists (select 1 from public.answer_entries e where e.review_id = r.id);

-- provjera (stupac mit_eintrag = false više se ne smije pojaviti):
--   select o.country, (r.vorschlag is not null) as mit_vorschlag,
--          exists (select 1 from public.answer_entries e where e.review_id = r.id) as mit_eintrag, count(*)
--     from public.answer_reviews r join public.daily_offers o on o.id = r.daily_offer_id
--    where r.status = 'pending' group by 1, 2, 3 order by 1, 2, 3;
