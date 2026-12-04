-- Sprint 61-06 (odluke Kresimira 3./4. 12. 2026): testni podaci iz admina (Betrieb › Testdaten) – bez skripti na računalu.
-- ~300 igrača (registrirani + gosti) koji voze zadnjih 30 dana, Freundesligen, dueli; Kresimirov račun (admin koji pokreće) u svemu.
-- Izvodi Edge Function fahrt, radnja „testdaten“ (koraci: spieler → tag po tag → ligen → duelle → fortschritt; loeschen u dijelovima).
--   testdaten_spieler    – popis testnih igrača i njihove osobine (ponovljivo); brisanje igrača briše i redak
--   testdaten_als_gast   – testni igrač postaje gost (kao signInAnonymously) – samo korisnici s user_metadata.testdaten
--   admin_testdaten_stand – pregled za admin
-- Testne vožnje pravih računa nose oznaku hin_result.testdaten = true (briše ih „Testdaten löschen“).
-- Zamjenjuje web/scripts/testdaten.mjs i supabase/testdaten/testdaten_hilfe.sql (arhiva).
-- Pokretanje: Supabase → SQL Editor → cijela datoteka → Run (ponovno pokretanje je bezopasno).

create table if not exists public.testdaten_spieler (
  user_id  uuid primary key references auth.users (id) on delete cascade,
  nr       text not null unique,            -- r001 … registrirani, g001 … gosti
  gast     boolean not null,
  neigung  numeric not null,                -- sklonost rijetkom odgovoru (1,5 … 6)
  aktiv    numeric not null,                -- vjerojatnost vožnje u danu
  ab       date not null,                   -- od kada igra
  angelegt timestamptz not null default now()
);
comment on table public.testdaten_spieler is 'Sprint 61-06: testni igrači (admin › Testdaten); brisanje računa briše redak';
alter table public.testdaten_spieler enable row level security;
revoke all on public.testdaten_spieler from anon, authenticated;
grant select, insert, update, delete on public.testdaten_spieler to service_role;

create or replace function public.testdaten_als_gast(p_ids uuid[])
returns integer
language plpgsql security definer set search_path = public, auth
as $$
declare
  n integer;
begin
  update auth.users u
     set is_anonymous = true,
         email = null,
         email_confirmed_at = null,
         raw_app_meta_data = jsonb_build_object('provider', 'anonymous', 'providers', jsonb_build_array('anonymous'))
   where u.id = any (p_ids)
     and coalesce(u.raw_user_meta_data ->> 'testdaten', '') = 'true';
  get diagnostics n = row_count;
  delete from auth.identities i
   where i.user_id = any (p_ids)
     and exists (select 1 from auth.users u where u.id = i.user_id and coalesce(u.raw_user_meta_data ->> 'testdaten', '') = 'true');
  return n;
end;
$$;
revoke all on function public.testdaten_als_gast(uuid[]) from public, anon, authenticated;
grant execute on function public.testdaten_als_gast(uuid[]) to service_role;

create or replace function public.admin_testdaten_stand()
returns jsonb
language plpgsql stable security definer set search_path = ''
as $$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return jsonb_build_object(
    'heute', public.game_today(),
    'registriert', (select count(*) from public.testdaten_spieler where not gast),
    'gaeste', (select count(*) from public.testdaten_spieler where gast),
    'fahrten', (select count(*) from public.journeys j join public.testdaten_spieler t on t.user_id = j.owner_id),
    'meine_fahrten', (select count(*) from public.journeys j where j.owner_id = (select auth.uid()) and j.hin_result ->> 'testdaten' = 'true'),
    'von', (select min(o.game_date) from public.journeys j join public.testdaten_spieler t on t.user_id = j.owner_id join public.daily_offers o on o.id = j.daily_offer_id),
    'bis', (select max(o.game_date) from public.journeys j join public.testdaten_spieler t on t.user_id = j.owner_id join public.daily_offers o on o.id = j.daily_offer_id),
    'ligen', (select count(*) from public.ligen l join public.testdaten_spieler t on t.user_id = l.besitzer),
    'duelle', (select count(*) from public.duelle d
                where exists (select 1 from public.testdaten_spieler t where t.user_id in (d.spieler_a, d.spieler_b))));
end;
$$;
revoke all on function public.admin_testdaten_stand() from public, anon;
grant execute on function public.admin_testdaten_stand() to authenticated;

notify pgrst, 'reload schema';

-- nakon brisanja testnih igrača: prijave za pregled bez ijednog upisa (bile su samo testne) i rang u duelu bez ijednog završenog duela
create or replace function public.testdaten_aufraeumen()
returns jsonb
language plpgsql security definer set search_path = ''
as $$
declare
  v_rev int;
  v_rang int;
begin
  with weg as (
    delete from public.answer_reviews r
     where not exists (select 1 from public.answer_entries e where e.review_id = r.id)
    returning r.id)
  select count(*) into v_rev from weg;
  with weg as (
    delete from public.duell_wertung w
     where not exists (select 1 from public.duelle d where d.status = 'beendet' and w.user_id in (d.spieler_a, d.spieler_b))
    returning w.user_id)
  select count(*) into v_rang from weg;
  return jsonb_build_object('prijave', v_rev, 'rang', v_rang);
end;
$$;
revoke all on function public.testdaten_aufraeumen() from public, anon, authenticated;
grant execute on function public.testdaten_aufraeumen() to service_role;

notify pgrst, 'reload schema';

-- 61-06 (dopuna): pitanja za testne duele – aktivna prava pitanja (bez testnih), najviše p_pro_thema po temi (slučajno)
create or replace function public.testdaten_duell_fragen(p_spiel text, p_pro_thema int default 400)
returns jsonb   -- jedan JSON niz (ne redci): PostgREST ograničava broj redaka odgovora
language sql stable security definer set search_path = ''
as $$
  select coalesce(jsonb_agg(jsonb_build_object('id', x.id, 'thema', x.thema, 'bereich', x.bereich, 'antworten', x.antworten)), '[]'::jsonb)
    from (select f.id, coalesce(f.thema, f.bereich) as thema, f.bereich, f.antworten,
                 row_number() over (partition by coalesce(f.thema, f.bereich) order by random()) as rn
            from public.duell_fragen f
           where f.liga = p_spiel and f.aktiv and not f.test) x
   where x.rn <= p_pro_thema;
$$;
revoke all on function public.testdaten_duell_fragen(text, int) from public, anon, authenticated;
grant execute on function public.testdaten_duell_fragen(text, int) to service_role;

notify pgrst, 'reload schema';

-- 61-06 (dopuna): duel-pitanja iz Duell-mastera (npm run supabase:duell) – na kraju upisa neaktivno postaje sve što nije iz mastera
-- (stari YAML paketi, testna pitanja). Zamjenjuje poziv duell_fragen_deaktivieren(81.000 ID-ova), koji bi bio prespor.
create or replace function public.duell_fragen_nur_quelle(p_quelle text)
returns jsonb
language plpgsql security definer set search_path = public
as $$
declare
  n_aus integer := 0;
begin
  update public.duell_fragen set aktiv = false where aktiv and coalesce(quelle, '') <> p_quelle;
  get diagnostics n_aus = row_count;
  return jsonb_build_object('deaktiviert', n_aus,
    'aktiv_pro_bereich', (select jsonb_object_agg(t, n) from (
       select coalesce(thema, bereich) t, count(*) n from public.duell_fragen where aktiv group by 1) x));
end;
$$;
revoke all on function public.duell_fragen_nur_quelle(text) from public, anon, authenticated;
grant execute on function public.duell_fragen_nur_quelle(text) to service_role;

notify pgrst, 'reload schema';
