-- Sprint 65-04b2 (Kresimir 5. 12. 2026: cijela igra i odgovori na jeziku igrača): moderacija po jeziku – admin i KI.
--   admin_frage        – pitanje, granice i popis odgovora na JEZIKU UPISA (po šifri; bez prijevoda izvorni naziv) + 'liste' [{k, n}] sa šiframa;
--                        'regeln' samo na jeziku upisa
--   admin_queue        – + stupac sprache (jezik upisa)
--   admin_ki_pakete    – + p_sprache (null = svi jezici)
--   admin_ki_paket     – + p_sprache, + stupac sprache
--   admin_vorschlaege  – KI za alias vraća ŠIFRU odgovora s popisa (ili naziv); alias se veže uz tu šifru
--   admin_decide       – + p_kod (šifra ciljnog odgovora kod aliasa)
--   review_entscheiden – + p_kod; odluka (answer_rules) nosi šifru pregleda
--   regel_kod          – šifra koju je zadao admin / KI ostaje (ako pripada pitanju); inače po nazivu na jeziku upisa, zatim na njemačkom
-- Priznati alias = alias na jeziku upisa iste šifre: Edge (fahrt, 65-04b1) ga primjenjuje na tom jeziku, a odgovor nalazi po šifri.
-- Izvori (doslovne kopije, promijenjeni samo označeni dijelovi): admin_frage 20261204210000_sprint61_05_funktionen_neuer_tag.sql,
--   admin_queue 20261201120000_sprint45_admin_ligen_queue.sql, admin_ki_pakete / admin_ki_paket 20261129180000_sprint45_p3_admin_ki_pakete.sql,
--   admin_vorschlaege / admin_decide 20261206220000_sprint65_04a_grund_kod.sql, review_entscheiden 20261206230000_sprint65_04b1_moderation_sprache.sql,
--   regel_kod 20261205200000_sprint63_05_kod_vergabe.sql.
-- Pokretanje: Supabase → SQL Editor → cijela datoteka → Run (ponovno pokretanje je bezopasno). Zatim build + deploy admina.

-- ---------- šifra pripada pitanju? ----------
create or replace function public.katalog_kod_der_frage(p_question text, p_kod text)
returns boolean
language sql stable security definer set search_path = ''
as $$
  select exists (
    select 1 from public.katalog_antworten a
     where a.code = p_kod
       and a.edition = substring(p_question from '^kat_e(\d{2})_')
       and a.frage_code = replace(substring(p_question from '^kat_e\d{2}_(\d{2}_\d{2}_\d{2})$'), '_', '.'));
$$;
revoke all on function public.katalog_kod_der_frage(text, text) from public, anon, authenticated;
grant execute on function public.katalog_kod_der_frage(text, text) to service_role;

-- ---------- okidač odluke ----------
create or replace function public.regel_kod()
returns trigger
language plpgsql security definer set search_path = ''
as $$
declare
  v_art text := coalesce(to_jsonb(new) ->> 'kind', to_jsonb(new) ->> 'status');
  v_sprache text := coalesce(to_jsonb(new) ->> 'sprache', 'de');  -- 65-04b2: jezik upisa
  v_zadano boolean;                                                -- 65-04b2: šifru je zadao admin / KI
begin
  if new.canonical is null or new.question_id not like 'kat\_%' then
    if v_art <> 'dauerhaft' then new.antwort_kod := null; end if;
    return new;
  end if;
  v_zadano := new.antwort_kod is not null
              and (tg_op = 'INSERT' or new.antwort_kod is distinct from old.antwort_kod)
              and public.katalog_kod_der_frage(new.question_id, new.antwort_kod);
  if v_art = 'alias' then
    if not v_zadano then
      new.antwort_kod := coalesce(public.katalog_antwort_kod(new.question_id, new.canonical, v_sprache),
                                  public.katalog_antwort_kod(new.question_id, new.canonical));
    end if;
  elsif v_art = 'dauerhaft' and tg_table_name = 'answer_rules' then
    if new.antwort_kod is null then
      new.antwort_kod := public.katalog_antwort_neu(new.question_id, new.canonical, to_jsonb(new) ->> 'display', v_sprache);
    end if;
  elsif v_art = 'dauerhaft' then
    new.antwort_kod := coalesce(new.antwort_kod, public.katalog_antwort_kod(new.question_id, new.canonical, v_sprache),
                                public.katalog_antwort_kod(new.question_id, new.canonical));
  else
    new.antwort_kod := null;   -- falsch / heute / offen: bez ciljnog odgovora
  end if;
  return new;
end;
$$;

-- ---------- odluka (s šifrom) ----------
drop function if exists public.review_entscheiden(bigint, text, text, text, text, uuid);

create or replace function public.review_entscheiden(
  p_review bigint, p_action text, p_canonical text, p_reason text, p_via text, p_actor uuid, p_kod text default null)
returns jsonb
language plpgsql
security definer
set search_path = ''
as $$
declare
  v_old public.answer_reviews;
  v_new public.answer_reviews;
  v_status public.review_status;
  v_event bigint;
  v_jobs integer := 0;
begin
  if p_action not in ('heute', 'dauerhaft', 'alias', 'falsch', 'pending') then
    raise exception 'unbekannte Aktion %', p_action;
  end if;
  v_status := p_action::public.review_status;

  select * into v_old from public.answer_reviews where id = p_review for update;
  if not found then raise exception 'Eintrag % nicht gefunden', p_review; end if;
  if v_status = 'alias' and coalesce(btrim(p_canonical), '') = '' then
    raise exception 'Alias braucht die bestehende Antwort';
  end if;

  update public.answer_reviews set
    status = v_status,
    canonical = case
      when v_status = 'alias' then btrim(p_canonical)
      when v_status in ('heute', 'dauerhaft') then coalesce(nullif(btrim(p_canonical), ''), v_old.sample)
      else null end,
    antwort_kod = case when v_status = 'alias' then nullif(btrim(p_kod), '') else v_old.antwort_kod end, -- 65-04b2: šifra ciljnog odgovora (okidač provjerava)
    reason = p_reason,
    auto = false,
    decided_by = case when v_status = 'pending' then null else p_actor end,
    decided_at = case when v_status = 'pending' then null else now() end,
    decided_via = case when v_status = 'pending' then null else p_via end
  where id = p_review
  returning * into v_new;

  if v_status in ('dauerhaft', 'alias', 'falsch') then
    insert into public.answer_rules as ru (question_id, sprache, normalized, kind, display, canonical, antwort_kod, review_id)
    values (v_new.question_id, v_new.sprache, v_new.normalized, v_status, v_old.sample, v_new.canonical,
            case when v_status = 'alias' then v_new.antwort_kod end, v_new.id)  -- 65-04b2: alias nosi šifru pregleda
    on conflict (question_id, sprache, normalized) do update set
      kind = excluded.kind,
      display = excluded.display,
      canonical = excluded.canonical,
      antwort_kod = excluded.antwort_kod,
      review_id = excluded.review_id,
      yaml_done_at = null,
      updated_at = now();
  else
    delete from public.answer_rules where review_id = v_new.id;
  end if;

  insert into public.moderation_events (review_id, actor, action, before, after, reason, via)
  values (p_review, p_actor, p_action, to_jsonb(v_old), to_jsonb(v_new), p_reason, p_via)
  returning id into v_event;

  if v_old.status is distinct from v_new.status or v_old.canonical is distinct from v_new.canonical
     or v_old.antwort_kod is distinct from v_new.antwort_kod then
    v_jobs := public.recalc_enqueue(p_review, 'review:' || p_review || ':' || v_event);
  end if;

  return jsonb_build_object('review', to_jsonb(v_new), 'preracun', v_jobs);
end;
$$;
revoke all on function public.review_entscheiden(bigint, text, text, text, text, uuid, text) from public, anon, authenticated;
grant execute on function public.review_entscheiden(bigint, text, text, text, text, uuid, text) to service_role;

-- ---------- pitanje za moderaciju na jeziku upisa ----------
create or replace function public.admin_frage(p_review bigint)
returns jsonb
language plpgsql
stable
security definer
set search_path = ''
as $$
declare
  v_r public.answer_reviews;
  v_day jsonb;
  v_q jsonb;
  v_z text;      -- 65-04b2: jezik upisa ako nije jezik igre (inače null = izvorni dan)
  v_txt jsonb;   -- 65-04b2: pitanje i granice na jeziku upisa
  v_liste jsonb; -- 65-04b2: [{k, n}] – šifra i naziv na jeziku upisa
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if not public.admin_review_erlaubt(p_review) then raise exception 'nur für Admin'; end if; -- 44-06: igra koju admin smije
  select * into v_r from public.answer_reviews where id = p_review;
  if not found then raise exception 'Eintrag % nicht gefunden', p_review; end if;
  select c.full_day into v_day from public.daily_offer_content c where c.daily_offer_id = v_r.daily_offer_id;

  select s.q into v_q
    from (
      select value as q from jsonb_array_elements(coalesce(v_day -> 'fragen', v_day -> 'hin', '[]'::jsonb))
    ) s
   where s.q ->> 'id' = v_r.question_id
   limit 1;

  select case when v_r.sprache <> coalesce(left(public.spiel_sprache(o.country), 2), 'de') then v_r.sprache end into v_z
    from public.daily_offers o where o.id = v_r.daily_offer_id;
  if v_z is not null then
    v_txt := public.fragen_texte(array[v_r.question_id], v_z) -> v_r.question_id;
  end if;
  select coalesce(jsonb_agg(jsonb_strip_nulls(jsonb_build_object('k', x.k, 'n', x.n)) order by x.n), '[]'::jsonb) into v_liste
    from (
      select a ->> 'k' as k,
             coalesce(case when v_z is not null then public.katalog_antwort_text(a ->> 'k', v_z) end, a ->> 'n') as n
        from jsonb_array_elements(coalesce(v_q -> 'antworten', '[]'::jsonb)) a
    ) x;

  return jsonb_build_object(
    'id', v_r.question_id,
    'sprache', v_r.sprache,
    'frage', coalesce(v_txt ->> 'frage', v_q ->> 'frage'),
    'grenzen', case when v_txt ? 'frage' then v_txt ->> 'grenzen' else v_q ->> 'grenzen' end,
    'typ', v_q ->> 'typ',
    'antworten', (select coalesce(jsonb_agg(e ->> 'n'), '[]'::jsonb) from jsonb_array_elements(v_liste) e),
    'liste', v_liste,
    'regeln', (select coalesce(jsonb_agg(jsonb_build_object('upis', ru.display, 'art', ru.kind, 'antwort', ru.canonical, 'kod', ru.antwort_kod)
                                         order by ru.created_at), '[]'::jsonb)
                 from public.answer_rules ru where ru.question_id = v_r.question_id and ru.sprache = v_r.sprache)
  );
end;
$$;

-- ---------- red za pregled (+ jezik upisa) ----------
drop function if exists public.admin_queue(text, date, integer, text);

create or replace function public.admin_queue(p_status text default 'pending', p_from date default null, p_limit integer default 200, p_spiel text default null)
returns table (
  id bigint,
  daily_offer_id bigint,
  spiel text,
  game_date date,
  question_id text,
  richtung public.direction,
  "position" smallint,
  normalized text,
  sample text,
  varianten text[],
  status public.review_status,
  canonical text,
  lustig boolean,
  auto boolean,
  decided_via text,
  vorschlag text,
  vorschlag_antwort text,
  vorschlag_sicher boolean,
  vorschlag_lustig boolean,
  vorschlag_grund text,
  anzahl integer,
  spieler integer,
  preracun integer,
  first_entered_at timestamptz,
  decided_at timestamptz,
  sprache text   -- 65-04b2
)
language plpgsql
stable
security definer
set search_path = ''
as $$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return query
  select r.id, r.daily_offer_id, o.country, o.game_date, r.question_id, m.direction, m.pos,
         r.normalized, r.sample,
         array(select distinct e2.raw_text from public.answer_entries e2 where e2.review_id = r.id limit 5),
         r.status, r.canonical, r.lustig, r.auto, r.decided_via,
         r.vorschlag, r.vorschlag_antwort, r.vorschlag_sicher, r.vorschlag_lustig, r.vorschlag_grund,
         s.anzahl, s.spieler, public.recalc_impact(r.id),
         r.first_entered_at, r.decided_at, r.sprache
    from public.answer_reviews r
    join public.daily_offers o on o.id = r.daily_offer_id
    cross join lateral (
      select e.direction, e.position as pos
        from public.answer_entries e
       where e.review_id = r.id
       order by e.id
       limit 1
    ) m
    cross join lateral (
      select count(*)::integer as anzahl, count(distinct j.owner_id)::integer as spieler
        from public.answer_entries e
        join public.journeys j on j.id = e.journey_id
       where e.review_id = r.id and j.superseded_at is null
    ) s
   where (p_status is null
          or (p_status = 'erledigt' and r.status <> 'pending')
          or (p_status <> 'erledigt' and r.status = p_status::public.review_status))
     -- 45 (30. 11. 2026): prijava koja čeka i već ima prijedlog KI-ja uvijek je na popisu, bez obzira na datum –
     -- KI nije bio siguran pa je čovjek mora riješiti; inače bi starija od „ab Datum“ zauvijek ostala nevidljiva
     and (p_from is null or o.game_date >= p_from or (r.status = 'pending' and r.vorschlag is not null))
    and public.admin_spiel_erlaubt(o.country)
    and (p_spiel is null or public.spiel_haupt(o.country) = p_spiel)
   order by s.spieler desc, r.first_entered_at
   limit greatest(1, least(coalesce(p_limit, 200), 2000));
end;
$$;
revoke all on function public.admin_queue(text, date, integer, text) from public, anon;
grant execute on function public.admin_queue(text, date, integer, text) to authenticated, service_role;

-- ---------- KI: brojevi po paketu (+ jezik) ----------
drop function if exists public.admin_ki_pakete(text);

create or replace function public.admin_ki_pakete(p_spiel text, p_sprache text default null)
returns table (spiel text, pos smallint, n integer)
language plpgsql
stable
security definer
set search_path = ''
as $$
begin
  if not public.is_admin() or not public.admin_spiel_erlaubt(p_spiel) then raise exception 'nur für Admin'; end if;
  return query
  select o.country, m.pos, count(*)::integer
    from public.answer_reviews r
    join public.daily_offers o on o.id = r.daily_offer_id
    join public.spiele s on s.id = o.country and coalesce(s.haupt, s.id) = p_spiel
    cross join lateral (
      select e.position as pos
        from public.answer_entries e
       where e.review_id = r.id
       order by e.id
       limit 1
    ) m
   where r.status = 'pending' and r.vorschlag is null
     and (p_sprache is null or r.sprache = p_sprache) -- 65-04b2
   group by o.country, m.pos;
end;
$$;

-- ---------- KI: redci jednog paketa (+ jezik) ----------
drop function if exists public.admin_ki_paket(text, integer, integer, integer);

create or replace function public.admin_ki_paket(p_liga text, p_von integer, p_bis integer, p_limit integer default 50, p_sprache text default null)
returns table (
  id bigint,
  daily_offer_id bigint,
  game_date date,
  question_id text,
  sample text,
  varianten text[],
  spieler integer,
  anzahl integer,
  sprache text   -- 65-04b2
)
language plpgsql
stable
security definer
set search_path = ''
as $$
begin
  if not public.is_admin() or not public.admin_spiel_erlaubt(p_liga) then raise exception 'nur für Admin'; end if;
  return query
  select r.id, r.daily_offer_id, o.game_date, r.question_id, r.sample,
         array(select distinct e2.raw_text from public.answer_entries e2 where e2.review_id = r.id limit 5),
         s.spieler, s.anzahl, r.sprache
    from public.answer_reviews r
    join public.daily_offers o on o.id = r.daily_offer_id and o.country = p_liga
    cross join lateral (
      select e.position as pos
        from public.answer_entries e
       where e.review_id = r.id
       order by e.id
       limit 1
    ) m
    cross join lateral (
      select count(*)::integer as anzahl, count(distinct j.owner_id)::integer as spieler
        from public.answer_entries e
        join public.journeys j on j.id = e.journey_id
       where e.review_id = r.id and j.superseded_at is null
    ) s
   where r.status = 'pending' and r.vorschlag is null
     and m.pos between coalesce(p_von, 1) and coalesce(p_bis, 99)
     and (p_sprache is null or r.sprache = p_sprache) -- 65-04b2
   order by s.spieler desc, s.anzahl desc, r.first_entered_at
   limit greatest(1, least(coalesce(p_limit, 50), 200));
end;
$$;

revoke execute on function public.admin_ki_pakete(text, text), public.admin_ki_paket(text, integer, integer, integer, text) from public, anon;
grant execute on function public.admin_ki_pakete(text, text), public.admin_ki_paket(text, integer, integer, integer, text) to authenticated, service_role;

-- ---------- KI-prijedlozi: alias po šifri ----------
create or replace function public.admin_vorschlaege(p jsonb)
returns jsonb
language plpgsql
security definer
set search_path = ''
as $$
declare
  x jsonb;
  v_r public.answer_reviews;
  v_art text;
  v_ant text;
  v_ziel text;
  v_ziel_kod text;     -- 65-04b2: šifra ciljnog odgovora (alias)
  v_sicher boolean;
  v_lustig boolean;
  v_grund text;
  v_kod text;          -- 65-04a: kod razloga s popisa (moderation_grund_ok)
  v_res jsonb;
  n_auto integer := 0;
  n_offen integer := 0;
  v_jobs integer := 0;
  v_fehler jsonb := '[]'::jsonb;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;

  for x in select value from jsonb_array_elements(coalesce(p, '[]'::jsonb))
  loop
    begin
      v_art := lower(btrim(coalesce(x ->> 'art', '')));
      v_ant := nullif(btrim(coalesce(x ->> 'antwort', '')), '');
      v_sicher := coalesce((x ->> 'sicher')::boolean, false);
      v_lustig := coalesce((x ->> 'lustig')::boolean, false);
      v_grund := left(nullif(btrim(coalesce(x ->> 'grund', '')), ''), 200);
      v_kod := lower(coalesce(v_grund, ''));
      if not public.moderation_grund_ok(v_art, v_kod) then v_kod := null; v_sicher := false; end if; -- 65-04a: bez valjanog koda nema automatske odluke

      select * into v_r from public.answer_reviews where id = (x ->> 'id')::bigint for update;
      if not found then
        v_fehler := v_fehler || jsonb_build_object('id', x ->> 'id', 'grund', 'unbekannte ID');
        continue;
      end if;
      if not public.admin_review_erlaubt(v_r.id) then -- 44-06
        v_fehler := v_fehler || jsonb_build_object('id', v_r.id, 'grund', 'nur für Admin');
        continue;
      end if;
      if v_r.status <> 'pending' then
        v_fehler := v_fehler || jsonb_build_object('id', v_r.id, 'grund', 'schon entschieden');
        continue;
      end if;
      if v_art not in ('alias', 'neu', 'heute', 'falsch') then -- 45-01b2: + heute
        v_fehler := v_fehler || jsonb_build_object('id', v_r.id, 'grund', 'Art muss alias, neu, heute oder falsch sein');
        continue;
      end if;

      -- alias smije pokazivati samo na odgovor s popisa; 65-04b2: popis na jeziku upisa, KI vraća šifru (ili naziv kako stoji na popisu)
      v_ziel := null;
      v_ziel_kod := null;
      if v_art = 'alias' then
        select l.n, l.k into v_ziel, v_ziel_kod
          from jsonb_to_recordset(coalesce(public.admin_frage(v_r.id) -> 'liste', '[]'::jsonb)) as l(k text, n text)
         where l.k = v_ant or lower(l.n) = lower(coalesce(v_ant, ''))
         order by (l.k = v_ant) desc nulls last
         limit 1;
        if v_ziel is null then
          v_sicher := false;
          v_grund := btrim(coalesce(v_grund, '') || ' [Antwort nicht auf der Liste]');
        end if;
      end if;

      update public.answer_reviews set
        vorschlag = v_art,
        vorschlag_antwort = coalesce(v_ziel, v_ant),
        vorschlag_sicher = v_sicher,
        vorschlag_lustig = v_lustig,
        vorschlag_grund = v_grund,
        vorschlag_at = now()
      where id = v_r.id;

      -- 45-01b2 (odluka Kresimira 29. 11. 2026): KI kad je siguran odlučuje SVE četiri (alias, falsch, heute, neu = dauerhaft); nesigurno ostaje adminu
      if v_sicher and v_art in ('alias', 'falsch', 'heute', 'neu') then
        v_res := public.review_entscheiden(v_r.id, case v_art when 'neu' then 'dauerhaft' else v_art end,
                                           case when v_art in ('neu', 'heute') then coalesce(v_ant, v_r.sample) else v_ziel end,
                                           'Vorschlag LLM: ' || coalesce(v_grund, ''), 'llm', (select auth.uid()), v_ziel_kod);
        update public.answer_reviews set grund_kod = v_kod where id = v_r.id; -- 65-04a
        v_jobs := v_jobs + coalesce((v_res ->> 'preracun')::integer, 0);
        n_auto := n_auto + 1;
      else
        n_offen := n_offen + 1;
      end if;
    exception when others then
      v_fehler := v_fehler || jsonb_build_object('id', x ->> 'id', 'grund', sqlerrm);
    end;
  end loop;

  return jsonb_build_object('angewendet', n_auto, 'fuer_dich', n_offen, 'fehler', v_fehler, 'preracun', v_jobs);
end;
$$;

-- ---------- odluka admina (+ šifra) ----------
drop function if exists public.admin_decide(bigint, text, text, text, text);

create or replace function public.admin_decide(p_review bigint, p_action text, p_canonical text default null, p_reason text default null, p_grund text default null, p_kod text default null)
returns jsonb
language plpgsql
security definer
set search_path = ''
as $$
declare
  v_res jsonb;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if not public.admin_review_erlaubt(p_review) then raise exception 'nur für Admin'; end if; -- 44-06: igra koju admin smije
  v_res := public.review_entscheiden(p_review, p_action, p_canonical, p_reason, 'admin', (select auth.uid()), p_kod); -- 65-04b2: + šifra
  -- 65-04a: razlog kao kod (igrač ga vidi na svom jeziku); interna bilješka = p_reason
  update public.answer_reviews
     set grund_kod = case when p_action = 'pending' then null
                          when public.moderation_grund_ok(case p_action when 'dauerhaft' then 'neu' else p_action end, lower(p_grund)) then lower(p_grund)
                          when p_action = 'falsch' then 'passt_nicht'
                          else null end
   where id = p_review;
  return v_res;
end;
$$;
revoke all on function public.admin_decide(bigint, text, text, text, text, text) from public, anon;
grant execute on function public.admin_decide(bigint, text, text, text, text, text) to authenticated;

-- provjera: select sprache, status, count(*), count(antwort_kod) from public.answer_reviews group by 1, 2 order by 1, 2;
--   admin → Inhalte › Antworten: oznaka jezika na kartici, filtar „Sprache“; prompt KI-ja: popis „Code: Name“ na jeziku upisa.
