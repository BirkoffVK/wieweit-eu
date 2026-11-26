-- Wie weit? – Sprint 37-09 (odluke Kresimira 26. 11. 2026): Partner – prodaja vozila po tjednima iz admina, logo u Storageu,
-- brojke za izvještaje i osnovu za račun (PDF/CSV), Mediadaten.
--   - zakup: tjedna cijena, TKP, jamstvo prikaza (kombinacija po volji), bilješka, logo iz Storagea (logo_url)
--   - tjedan = ponedjeljak–nedjelja (KW); pravila Sprinta 23 ostaju (ništa se ne briše, bez preklapanja, započeti zakup se ne mijenja)
--   - prikaz u vožnji = jednom po odgovoru u službenoj vožnji (kao dosad); prikaz na naslovnici = jednom po igraču, danu i ligi (novo,
--     uz vrstu uređaja mobil/desktop i sat); doseg = različiti igrači; ne broje se admini i označene testne vožnje (hin_result.testdaten)
--   - dnevne brojke od dana −2 upisuju se jednom i više se ne prepisuju (preračun ionako ide samo do dana −1)
--   - završeni zakup (kraj + 2 dana) dobiva zaključan izvještaj (abschluss) – osnova za račun se više ne mijenja
-- Dokument: A_Doku/AC_Sprint/37-09_Sprint_Partner.md. Pokretanje: SQL Editor → Run (nakon 37-08). Idempotentno.

-- ───────────────────────── stupci ─────────────────────────
alter table public.sponsor_buchungen add column if not exists preis_woche numeric(10,2) check (preis_woche is null or preis_woche >= 0);
alter table public.sponsor_buchungen add column if not exists tkp numeric(10,2) check (tkp is null or tkp >= 0);
alter table public.sponsor_buchungen add column if not exists garantie integer check (garantie is null or garantie >= 0);
alter table public.sponsor_buchungen add column if not exists notiz text;
alter table public.sponsor_buchungen add column if not exists logo_url text check (logo_url is null or logo_url ~ '^https://');
alter table public.sponsor_buchungen add column if not exists abschluss jsonb;       -- zaključan izvještaj (kraj + 2 dana)
alter table public.sponsor_buchungen add column if not exists abgeschlossen timestamptz;
alter table public.sponsor_konfig add column if not exists tkp_standard numeric(10,2) check (tkp_standard is null or tkp_standard >= 0);

alter table public.statistik_fahrzeug_tag add column if not exists spieler integer;          -- doseg toga dana
alter table public.statistik_fahrzeug_tag add column if not exists fest boolean not null default false;

-- prikaz naslovnice: jedan redak po igraču, danu i ligi (za doseg kroz razdoblje); briše se s profilom (DSGVO)
create table if not exists public.partner_start (
  datum date not null,
  spiel text not null,
  user_id uuid not null references public.profiles (id) on delete cascade,
  geraet text not null check (geraet in ('mobil', 'desktop')),
  stunde smallint not null check (stunde between 0 and 23),
  primary key (datum, spiel, user_id)
);
create table if not exists public.statistik_start_tag (
  datum date not null,
  spiel text not null,
  spieler integer not null,
  mobil integer not null,
  desktop integer not null,
  stunden integer[] not null,          -- 24 vrijednosti, sat po Berlinu
  fest boolean not null default false,
  primary key (datum, spiel)
);
alter table public.partner_start enable row level security;
alter table public.statistik_start_tag enable row level security;
revoke all on public.partner_start, public.statistik_start_tag from anon, authenticated;
grant all on public.partner_start, public.statistik_start_tag to service_role;

-- ───────────────────────── tko se broji ─────────────────────────
create or replace function public.partner_zaehlt(p_uid uuid)
returns boolean
language sql stable security definer set search_path = ''
as $$
  select not exists (select 1 from public.admins a where a.user_id = p_uid)
$$;

-- ───────────────────────── prikazi u vožnji (dopuna: doseg, bez admina i testnih vožnji) ─────────────────────────
drop function if exists public.statistik_fahrzeuge_werte(date);
create or replace function public.statistik_fahrzeuge_werte(p_d date)
returns table (spiel text, fahrzeug text, anzeigen integer, spieler integer)
language sql stable security definer set search_path = ''
as $$
  select o.country, a.vehicle, count(*)::integer, count(distinct j.owner_id)::integer
    from public.journey_answers a
    join public.journeys j on j.id = a.journey_id
    join public.daily_offers o on o.id = j.daily_offer_id
   where j.superseded_at is null and o.game_date = p_d and a.vehicle is not null and a.answer_index is not null
     and coalesce((j.hin_result->>'testdaten')::boolean, false) = false
     and public.partner_zaehlt(j.owner_id)
   group by o.country, a.vehicle
$$;

create or replace function public.statistik_start_werte(p_d date)
returns table (spiel text, spieler integer, mobil integer, desktop integer, stunden integer[])
language sql stable security definer set search_path = ''
as $$
  select s.spiel, count(*)::integer,
         count(*) filter (where s.geraet = 'mobil')::integer,
         count(*) filter (where s.geraet = 'desktop')::integer,
         array(select count(*) filter (where s2.stunde = h)::integer
                 from generate_series(0, 23) h
                 left join public.partner_start s2 on s2.datum = p_d and s2.spiel = s.spiel
                group by h order by h)
    from public.partner_start s
   where s.datum = p_d
   group by s.spiel
$$;

-- dan −2 i stariji: upisuje se jednom (fest) i više se ne prepisuje
create or replace function public.statistik_fahrzeuge_berechnen(p_d date)
returns integer
language plpgsql security definer set search_path = ''
as $$
declare
  n integer := 0;
  v_fest boolean := p_d <= public.game_today() - 2;
begin
  if not exists (select 1 from public.statistik_fahrzeug_tag where datum = p_d and fest) then
    delete from public.statistik_fahrzeug_tag where datum = p_d;
    insert into public.statistik_fahrzeug_tag (datum, spiel, fahrzeug, anzeigen, spieler, fest)
    select p_d, w.spiel, w.fahrzeug, w.anzeigen, w.spieler, v_fest from public.statistik_fahrzeuge_werte(p_d) w;
    get diagnostics n = row_count;
  end if;
  if not exists (select 1 from public.statistik_start_tag where datum = p_d and fest) then
    delete from public.statistik_start_tag where datum = p_d;
    insert into public.statistik_start_tag (datum, spiel, spieler, mobil, desktop, stunden, fest)
    select p_d, w.spiel, w.spieler, w.mobil, w.desktop, w.stunden, v_fest from public.statistik_start_werte(p_d) w;
  end if;
  return n;
end;
$$;

-- ───────────────────────── igra: prikaz naslovnice ─────────────────────────
create or replace function public.startseite_gesehen(p_spiel text, p_geraet text)
returns void
language plpgsql security definer set search_path = ''
as $$
declare v_uid uuid := (select auth.uid());
begin
  if v_uid is null or not public.partner_zaehlt(v_uid) then return; end if;
  if not exists (select 1 from public.profiles p where p.id = v_uid) then return; end if;
  if not exists (select 1 from public.spiele s where s.id = p_spiel) then return; end if;
  insert into public.partner_start (datum, spiel, user_id, geraet, stunde)
  values (public.game_today(), p_spiel, v_uid, case when p_geraet = 'mobil' then 'mobil' else 'desktop' end,
          extract(hour from now() at time zone 'Europe/Berlin')::smallint)
  on conflict do nothing;
end;
$$;

-- igra: zakupi s logom iz Storagea (logo_url)
create or replace function public.sponsoren(p_spiel text)
returns jsonb
language sql stable security definer set search_path = ''
as $$
  select jsonb_build_object(
    'frei_hinweis', coalesce((select k.frei_hinweis from public.sponsor_konfig k where k.id = 1), false),
    'kontakt_url', (select k.kontakt_url from public.sponsor_konfig k where k.id = 1),
    'buchungen', coalesce((
      select jsonb_agg(jsonb_build_object('id', b.id, 'fahrzeug', b.fahrzeug, 'name', b.name, 'url', b.url, 'logo', b.logo,
                                          'logo_url', b.logo_url, 'von', b.von, 'bis', b.bis) order by b.von)
        from public.sponsor_buchungen b
       where b.spiel = p_spiel and not b.storniert and b.von <= public.game_today()
         and not (b.archiv_ausblenden and b.bis < public.game_today())), '[]'::jsonb))
$$;

-- ───────────────────────── izvještaj zakupa (osnova za PDF/CSV i račun) ─────────────────────────
-- prikazi u vožnji (vozilo) i na naslovnici (sva vozila lige su vidljiva), doseg kroz razdoblje, klikovi, dogovor i jamstvo.
-- Zaključan izvještaj (abschluss) vraća se kakav je spremljen.
create or replace function public.partner_bericht(p_id text)
returns jsonb
language plpgsql stable security definer set search_path = ''
as $$
declare
  b public.sponsor_buchungen;
  v_heute date := public.game_today();
  v_bis date;
  v_tage jsonb;
  v_fahrt integer; v_start integer; v_klicks integer;
  v_sp_fahrt integer; v_sp_start integer; v_sp_alle integer;
  v_wochen integer;
begin
  select * into b from public.sponsor_buchungen where id = p_id;
  if not found then raise exception 'partner:unbekannt'; end if;
  if b.abschluss is not null then return b.abschluss; end if;
  v_bis := least(b.bis, v_heute);
  v_wochen := ceil((b.bis - b.von + 1) / 7.0)::integer;

  with tage as (
    select g::date as d from generate_series(b.von, greatest(v_bis, b.von), interval '1 day') g where g::date <= v_bis
  ), f as (
    select t.d,
           coalesce(case when t.d < v_heute - 1
                         then (select s.anzeigen from public.statistik_fahrzeug_tag s where s.datum = t.d and s.spiel = b.spiel and s.fahrzeug = b.fahrzeug)
                         else (select w.anzeigen from public.statistik_fahrzeuge_werte(t.d) w where w.spiel = b.spiel and w.fahrzeug = b.fahrzeug) end, 0) as fahrt,
           coalesce(case when t.d < v_heute - 1
                         then (select s.spieler from public.statistik_start_tag s where s.datum = t.d and s.spiel = b.spiel)
                         else (select w.spieler from public.statistik_start_werte(t.d) w where w.spiel = b.spiel) end, 0) as start,
           coalesce((select k.anzahl from public.sponsor_klicks k where k.buchung_id = b.id and k.datum = t.d), 0) as klicks
      from tage t
  )
  select coalesce(jsonb_agg(jsonb_build_object('datum', d, 'fahrt', fahrt, 'start', start, 'klicks', klicks) order by d), '[]'::jsonb),
         coalesce(sum(fahrt), 0), coalesce(sum(start), 0), coalesce(sum(klicks), 0)
    into v_tage, v_fahrt, v_start, v_klicks
    from f;

  -- doseg kroz cijelo razdoblje (različiti igrači)
  with fahrer as (
    select distinct j.owner_id as u
      from public.journey_answers a
      join public.journeys j on j.id = a.journey_id
      join public.daily_offers o on o.id = j.daily_offer_id
     where j.superseded_at is null and o.country = b.spiel and o.game_date between b.von and v_bis
       and a.vehicle = b.fahrzeug and a.answer_index is not null
       and coalesce((j.hin_result->>'testdaten')::boolean, false) = false and public.partner_zaehlt(j.owner_id)
  ), starter as (
    select distinct s.user_id as u from public.partner_start s where s.spiel = b.spiel and s.datum between b.von and v_bis
  )
  select (select count(*) from fahrer), (select count(*) from starter),
         (select count(*) from (select u from fahrer union select u from starter) x)
    into v_sp_fahrt, v_sp_start, v_sp_alle;

  return jsonb_build_object(
    'id', b.id, 'name', b.name, 'url', b.url, 'spiel', b.spiel,
    'spiel_name', coalesce((select s.name from public.spiele s where s.id = b.spiel), b.spiel),
    'fahrzeug', b.fahrzeug, 'logo', b.logo, 'logo_url', b.logo_url, 'von', b.von, 'bis', b.bis, 'wochen', v_wochen,
    'storniert', b.storniert, 'test', b.test, 'notiz', b.notiz,
    'stand', v_bis, 'laeuft', b.bis >= v_heute,
    'tage', v_tage,
    'fahrt', v_fahrt, 'start', v_start, 'gesamt', v_fahrt + v_start, 'klicks', v_klicks,
    'spieler_fahrt', v_sp_fahrt, 'spieler_start', v_sp_start, 'spieler', v_sp_alle,
    'preis_woche', b.preis_woche, 'tkp', b.tkp, 'garantie', b.garantie,
    'betrag_fest', case when b.preis_woche is not null then round(b.preis_woche * v_wochen, 2) end,
    'betrag_tkp', case when b.tkp is not null then round(b.tkp * (v_fahrt + v_start) / 1000.0, 2) end,
    'fehlend', case when b.garantie is not null then greatest(b.garantie - (v_fahrt + v_start), 0) end);
end;
$$;

-- završeni zakupi (kraj + 2 dana): izvještaj se zaključava (noćni posao)
create or replace function public.partner_abschliessen()
returns integer
language plpgsql security definer set search_path = ''
as $$
declare r record; n integer := 0;
begin
  for r in select id from public.sponsor_buchungen
            where abschluss is null and not storniert and bis <= public.game_today() - 2 loop
    update public.sponsor_buchungen
       set abschluss = public.partner_bericht(r.id) || jsonb_build_object('abgeschlossen', now()), abgeschlossen = now()
     where id = r.id;
    n := n + 1;
  end loop;
  return n;
end;
$$;

-- noćni posao statistike (Sprint 22) + zaključavanje zakupa
create or replace function public.statistik_nacht()
returns void
language plpgsql security definer set search_path = ''
as $$
begin
  perform public.statistik_nachholen(public.game_today() - 2, public.game_today() - 1);
  perform public.partner_abschliessen();
end;
$$;

-- ───────────────────────── admin ─────────────────────────
-- raspored (tjedni od p_von), zakupi, prognoza (prosjek zadnja 4 puna tjedna), Mediadaten (uređaj, sati, tjedni doseg)
create or replace function public.admin_partner(p_von date, p_wochen integer default 12)
returns jsonb
language plpgsql stable security definer set search_path = ''
as $$
declare
  v_heute date := public.game_today();
  v_start date := date_trunc('week', p_von)::date;                      -- ponedjeljak
  v_ende date;
  v_w integer := least(greatest(coalesce(p_wochen, 12), 1), 53);
  v_p_von date := v_heute - 29;   -- prognoza: 28 dana do dana −2
  v_p_bis date := v_heute - 2;
begin
  if not public.is_admin() then raise exception 'partner:admin'; end if;
  v_ende := v_start + v_w * 7 - 1;
  return jsonb_build_object(
    'heute', v_heute, 'von', v_start, 'bis', v_ende,
    'wochen', (select jsonb_agg(to_char(v_start + i * 7, 'YYYY-MM-DD') order by i) from generate_series(0, v_w - 1) i),
    'konfig', (select jsonb_build_object('tkp_standard', k.tkp_standard, 'kontakt_url', k.kontakt_url, 'fahrzeuge', to_jsonb(k.fahrzeuge))
                 from public.sponsor_konfig k where k.id = 1),
    'spiele', (select coalesce(jsonb_agg(jsonb_build_object('id', s.id, 'name', s.name) order by s.reihenfolge, s.id), '[]'::jsonb)
                 from public.spiele s),
    'buchungen', (select coalesce(jsonb_agg(jsonb_build_object(
                     'id', b.id, 'spiel', b.spiel, 'fahrzeug', b.fahrzeug, 'name', b.name, 'url', b.url, 'logo', b.logo,
                     'logo_url', b.logo_url, 'von', b.von, 'bis', b.bis, 'storniert', b.storniert, 'test', b.test,
                     'archiv_ausblenden', b.archiv_ausblenden, 'preis_woche', b.preis_woche, 'tkp', b.tkp, 'garantie', b.garantie,
                     'notiz', b.notiz, 'abgeschlossen', b.abgeschlossen, 'begonnen', b.von <= v_heute) order by b.von), '[]'::jsonb)
                    from public.sponsor_buchungen b where b.bis >= v_start - 366 and b.von <= v_ende),
    -- prognoza po tjednu: prikazi u vožnji po ligi i vozilu, naslovnica po ligi
    'prognose_fahrt', (select coalesce(jsonb_agg(jsonb_build_object('spiel', q.spiel, 'fahrzeug', q.fahrzeug, 'anzeigen', q.a, 'spieler', q.sp)), '[]'::jsonb)
                         from (select s.spiel, s.fahrzeug, round(sum(s.anzeigen) * 7.0 / 28) a, round(avg(s.spieler)) sp
                                 from public.statistik_fahrzeug_tag s where s.datum between v_p_von and v_p_bis group by s.spiel, s.fahrzeug) q),
    'prognose_start', (select coalesce(jsonb_agg(jsonb_build_object('spiel', q.spiel, 'anzeigen', q.a)), '[]'::jsonb)
                         from (select s.spiel, round(sum(s.spieler) * 7.0 / 28) a
                                 from public.statistik_start_tag s where s.datum between v_p_von and v_p_bis group by s.spiel) q),
    'geraet', (select jsonb_build_object('mobil', coalesce(sum(s.mobil), 0), 'desktop', coalesce(sum(s.desktop), 0))
                 from public.statistik_start_tag s where s.datum between v_p_von and v_p_bis),
    'stunden', (select coalesce(jsonb_agg(x.n order by x.h), '[]'::jsonb)
                  from (select h, coalesce(sum(s.stunden[h + 1]), 0) n
                          from generate_series(0, 23) h
                          left join public.statistik_start_tag s on s.datum between v_p_von and v_p_bis
                         group by h) x),
    -- tjedni doseg zadnjih 8 punih tjedana: različiti igrači (vožnja ili naslovnica)
    'wochen_spieler', (select coalesce(jsonb_agg(jsonb_build_object('woche', w.mo, 'spieler', w.n) order by w.mo), '[]'::jsonb)
                         from (select mo, (select count(*) from (
                                  select j.owner_id u from public.journeys j join public.daily_offers o on o.id = j.daily_offer_id
                                   where j.superseded_at is null and o.game_date between mo and mo + 6
                                     and coalesce((j.hin_result->>'testdaten')::boolean, false) = false and public.partner_zaehlt(j.owner_id)
                                  union
                                  select s.user_id from public.partner_start s where s.datum between mo and mo + 6) u) n
                                 from (select (date_trunc('week', v_heute)::date - 7 * i) mo from generate_series(1, 8) i) m) w));
end;
$$;

-- spremanje zakupa iz admina: p = {id?, spiel, fahrzeug, name, url, logo, logo_url, von, bis, preis_woche, tkp, garantie, notiz, archiv_ausblenden}
-- Pravila: von = ponedjeljak, bis = nedjelja; bez preklapanja; započet zakup: smiju se mijenjati samo ime, link, kraj (ne u prošlost),
-- cijena, TKP, jamstvo, bilješka i „ne prikazivati u starim vožnjama“; zaključan zakup se ne mijenja.
create or replace function public.admin_partner_speichern(p jsonb)
returns text
language plpgsql security definer set search_path = ''
as $$
declare
  v_heute date := public.game_today();
  alt public.sponsor_buchungen;
  v_id text := nullif(p->>'id', '');
  v_spiel text := p->>'spiel';
  v_fz text := p->>'fahrzeug';
  v_von date := (p->>'von')::date;
  v_bis date := (p->>'bis')::date;
  v_name text := btrim(coalesce(p->>'name', ''));
  v_url text := nullif(btrim(coalesce(p->>'url', '')), '');
  v_basis text;
  i integer := 1;
begin
  if not public.is_admin() then raise exception 'partner:admin'; end if;
  if char_length(v_name) not between 2 and 60 then raise exception 'partner:name'; end if;
  if v_url is not null and v_url !~ '^https://' then raise exception 'partner:url'; end if;
  if v_von is null or v_bis is null or extract(isodow from v_von) <> 1 or extract(isodow from v_bis) <> 7 or v_bis < v_von then
    raise exception 'partner:woche';
  end if;
  if v_id is not null then
    select * into alt from public.sponsor_buchungen where id = v_id for update;
    if not found then raise exception 'partner:unbekannt'; end if;
    if alt.abschluss is not null then raise exception 'partner:abgeschlossen'; end if;
    if alt.von <= v_heute then
      v_spiel := alt.spiel; v_fz := alt.fahrzeug; v_von := alt.von;
      if (p ? 'logo_url' and coalesce(p->>'logo_url', '') <> coalesce(alt.logo_url, '')) then raise exception 'partner:begonnen'; end if;
      if v_bis < v_heute - 1 then raise exception 'partner:bis_vergangen'; end if;
    end if;
  end if;
  if not exists (select 1 from public.spiele s where s.id = v_spiel) then raise exception 'partner:spiel'; end if;
  if v_fz not in ('zu_fuss', 'fahrrad', 'bus', 'auto', 'zug', 'schnellzug', 'flugzeug', 'rakete') then raise exception 'partner:fahrzeug'; end if;
  if exists (select 1 from public.sponsor_buchungen b
              where b.spiel = v_spiel and b.fahrzeug = v_fz and not b.storniert and b.id is distinct from v_id
                and b.von <= v_bis and v_von <= b.bis) then
    raise exception 'partner:belegt';
  end if;

  if v_id is null then
    if coalesce(p->>'logo', '') = '' or coalesce(p->>'logo_url', '') = '' then raise exception 'partner:logo'; end if;
    v_basis := left(trim(both '-' from regexp_replace(
                 translate(lower(v_name), 'äöüßéèáàóòíìúùç', 'aousseeaaooiiuuc'), '[^a-z0-9]+', '-', 'g')), 24);
    if char_length(v_basis) < 2 then v_basis := 'partner'; end if;
    v_basis := v_basis || '-' || replace(v_fz, '_', '-') || '-' || v_spiel || '-' || to_char(v_von, 'IYYY') || 'w' || to_char(v_von, 'IW');
    v_id := v_basis;
    while exists (select 1 from public.sponsor_buchungen where id = v_id) loop
      i := i + 1; v_id := v_basis || '-' || i;
    end loop;
    insert into public.sponsor_buchungen (id, spiel, fahrzeug, name, url, logo, logo_url, von, bis, preis_woche, tkp, garantie, notiz,
                                          archiv_ausblenden)
    values (v_id, v_spiel, v_fz, v_name, v_url, p->>'logo', p->>'logo_url', v_von, v_bis,
            nullif(p->>'preis_woche', '')::numeric, nullif(p->>'tkp', '')::numeric, nullif(p->>'garantie', '')::integer,
            nullif(btrim(coalesce(p->>'notiz', '')), ''), coalesce((p->>'archiv_ausblenden')::boolean, false));
  else
    update public.sponsor_buchungen set
      spiel = v_spiel, fahrzeug = v_fz, name = v_name, url = v_url, von = v_von, bis = v_bis,
      logo = case when alt.von <= v_heute then alt.logo else coalesce(nullif(p->>'logo', ''), alt.logo) end,
      logo_url = case when alt.von <= v_heute then alt.logo_url else coalesce(nullif(p->>'logo_url', ''), alt.logo_url) end,
      preis_woche = nullif(p->>'preis_woche', '')::numeric, tkp = nullif(p->>'tkp', '')::numeric,
      garantie = nullif(p->>'garantie', '')::integer, notiz = nullif(btrim(coalesce(p->>'notiz', '')), ''),
      archiv_ausblenden = coalesce((p->>'archiv_ausblenden')::boolean, alt.archiv_ausblenden),
      aktualisiert = now()
     where id = v_id;
  end if;
  return v_id;
end;
$$;

-- otkaz prije početka (zakup ostaje u bazi kao „storniert“); započet zakup se skraćuje krajem, ne stornira
create or replace function public.admin_partner_storno(p_id text)
returns void
language plpgsql security definer set search_path = ''
as $$
begin
  if not public.is_admin() then raise exception 'partner:admin'; end if;
  if exists (select 1 from public.sponsor_buchungen where id = p_id and von <= public.game_today()) then raise exception 'partner:begonnen'; end if;
  update public.sponsor_buchungen set storniert = true, aktualisiert = now() where id = p_id;
end;
$$;

create or replace function public.admin_partner_bericht(p_id text)
returns jsonb
language plpgsql stable security definer set search_path = ''
as $$
begin
  if not public.is_admin() then raise exception 'partner:admin'; end if;
  return public.partner_bericht(p_id);
end;
$$;

create or replace function public.admin_partner_konfig(p_tkp numeric)
returns void
language plpgsql security definer set search_path = ''
as $$
begin
  if not public.is_admin() then raise exception 'partner:admin'; end if;
  update public.sponsor_konfig set tkp_standard = p_tkp, aktualisiert = now() where id = 1;
end;
$$;

-- ───────────────────────── prava ─────────────────────────
revoke all on function public.partner_zaehlt(uuid), public.statistik_fahrzeuge_werte(date), public.statistik_start_werte(date),
  public.statistik_fahrzeuge_berechnen(date), public.partner_bericht(text), public.partner_abschliessen(), public.statistik_nacht()
  from public, anon, authenticated;
grant execute on function public.statistik_fahrzeuge_werte(date), public.statistik_fahrzeuge_berechnen(date) to service_role;
revoke all on function public.startseite_gesehen(text, text) from public, anon;
grant execute on function public.startseite_gesehen(text, text) to authenticated;
revoke all on function public.sponsoren(text) from public;
grant execute on function public.sponsoren(text) to anon, authenticated, service_role;
revoke all on function public.admin_partner(date, integer), public.admin_partner_speichern(jsonb), public.admin_partner_storno(text),
  public.admin_partner_bericht(text), public.admin_partner_konfig(numeric) from public, anon;
grant execute on function public.admin_partner(date, integer), public.admin_partner_speichern(jsonb), public.admin_partner_storno(text),
  public.admin_partner_bericht(text), public.admin_partner_konfig(numeric) to authenticated;

-- ───────────────────────── Storage: logotipi partnera ─────────────────────────
-- bucket „partner“: čitanje javno (logo u igri), upis samo admin (is_admin = tablica admins + 2FA); bez prepisivanja i brisanja
do $$
begin
  if exists (select 1 from information_schema.schemata where schema_name = 'storage') then
    insert into storage.buckets (id, name, public, file_size_limit, allowed_mime_types)
    values ('partner', 'partner', true, 307200, array['image/png', 'image/svg+xml', 'image/webp', 'image/jpeg'])
    on conflict (id) do update set public = true, file_size_limit = 307200,
      allowed_mime_types = array['image/png', 'image/svg+xml', 'image/webp', 'image/jpeg'];
    execute 'drop policy if exists partner_admin_upload on storage.objects';
    execute 'create policy partner_admin_upload on storage.objects for insert to authenticated with check (bucket_id = ''partner'' and public.is_admin())';
  end if;
end $$;

-- ───────────────────────── povijest: dnevne brojke s dosegom, dani −2 i stariji zaključani ─────────────────────────
update public.statistik_fahrzeug_tag set fest = false where fest;
do $$
declare d date := coalesce((select min(game_date) from public.daily_offers where status <> 'draft'), public.game_today());
begin
  while d < public.game_today() loop
    perform public.statistik_fahrzeuge_berechnen(d);
    d := d + 1;
  end loop;
end $$;
select public.partner_abschliessen();
