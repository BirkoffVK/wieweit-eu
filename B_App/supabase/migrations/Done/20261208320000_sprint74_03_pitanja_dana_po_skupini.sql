-- Sprint 74-03 (8. 12. 2026, A_Doku/AC_Sprint/Sprint-74): pitanja dana po CILJNOJ SKUPINI.
-- Trasa dana ostaje jedna po karti (daily_offers: igra + datum + kolodvori, Kresimir 8. 12.: trasa ≠ pitanja).
-- Pitanja dana: po (dan, skupina) jedan paket – javni dio (bez popisa odgovora) u daily_offer_gruppe, puni u daily_offer_gruppe_content.
-- Spremaju se samo pitanja (ne cijeli dan), pa nova trasa istog dana ne kvari pitanja skupina; igra/Edge spajaju dan + pitanja skupine (74-04).
-- Glavna skupina igre (spiele.zielgruppe, de-DE) slaže se kao dosad u tag_erstellen (Tag N = N-ti paket) i dobiva isti redak (zrcalo);
-- ostale skupine uzimaju sljedeći NEISKORIŠTEN paket svoje skupine; kad ih nema, novi krug (pakete_erzeugen – nasumično = drugačije izmiješano).
begin;

-- ---------- tablice ----------
create table if not exists public.daily_offer_gruppe (
  daily_offer_id bigint not null references public.daily_offers (id) on delete cascade,
  zielgruppe     text   not null references public.zielgruppen (id) on update cascade,
  runde          int,                 -- paket (tag_pakete); null = stari dan bez prepoznatog paketa
  nr             int,
  paket          text[] not null,     -- kat_id redom
  fragen         jsonb  not null,     -- javni oblik pitanja (antworten [] + anzahl_antworten), kao public_day.fragen
  plan_version   text   not null,
  updated_at     timestamptz not null default now(),
  primary key (daily_offer_id, zielgruppe)
);
create index if not exists daily_offer_gruppe_paket_idx on public.daily_offer_gruppe (zielgruppe, runde, nr);
alter table public.daily_offer_gruppe enable row level security;
drop policy if exists daily_offer_gruppe_visible on public.daily_offer_gruppe;
create policy daily_offer_gruppe_visible on public.daily_offer_gruppe for select to anon, authenticated
  using (exists (select 1 from public.daily_offers o
                  where o.id = daily_offer_id and o.status <> 'draft' and o.game_date <= public.game_today()));
grant select on public.daily_offer_gruppe to anon, authenticated;

create table if not exists public.daily_offer_gruppe_content (
  daily_offer_id bigint not null,
  zielgruppe     text   not null,
  fragen         jsonb  not null,     -- puni oblik pitanja s popisom odgovora (kao full_day.fragen) – samo server
  updated_at     timestamptz not null default now(),
  primary key (daily_offer_id, zielgruppe),
  foreign key (daily_offer_id, zielgruppe) references public.daily_offer_gruppe (daily_offer_id, zielgruppe) on delete cascade on update cascade
);
alter table public.daily_offer_gruppe_content enable row level security;
revoke all on public.daily_offer_gruppe_content from public, anon, authenticated;

-- skupina vožnje (74-04 je upisuje Edge); null = glavna skupina igre (sve vožnje prije 74-04)
alter table public.journeys add column if not exists zielgruppe text references public.zielgruppen (id) on update cascade;

-- ---------- pomoćne funkcije ----------
-- pitanja paketa na jeziku skupine (isti oblik kao dosad u tag_erstellen: odgovori po rijetkosti { k, n, a, s, j })
create or replace function public.tag_fragen_bauen(p_paket text[], p_sprache text)
returns jsonb
language sql stable security definer set search_path = '' as $$
  select jsonb_agg(
           jsonb_build_object(
             'id', f.kat_id,
             'frage', ft.frage,
             'grenzen', coalesce(ft.grenzen, ''),
             'typ', coalesce(f.typ, 'geschlossen'),
             'bereich', coalesce(f.bereich, g.bereich),
             'schwierigkeit', coalesce(st.stufe, 'mittel'),
             'antworten', coalesce((
               select jsonb_agg(jsonb_strip_nulls(jsonb_build_object('k', x.code, 'n', x.name, 'a', to_jsonb(x.aliase), 's', x.s,
                                                                     'j', case when x.jackpot then 1 end))
                                order by x.s, x.name)
                 from (select a.code, t.name, t.aliase, a.jackpot,
                              case when t.pv_monat is null or coalesce(sum(t.pv_monat) over (), 0) <= 0 then 0.95
                                   else round(least(0.95, greatest(0.05, 1 - ln(1 + 100.0 * t.pv_monat / sum(t.pv_monat) over ()) / ln(101)))::numeric, 3)
                              end as s
                         from public.katalog_antworten a
                         join public.katalog_antworten_text t on t.edition = a.edition and t.zielgruppe = a.zielgruppe and t.code = a.code and t.sprache = p_sprache
                        where a.edition = f.edition and a.zielgruppe = f.zielgruppe and a.frage_code = f.code and a.status <> 'Neaktivno' and a.aktiv) x), '[]'::jsonb))
           order by k.i)
    from unnest(p_paket) with ordinality k(kat_id, i)
    join public.katalog_fragen f on f.kat_id = k.kat_id
    join public.katalog_fragen_text ft on ft.edition = f.edition and ft.zielgruppe = f.zielgruppe and ft.code = f.code and ft.sprache = p_sprache
    left join public.katalog_gruppen g on g.edition = f.edition and g.kod = f.gruppe
    left join public.katalog_stufen st on st.kat_id = f.kat_id;
$$;

-- javni dio: bez popisa odgovora, samo broj odgovora (61-03e: prazan popis antworten ostaje)
create or replace function public.tag_fragen_oeffentlich(p_fragen jsonb)
returns jsonb
language sql immutable set search_path = '' as $$
  select coalesce(jsonb_agg(x || jsonb_build_object('antworten', '[]'::jsonb, 'anzahl_antworten', jsonb_array_length(x -> 'antworten')) order by i), '[]'::jsonb)
    from jsonb_array_elements(p_fragen) with ordinality e(x, i);
$$;

-- spremi pitanja (dan, skupina) + kada je pitanje bilo u igri (katalog_objave, samo za tu skupinu)
create or replace function public.tag_gruppe_speichern(p_offer bigint, p_zielgruppe text, p_runde int, p_nr int, p_paket text[], p_fragen jsonb)
returns void
language plpgsql security definer set search_path = '' as $$
declare
  v_o public.daily_offers;
begin
  select * into v_o from public.daily_offers where id = p_offer;
  insert into public.daily_offer_gruppe as g (daily_offer_id, zielgruppe, runde, nr, paket, fragen, plan_version, updated_at)
  values (p_offer, p_zielgruppe, p_runde, p_nr, p_paket, public.tag_fragen_oeffentlich(p_fragen), left(md5(p_fragen::text), 12), now())
  on conflict (daily_offer_id, zielgruppe) do update set
    runde = excluded.runde, nr = excluded.nr, paket = excluded.paket, fragen = excluded.fragen,
    plan_version = excluded.plan_version, updated_at = now();
  insert into public.daily_offer_gruppe_content as c (daily_offer_id, zielgruppe, fragen, updated_at)
  values (p_offer, p_zielgruppe, p_fragen, now())
  on conflict (daily_offer_id, zielgruppe) do update set fragen = excluded.fragen, updated_at = now();

  delete from public.katalog_objave where spiel = v_o.country and tag = v_o.day_no and zielgruppe = p_zielgruppe;
  insert into public.katalog_objave (edition, zielgruppe, code, spiel, tag, datum)
  select f.edition, f.zielgruppe, f.code, v_o.country, v_o.day_no, v_o.game_date
    from unnest(p_paket) k(kat_id) join public.katalog_fragen f on f.kat_id = k.kat_id
  on conflict do nothing;
end;
$$;

-- pitanja dana za jednu (ne glavnu) skupinu: dan mora postojati; sljedeći neiskorišten paket skupine
create or replace function public.tag_gruppe_erstellen(p_spiel text, p_datum date, p_zielgruppe text, p_ersetzen boolean default false)
returns text
language plpgsql security definer set search_path = '' as $$
declare
  v_offer bigint;
  v_sp text;
  v_runde int;
  v_nr int;
  v_paket text[];
  v_fragen jsonb;
  v_versuch int := 0;
begin
  select o.id into v_offer from public.daily_offers o where o.country = p_spiel and o.game_date = p_datum;
  if v_offer is null then return 'kein_tag'; end if;
  if exists (select 1 from public.spiele s where s.id = p_spiel and s.zielgruppe = p_zielgruppe) then return 'hauptgruppe'; end if;
  select z.sprache into v_sp from public.zielgruppen z where z.id = p_zielgruppe;
  if v_sp is null then raise exception 'nepoznata ciljna skupina %', p_zielgruppe; end if;

  if exists (select 1 from public.daily_offer_gruppe g where g.daily_offer_id = v_offer and g.zielgruppe = p_zielgruppe) then
    if not p_ersetzen then return 'vorhanden'; end if;
    if exists (select 1 from public.journeys j where j.daily_offer_id = v_offer and j.zielgruppe = p_zielgruppe) then return 'gesperrt'; end if;
    delete from public.daily_offer_gruppe g where g.daily_offer_id = v_offer and g.zielgruppe = p_zielgruppe;
  end if;

  loop
    select p.runde, p.nr, p.fragen into v_runde, v_nr, v_paket
      from public.tag_pakete p
     where p.spiel = p_spiel and p.zielgruppe = p_zielgruppe
       and not exists (select 1 from public.daily_offer_gruppe g join public.daily_offers o on o.id = g.daily_offer_id
                        where o.country = p_spiel and g.zielgruppe = p_zielgruppe and g.runde = p.runde and g.nr = p.nr)
     order by p.runde, p.nr
     limit 1;
    exit when found;
    v_versuch := v_versuch + 1;
    if v_versuch > 3 then raise exception 'nema paketa za % (%)', p_zielgruppe, p_spiel; end if;
    perform public.katalog_stufen_aktualisieren();
    perform public.pakete_erzeugen(p_spiel, p_zielgruppe);
  end loop;

  v_fragen := public.tag_fragen_bauen(v_paket, v_sp);
  if coalesce(jsonb_array_length(v_fragen), 0) <> 8 then
    raise exception '% %: paket ima % pitanja s tekstom umjesto 8', p_zielgruppe, p_datum, coalesce(jsonb_array_length(v_fragen), 0);
  end if;
  perform public.tag_gruppe_speichern(v_offer, p_zielgruppe, v_runde, v_nr, v_paket, v_fragen);
  return 'neu';
end;
$$;

-- ---------- tag_erstellen: glavni dan kao dosad + zrcalo glavne skupine + aktivne ostale skupine ----------
create or replace function public.tag_erstellen(p_spiel text, p_datum date, p_ersetzen boolean default false)
returns text
language plpgsql security definer set search_path = '' as $$
declare
  v_tr public.tag_trassen;
  v_offer bigint;
  v_neu bigint;
  v_paket text[];
  v_runde int;
  v_nr int;
  v_fragen jsonb;
  v_full jsonb;
  v_public jsonb;
  v_rules text;
  v_versuch int := 0;
  v_zg text;
  v_sp text;
  v_g record;
begin
  select zielgruppe into v_zg from public.spiele where id = p_spiel;
  if v_zg is null then return 'keine_zielgruppe'; end if;
  select sprache into v_sp from public.zielgruppen where id = v_zg;
  select * into v_tr from public.tag_trassen where spiel = p_spiel and datum = p_datum;
  if not found then return 'keine_trasse'; end if;

  select id into v_offer from public.daily_offers where country = p_spiel and game_date = p_datum;
  if v_offer is not null then
    if not p_ersetzen then return 'vorhanden'; end if;
    if exists (select 1 from public.journeys j where j.daily_offer_id = v_offer) then return 'gesperrt'; end if;
  end if;

  -- paket: Tag N = N-ti paket; nema ga → novi krug (s osvježenim težinama)
  loop
    select runde, nr, fragen into v_runde, v_nr, v_paket from public.tag_pakete
     where spiel = p_spiel and zielgruppe = v_zg order by runde, nr offset v_tr.tag - 1 limit 1;
    exit when v_paket is not null;
    v_versuch := v_versuch + 1;
    if v_versuch > 20 then raise exception 'nema paketa za Tag % (%)', v_tr.tag, p_spiel; end if;
    perform public.katalog_stufen_aktualisieren();
    perform public.pakete_erzeugen(p_spiel, v_zg);
  end loop;

  v_fragen := public.tag_fragen_bauen(v_paket, v_sp);
  if coalesce(jsonb_array_length(v_fragen), 0) <> 8 then
    raise exception 'Tag % (%): paket ima % pitanja s tekstom umjesto 8', v_tr.tag, p_spiel, coalesce(jsonb_array_length(v_fragen), 0);
  end if;

  -- oblik dana Sprinta 60 (format 3); trassen = premosnica za SQL funkcije koje još čitaju "von>ziel" (do 61-05)
  v_full := jsonb_build_object('tag', v_tr.tag, 'format', 3, 'von', v_tr.von, 'ziel', v_tr.ziel, 'trasse', v_tr.trasse,
                               'trassen', jsonb_build_object(v_tr.von || '>' || v_tr.ziel, v_tr.trasse), 'fragen', v_fragen);
  v_public := jsonb_set(v_full, '{fragen}', public.tag_fragen_oeffentlich(v_fragen));

  -- verzija pravila: kao zadnji dan te igre (pravila se ne mijenjaju s danom)
  select o.rules_version into v_rules from public.daily_offers o where o.country = p_spiel order by o.game_date desc limit 1;

  v_neu := public.upsert_day(jsonb_build_object(
    'country', p_spiel,
    'game_date', p_datum,
    'day_no', v_tr.tag,
    'stations', jsonb_build_array(v_tr.von, v_tr.ziel),
    'plan_version', left(md5(v_full::text), 12),
    'rules_version', coalesce(v_rules, 'db'),
    'status', 'published',
    'public_day', v_public,
    'full_day', v_full));

  -- 74-03: glavna skupina i u daily_offer_gruppe (isti paket) + katalog_objave samo za nju
  perform public.tag_gruppe_speichern(v_neu, v_zg, v_runde, v_nr, v_paket, v_fragen);

  -- 74-03: aktivne ostale skupine (zielgruppen.aktiv) – greška jedne skupine ne zaustavlja dan
  for v_g in select z.id from public.zielgruppen z where z.aktiv and z.id <> v_zg order by z.sortierung loop
    begin
      perform public.tag_gruppe_erstellen(p_spiel, p_datum, v_g.id, p_ersetzen);
    exception when others then
      raise warning 'tag_erstellen % %: skupina % – %', p_spiel, p_datum, v_g.id, sqlerrm;
    end;
  end loop;

  return case when v_offer is null then 'neu' else 'ersetzt' end;
end;
$$;

-- ---------- pakete_ersetzen: paketi koje je neki dan već uzeo ostaju (inače bi novi krug dobio iste brojeve runde/nr) ----------
create or replace function public.pakete_ersetzen(p_spiel text, p_zielgruppe text)
returns integer
language plpgsql security definer set search_path = '' as $$
declare
  v_genutzt int := 0;
  v_haupt boolean;
begin
  v_haupt := exists (select 1 from public.spiele where id = p_spiel and zielgruppe = p_zielgruppe);
  if v_haupt then
    select coalesce(max(t.tag), 0) into v_genutzt
      from public.tag_trassen t
      join public.daily_offers o on o.country = t.spiel and o.game_date = t.datum
     where t.spiel = p_spiel;
    delete from public.tag_pakete p
     using (select runde, nr, row_number() over (order by runde, nr) as pos
              from public.tag_pakete where spiel = p_spiel and zielgruppe = p_zielgruppe) x
     where p.spiel = p_spiel and p.zielgruppe = p_zielgruppe and p.runde = x.runde and p.nr = x.nr and x.pos > v_genutzt;
  else
    delete from public.tag_pakete p
     where p.spiel = p_spiel and p.zielgruppe = p_zielgruppe
       and not exists (select 1 from public.daily_offer_gruppe g join public.daily_offers o on o.id = g.daily_offer_id
                        where o.country = p_spiel and g.zielgruppe = p_zielgruppe and g.runde = p.runde and g.nr = p.nr);
  end if;
  perform public.katalog_stufen_aktualisieren();
  return public.pakete_erzeugen(p_spiel, p_zielgruppe);
end;
$$;

-- ---------- admin: pitanja skupine za postojeće dane (od–do) ----------
create or replace function public.admin_tage_gruppe_erzeugen(p_spiel text, p_zielgruppe text, p_ab date, p_bis date, p_ersetzen boolean default false)
returns jsonb
language plpgsql security definer set search_path = '' as $$
declare
  v_d date;
  v_st text;
  v_erg jsonb := '{}'::jsonb;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if not public.admin_spiel_erlaubt(p_spiel) then raise exception 'admin:spiel'; end if;
  if p_ab is null or p_bis is null or p_bis < p_ab or p_bis - p_ab > 400 then raise exception 'admin:zeitraum'; end if;
  if exists (select 1 from public.spiele s where s.id = p_spiel and s.zielgruppe = p_zielgruppe) then raise exception 'admin:hauptgruppe'; end if;
  for v_d in select o.game_date from public.daily_offers o where o.country = p_spiel and o.game_date between p_ab and p_bis order by o.game_date loop
    v_st := public.tag_gruppe_erstellen(p_spiel, v_d, p_zielgruppe, coalesce(p_ersetzen, false));
    v_erg := jsonb_set(v_erg, array[v_st], to_jsonb(coalesce((v_erg ->> v_st)::int, 0) + 1));
  end loop;
  perform public.admin_protokoll_schreiben('tage_gruppe_erzeugt', null, p_spiel || ' ' || p_zielgruppe,
    jsonb_build_object('ab', p_ab, 'bis', p_bis, 'ersetzen', coalesce(p_ersetzen, false)) || v_erg);
  return v_erg;
end;
$$;

-- ---------- postojeći dani: zrcalo glavne skupine (de-DE) iz full_day / public_day; paket prepoznat po popisu kat_id ----------
insert into public.daily_offer_gruppe (daily_offer_id, zielgruppe, runde, nr, paket, fragen, plan_version, updated_at)
select o.id, s.zielgruppe, p.runde, p.nr,
       array(select x ->> 'id' from jsonb_array_elements(c.full_day -> 'fragen') with ordinality e(x, i) order by i),
       o.public_day -> 'fragen', left(md5((c.full_day -> 'fragen')::text), 12), now()
  from public.daily_offers o
  join public.spiele s on s.id = o.country and s.zielgruppe is not null
  join public.daily_offer_content c on c.daily_offer_id = o.id
  left join lateral (select tp.runde, tp.nr from public.tag_pakete tp
                      where tp.spiel = o.country and tp.zielgruppe = s.zielgruppe
                        and tp.fragen = array(select x ->> 'id' from jsonb_array_elements(c.full_day -> 'fragen') with ordinality e(x, i) order by i)
                      order by tp.runde, tp.nr limit 1) p on true
 where jsonb_typeof(c.full_day -> 'fragen') = 'array'
on conflict (daily_offer_id, zielgruppe) do nothing;

insert into public.daily_offer_gruppe_content (daily_offer_id, zielgruppe, fragen, updated_at)
select g.daily_offer_id, g.zielgruppe, c.full_day -> 'fragen', now()
  from public.daily_offer_gruppe g
  join public.daily_offer_content c on c.daily_offer_id = g.daily_offer_id
on conflict (daily_offer_id, zielgruppe) do nothing;

-- ---------- prava ----------
revoke all on function public.tag_fragen_bauen(text[], text) from public, anon, authenticated;
revoke all on function public.tag_fragen_oeffentlich(jsonb) from public, anon, authenticated;
revoke all on function public.tag_gruppe_speichern(bigint, text, int, int, text[], jsonb) from public, anon, authenticated;
revoke all on function public.tag_gruppe_erstellen(text, date, text, boolean) from public, anon, authenticated;
revoke all on function public.tag_erstellen(text, date, boolean) from public, anon, authenticated;
revoke all on function public.pakete_ersetzen(text, text) from public, anon, authenticated;
revoke all on function public.admin_tage_gruppe_erzeugen(text, text, date, date, boolean) from public, anon;
grant execute on function public.admin_tage_gruppe_erzeugen(text, text, date, date, boolean) to authenticated;

commit;
