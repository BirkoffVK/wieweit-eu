-- Wie weit? – Sprint 23: sponzorska mjesta na vozilima.
-- Odluke Kresimira 23. 11. 2026 (A_Doku/AC_Sprint/23_Sprint_Sponzori_Vozila.md):
--   - mjesto = jedno vozilo u jednoj ligi (Bundesliga 8, svaka Regio liga 8); razine Bahnpunkte bez sponzora
--   - vidi se nakon odgovora, u Tagesbilanzu, u legendi i u Fahrtenbuchu (ne u tekstu za dijeljenje, ne u duelu)
--   - logo + ime + „Anzeige“; klik otvara stranicu sponzora; slobodno mjesto: „Dein Logo hier? Sponsor werden“
--     (samo Tagesbilanz i legenda, prekidač)
--   - unos: content/sponsoren.yaml + logo u web/public/sponsoren/ → npm run supabase:sponsoren (+ deploy)
--   - prikazi se broje na serveru iz vožnji (vozilo po pitanju), klikovi kao zbroj po danu – bez praćenja igrača
--   - **povijest ostaje**: vožnja od 23. 11. sa Schnellzugom pokazuje sponzora toga dana zauvijek. Zato se zakup nikad
--     ne briše (samo `storniert` / `archiv_ausblenden`), a kod započetog zakupa ne mijenjaju se igra, vozilo, početak ni logo.
-- Pokrenuti NAKON 20261124100000_sprint22_statistik.sql.

create table if not exists public.sponsor_buchungen (
  id text primary key check (id ~ '^[a-z0-9][a-z0-9-]{2,60}$'),
  spiel text not null references public.spiele (id),
  fahrzeug text not null,                    -- id iz content/regeln.yaml (zu_fuss … flugzeug, rakete)
  name text not null check (char_length(btrim(name)) between 2 and 60),
  url text check (url is null or url ~ '^https://'),
  logo text not null check (logo ~ '^[A-Za-z0-9._-]+\.(svg|png|webp|jpg|jpeg)$'),  -- datoteka u web/public/sponsoren/
  logo_hash text,                            -- sha256 datoteke: logo se kod započetog zakupa ne smije promijeniti
  von date not null,
  bis date not null,
  archiv_ausblenden boolean not null default false,   -- nakon isteka ne prikazivati u starim vožnjama
  storniert boolean not null default false,           -- greška / otkazano prije početka: ne vrijedi nikad
  test boolean not null default false,
  erstellt timestamptz not null default now(),
  aktualisiert timestamptz not null default now(),
  check (bis >= von)
);
create index if not exists sponsor_buchungen_slot_idx on public.sponsor_buchungen (spiel, fahrzeug, von);

create table if not exists public.sponsor_klicks (
  buchung_id text not null references public.sponsor_buchungen (id),
  datum date not null,
  anzahl integer not null default 0,
  primary key (buchung_id, datum)
);

create table if not exists public.sponsor_konfig (
  id smallint primary key default 1 check (id = 1),
  frei_hinweis boolean not null default true,         -- „Dein Logo hier? Sponsor werden“
  kontakt_url text,
  fahrzeuge text[] not null default '{}',             -- redoslijed iz regeln.yaml (za ponudu slobodnih mjesta)
  aktualisiert timestamptz not null default now()
);
insert into public.sponsor_konfig (id) values (1) on conflict (id) do nothing;

-- prikazi vozila po danu i igri (iz vožnji; noćni snimak uz statistik_tag)
create table if not exists public.statistik_fahrzeug_tag (
  datum date not null,
  spiel text not null,
  fahrzeug text not null,
  anzeigen integer not null,
  primary key (datum, spiel, fahrzeug)
);

alter table public.sponsor_buchungen enable row level security;
alter table public.sponsor_klicks enable row level security;
alter table public.sponsor_konfig enable row level security;
alter table public.statistik_fahrzeug_tag enable row level security;
revoke all on public.sponsor_buchungen, public.sponsor_klicks, public.sponsor_konfig, public.statistik_fahrzeug_tag
  from anon, authenticated;
grant all on public.sponsor_buchungen, public.sponsor_klicks, public.sponsor_konfig, public.statistik_fahrzeug_tag
  to service_role;

-- ───────── prikazi ─────────
-- prikaz = igrač je u službenoj vožnji dobio to vozilo (vidi ga nakon odgovora i u Tagesbilanzu)
create or replace function public.statistik_fahrzeuge_werte(p_d date)
returns table (spiel text, fahrzeug text, anzeigen integer)
language sql stable security definer set search_path = ''
as $$
  select o.country, a.vehicle, count(*)::integer
    from public.journey_answers a
    join public.journeys j on j.id = a.journey_id
    join public.daily_offers o on o.id = j.daily_offer_id
   where j.superseded_at is null and o.game_date = p_d and a.vehicle is not null and a.answer_index is not null
   group by o.country, a.vehicle
$$;

create or replace function public.statistik_fahrzeuge_berechnen(p_d date)
returns integer
language plpgsql security definer set search_path = ''
as $$
declare n integer;
begin
  delete from public.statistik_fahrzeug_tag where datum = p_d;
  insert into public.statistik_fahrzeug_tag (datum, spiel, fahrzeug, anzeigen)
  select p_d, w.spiel, w.fahrzeug, w.anzeigen from public.statistik_fahrzeuge_werte(p_d) w;
  get diagnostics n = row_count;
  return n;
end;
$$;

-- Sprint 22 snimak dana sada sprema i prikaze vozila (noćni posao i „Zeitraum neu berechnen“ ostaju isti)
create or replace function public.statistik_tag_berechnen(p_d date)
returns integer
language plpgsql security definer set search_path = ''
as $$
declare
  r record;
  n integer := 0;
begin
  insert into public.statistik_tag (datum, spiel, werte, berechnet)
  values (p_d, 'alle', public.statistik_tag_werte(p_d, 'alle'), now())
  on conflict (datum, spiel) do update set werte = excluded.werte, berechnet = excluded.berechnet;
  n := 1;
  for r in select distinct o.country from public.daily_offers o where o.game_date = p_d loop
    insert into public.statistik_tag (datum, spiel, werte, berechnet)
    values (p_d, r.country, public.statistik_tag_werte(p_d, r.country), now())
    on conflict (datum, spiel) do update set werte = excluded.werte, berechnet = excluded.berechnet;
    n := n + 1;
  end loop;
  perform public.statistik_fahrzeuge_berechnen(p_d);
  return n;
end;
$$;

-- ───────── uvoz iz content/sponsoren.yaml (npm run supabase:sponsoren, tajni ključ) ─────────
-- p = { konfig: {frei_hinweis, kontakt_url, fahrzeuge[]}, buchungen: [...], ohne_test: bool }
-- Pravila: ništa se ne briše; zakup koji nedostaje u YAML-u = greška (osim testnih – oni se storniraju);
-- započeti zakup (von <= danas): igra, vozilo, početak i logo (hash) se ne mijenjaju; zakupi istog mjesta se ne preklapaju.
create or replace function public.sponsoren_laden(p jsonb)
returns jsonb
language plpgsql security definer set search_path = ''
as $$
declare
  v_heute date := public.game_today();
  v_ohne_test boolean := coalesce((p->>'ohne_test')::boolean, false);
  b jsonb;
  alt public.sponsor_buchungen;
  fehler text[] := '{}';
  v_neu integer := 0; v_geaendert integer := 0; v_gleich integer := 0; v_storniert integer := 0;
  ids text[] := '{}';
  x record;
begin
  -- konfiguracija
  update public.sponsor_konfig set
    frei_hinweis = coalesce((p->'konfig'->>'frei_hinweis')::boolean, true),
    kontakt_url = nullif(p->'konfig'->>'kontakt_url', ''),
    fahrzeuge = coalesce((select array_agg(v order by o) from jsonb_array_elements_text(p->'konfig'->'fahrzeuge') with ordinality t(v, o)), '{}'),
    aktualisiert = now()
   where id = 1;

  -- provjera prije upisa
  for b in select * from jsonb_array_elements(coalesce(p->'buchungen', '[]'::jsonb)) loop
    if v_ohne_test and coalesce((b->>'test')::boolean, false) then continue; end if;
    ids := ids || (b->>'id');
    select * into alt from public.sponsor_buchungen where id = b->>'id';
    if found and alt.von <= v_heute and not alt.storniert then
      if alt.spiel <> b->>'spiel' or alt.fahrzeug <> b->>'fahrzeug' or alt.von <> (b->>'von')::date
         or alt.logo <> b->>'logo' or coalesce(alt.logo_hash, '') <> coalesce(b->>'logo_hash', '') then
        fehler := fehler || format('%s: zakup je već počeo (%s) – igra, vozilo, početak i logo se ne mijenjaju (novi zakup s novim id-em)', alt.id, alt.von);
      end if;
    end if;
  end loop;
  for x in select id from public.sponsor_buchungen
            where not (id = any (ids)) and not storniert and not test loop
    fehler := fehler || format('%s: postoji u bazi, ali nedostaje u sponsoren.yaml – zakup se ne briše (storniert: true ili archiv_ausblenden: true)', x.id);
  end loop;
  -- preklapanje (novo stanje)
  for x in
    with neu as (
      select e->>'id' id, e->>'spiel' spiel, e->>'fahrzeug' fahrzeug, (e->>'von')::date von, (e->>'bis')::date bis,
             coalesce((e->>'storniert')::boolean, false) storniert
        from jsonb_array_elements(coalesce(p->'buchungen', '[]'::jsonb)) e
       where not (v_ohne_test and coalesce((e->>'test')::boolean, false)))
    select a.id a_id, b2.id b_id from neu a join neu b2
      on a.id < b2.id and a.spiel = b2.spiel and a.fahrzeug = b2.fahrzeug and not a.storniert and not b2.storniert
     and a.von <= b2.bis and b2.von <= a.bis
  loop
    fehler := fehler || format('%s i %s: isto mjesto u istom razdoblju', x.a_id, x.b_id);
  end loop;
  if cardinality(fehler) > 0 then
    return jsonb_build_object('ok', false, 'fehler', to_jsonb(fehler));
  end if;

  -- upis
  for b in select * from jsonb_array_elements(coalesce(p->'buchungen', '[]'::jsonb)) loop
    if v_ohne_test and coalesce((b->>'test')::boolean, false) then continue; end if;
    select * into alt from public.sponsor_buchungen where id = b->>'id';
    if not found then
      insert into public.sponsor_buchungen (id, spiel, fahrzeug, name, url, logo, logo_hash, von, bis, archiv_ausblenden, storniert, test)
      values (b->>'id', b->>'spiel', b->>'fahrzeug', b->>'name', nullif(b->>'url', ''), b->>'logo', b->>'logo_hash',
              (b->>'von')::date, (b->>'bis')::date, coalesce((b->>'archiv_ausblenden')::boolean, false),
              coalesce((b->>'storniert')::boolean, false), coalesce((b->>'test')::boolean, false));
      v_neu := v_neu + 1;
    elsif (alt.spiel, alt.fahrzeug, alt.name, coalesce(alt.url, ''), alt.logo, coalesce(alt.logo_hash, ''), alt.von, alt.bis,
           alt.archiv_ausblenden, alt.storniert, alt.test)
          is distinct from
          (b->>'spiel', b->>'fahrzeug', b->>'name', coalesce(b->>'url', ''), b->>'logo', coalesce(b->>'logo_hash', ''),
           (b->>'von')::date, (b->>'bis')::date, coalesce((b->>'archiv_ausblenden')::boolean, false),
           coalesce((b->>'storniert')::boolean, false), coalesce((b->>'test')::boolean, false)) then
      update public.sponsor_buchungen set spiel = b->>'spiel', fahrzeug = b->>'fahrzeug', name = b->>'name',
             url = nullif(b->>'url', ''), logo = b->>'logo', logo_hash = b->>'logo_hash', von = (b->>'von')::date,
             bis = (b->>'bis')::date, archiv_ausblenden = coalesce((b->>'archiv_ausblenden')::boolean, false),
             storniert = coalesce((b->>'storniert')::boolean, false), test = coalesce((b->>'test')::boolean, false),
             aktualisiert = now()
       where id = alt.id;
      v_geaendert := v_geaendert + 1;
    else
      v_gleich := v_gleich + 1;
    end if;
  end loop;
  -- testni zakupi kojih više nema (ili --ohne-test): storniraju se, ne brišu
  update public.sponsor_buchungen set storniert = true, aktualisiert = now()
   where test and not storniert and not (id = any (ids));
  get diagnostics v_storniert = row_count;

  return jsonb_build_object('ok', true, 'neu', v_neu, 'geaendert', v_geaendert, 'gleich', v_gleich, 'test_storniert', v_storniert);
end;
$$;

-- ───────── igra ─────────
-- svi zakupi igre koji su već počeli (za današnju vožnju i za Fahrtenbuch); igra sama bira zakup po datumu i vozilu
create or replace function public.sponsoren(p_spiel text)
returns jsonb
language sql stable security definer set search_path = ''
as $$
  select jsonb_build_object(
    'frei_hinweis', coalesce((select k.frei_hinweis from public.sponsor_konfig k where k.id = 1), false),
    'kontakt_url', (select k.kontakt_url from public.sponsor_konfig k where k.id = 1),
    'buchungen', coalesce((
      select jsonb_agg(jsonb_build_object('id', b.id, 'fahrzeug', b.fahrzeug, 'name', b.name, 'url', b.url, 'logo', b.logo,
                                          'von', b.von, 'bis', b.bis) order by b.von)
        from public.sponsor_buchungen b
       where b.spiel = p_spiel and not b.storniert and b.von <= public.game_today()
         and not (b.archiv_ausblenden and b.bis < public.game_today())), '[]'::jsonb))
$$;

-- klik na logo: +1 za danas (samo zakup koji danas vrijedi); bez podataka o igraču
create or replace function public.sponsor_klick(p_id text)
returns void
language plpgsql security definer set search_path = ''
as $$
declare v_heute date := public.game_today();
begin
  if not exists (select 1 from public.sponsor_buchungen b
                  where b.id = p_id and not b.storniert and v_heute between b.von and b.bis) then
    return;
  end if;
  insert into public.sponsor_klicks (buchung_id, datum, anzahl) values (p_id, v_heute, 1)
  on conflict (buchung_id, datum) do update set anzahl = public.sponsor_klicks.anzahl + 1;
end;
$$;

-- ───────── admin ─────────
-- zakupi u razdoblju (prikazi i klikovi po danu) + ponuda: svako mjesto (igra × vozilo) s prikazima i zakupom danas
create or replace function public.admin_sponsoren(p_von date, p_bis date)
returns jsonb
language plpgsql security definer set search_path = ''
as $$
declare
  v_heute date := public.game_today();
  v_bis date := least(p_bis, v_heute);
  v_von date := least(p_von, v_bis);
  v_buch jsonb;
  v_angebot jsonb;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if v_bis - v_von > 800 then raise exception 'Zeitraum zu lang (max. 800 Tage)'; end if;

  create temp table if not exists _fz (datum date, spiel text, fahrzeug text, anzeigen integer) on commit drop;
  truncate _fz;
  insert into _fz select s.datum, s.spiel, s.fahrzeug, s.anzeigen from public.statistik_fahrzeug_tag s
   where s.datum between v_von and v_bis and s.datum < v_heute;
  if v_bis = v_heute then
    insert into _fz select v_heute, w.spiel, w.fahrzeug, w.anzeigen from public.statistik_fahrzeuge_werte(v_heute) w;
  end if;

  select coalesce(jsonb_agg(z order by z->>'von', z->>'id'), '[]'::jsonb) into v_buch
    from (
      select jsonb_build_object(
               'id', b.id, 'spiel', b.spiel, 'spiel_name', coalesce(sp.name, b.spiel), 'fahrzeug', b.fahrzeug,
               'name', b.name, 'url', b.url, 'logo', b.logo, 'von', b.von, 'bis', b.bis, 'storniert', b.storniert,
               'test', b.test, 'archiv_ausblenden', b.archiv_ausblenden,
               'tage', coalesce(t.tage, '[]'::jsonb),
               'anzeigen', coalesce(t.anzeigen, 0), 'klicks', coalesce(t.klicks, 0)) z
        from public.sponsor_buchungen b
        left join public.spiele sp on sp.id = b.spiel
        left join lateral (
          select jsonb_agg(jsonb_build_object('datum', d.datum, 'anzeigen', d.anzeigen, 'klicks', d.klicks) order by d.datum) tage,
                 sum(d.anzeigen)::integer anzeigen, sum(d.klicks)::integer klicks
            from (select g::date datum,
                         coalesce((select f.anzeigen from _fz f where f.datum = g::date and f.spiel = b.spiel and f.fahrzeug = b.fahrzeug), 0) anzeigen,
                         coalesce((select k.anzahl from public.sponsor_klicks k where k.buchung_id = b.id and k.datum = g::date), 0) klicks
                    from generate_series(greatest(b.von, v_von), least(b.bis, v_bis), interval '1 day') g) d
        ) t on true
       where b.von <= v_bis and b.bis >= v_von
    ) q;

  -- ponuda: igre koje su u razdoblju imale vožnje × vozila iz konfiguracije
  select coalesce(jsonb_agg(jsonb_build_object(
           'spiel', s.spiel, 'spiel_name', coalesce(sp.name, s.spiel), 'fahrzeug', f.fz,
           'anzeigen', coalesce((select sum(x.anzeigen) from _fz x where x.spiel = s.spiel and x.fahrzeug = f.fz), 0),
           'heute', (select jsonb_build_object('id', b.id, 'name', b.name, 'bis', b.bis) from public.sponsor_buchungen b
                      where b.spiel = s.spiel and b.fahrzeug = f.fz and not b.storniert and v_heute between b.von and b.bis limit 1),
           'naechste', (select jsonb_build_object('id', b.id, 'name', b.name, 'von', b.von) from public.sponsor_buchungen b
                         where b.spiel = s.spiel and b.fahrzeug = f.fz and not b.storniert and b.von > v_heute order by b.von limit 1))
           order by coalesce(sp.reihenfolge, 999), s.spiel, f.o), '[]'::jsonb)
    into v_angebot
    from (select distinct x.spiel from _fz x
          union select distinct b.spiel from public.sponsor_buchungen b where not b.storniert and b.bis >= v_von) s
    cross join lateral unnest((select k.fahrzeuge from public.sponsor_konfig k where k.id = 1)) with ordinality f(fz, o)
    left join public.spiele sp on sp.id = s.spiel;

  return jsonb_build_object('von', v_von, 'bis', v_bis, 'buchungen', v_buch, 'angebot', v_angebot,
                            'konfig', (select to_jsonb(k) - 'id' from public.sponsor_konfig k where k.id = 1));
end;
$$;

revoke execute on function public.statistik_fahrzeuge_werte(date), public.statistik_fahrzeuge_berechnen(date),
  public.sponsoren_laden(jsonb) from public, anon, authenticated;
grant execute on function public.statistik_fahrzeuge_werte(date), public.statistik_fahrzeuge_berechnen(date),
  public.sponsoren_laden(jsonb) to service_role;
revoke execute on function public.sponsoren(text), public.sponsor_klick(text) from public;
grant execute on function public.sponsoren(text), public.sponsor_klick(text) to anon, authenticated, service_role;
revoke execute on function public.admin_sponsoren(date, date) from public, anon;
grant execute on function public.admin_sponsoren(date, date) to authenticated, service_role;

-- povijest prikaza vozila od prvog dana igre do jučer
do $$
declare d date := coalesce((select min(game_date) from public.daily_offers where status <> 'draft'), public.game_today());
begin
  while d < public.game_today() loop
    perform public.statistik_fahrzeuge_berechnen(d);
    d := d + 1;
  end loop;
end $$;
