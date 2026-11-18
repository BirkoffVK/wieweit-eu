-- Wie weit? – Sprint 03g: LLM-pomoć u adminu (ručni način: prompt → Claude → odgovor → „Anwenden“)
-- Pokretanje: Supabase → SQL Editor → zalijepiti cijelu datoteku → Run (jednom, nakon 03a–03e).
--
-- Odluke Kresimira (18. 11. 2026, večer, A_Doku/AC_Sprint/03_…):
-- - 8 fiksnih grupa (Hin 1–2 … Rück 7–8); prompt slaže admin stranica, ovdje samo podaci i primjena
-- - „Anwenden“: siguran Alias (na postojeći odgovor) i sigurno falsch provode se odmah; lustig samo kao oznaka;
--   novi točni odgovori i sve nesigurno ostaju Kresimiru s prijedlogom i obrazloženjem
-- - trag odluke: „Vorschlag LLM“ (moderation_events.via = 'llm'); svaka odluka se može poništiti („zurück“)

-- ───────────────────────── prijedlog uz upis ─────────────────────────
alter table public.answer_reviews
  add column vorschlag text check (vorschlag in ('alias', 'neu', 'falsch')),
  add column vorschlag_antwort text,               -- alias: postojeći odgovor; neu: predloženo ime
  add column vorschlag_sicher boolean,
  add column vorschlag_lustig boolean,
  add column vorschlag_grund text,
  add column vorschlag_at timestamptz,
  add column decided_via text check (decided_via in ('admin', 'llm', 'auto'));

alter table public.moderation_events
  add column via text not null default 'admin' check (via in ('admin', 'llm', 'auto'));

-- ───────────────────────── pitanje iz sadržaja dana ─────────────────────────
create or replace function public.frage_aus_tag(p_offer bigint, p_question text)
returns jsonb
language sql
stable
security definer
set search_path = ''
as $$
  select s.q
    from public.daily_offer_content c
    cross join lateral (
      select value as q from jsonb_array_elements(coalesce(c.full_day -> 'hin', '[]'::jsonb))
      union all
      select value from jsonb_array_elements(coalesce(c.full_day -> 'rueck', '[]'::jsonb))
      union all
      select value from jsonb_each(coalesce(c.full_day -> 'routenfragen', '{}'::jsonb))
    ) s
   where c.daily_offer_id = p_offer
     and s.q ->> 'id' = p_question
   limit 1
$$;

-- ───────────────────────── odluka (zajednička za admina i LLM) ─────────────────────────
-- isto kao admin_decide iz 03a, uz izvor odluke (p_via) i izvršitelja (p_actor)
create or replace function public.review_entscheiden(
  p_review bigint, p_action text, p_canonical text, p_reason text, p_via text, p_actor uuid)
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
    reason = p_reason,
    auto = false,
    decided_by = case when v_status = 'pending' then null else p_actor end,
    decided_at = case when v_status = 'pending' then null else now() end,
    decided_via = case when v_status = 'pending' then null else p_via end
  where id = p_review
  returning * into v_new;

  if v_status in ('dauerhaft', 'alias', 'falsch') then
    insert into public.answer_rules as ru (question_id, normalized, kind, display, canonical, review_id)
    values (v_new.question_id, v_new.normalized, v_status, v_old.sample, v_new.canonical, v_new.id)
    on conflict (question_id, normalized) do update set
      kind = excluded.kind,
      display = excluded.display,
      canonical = excluded.canonical,
      review_id = excluded.review_id,
      yaml_done_at = null,
      updated_at = now();
  else
    delete from public.answer_rules where review_id = v_new.id;
  end if;

  insert into public.moderation_events (review_id, actor, action, before, after, reason, via)
  values (p_review, p_actor, p_action, to_jsonb(v_old), to_jsonb(v_new), p_reason, p_via)
  returning id into v_event;

  if v_old.status is distinct from v_new.status or v_old.canonical is distinct from v_new.canonical then
    v_jobs := public.recalc_enqueue(p_review, 'review:' || p_review || ':' || v_event);
  end if;

  return jsonb_build_object('review', to_jsonb(v_new), 'preracun', v_jobs);
end;
$$;

-- admin_decide (isti potpis kao u 03a) sada koristi zajedničku funkciju
create or replace function public.admin_decide(p_review bigint, p_action text, p_canonical text default null, p_reason text default null)
returns jsonb
language plpgsql
security definer
set search_path = ''
as $$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return public.review_entscheiden(p_review, p_action, p_canonical, p_reason, 'admin', (select auth.uid()));
end;
$$;

-- ───────────────────────── red za pregled: + mjesto pitanja i prijedlog ─────────────────────────
-- p_status: 'pending', 'heute', 'dauerhaft', 'alias', 'falsch', 'erledigt' (sve osim pending) ili null = sve
drop function public.admin_queue(text, date, integer);
create function public.admin_queue(p_status text default 'pending', p_from date default null, p_limit integer default 200)
returns table (
  id bigint,
  daily_offer_id bigint,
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
  decided_at timestamptz
)
language plpgsql
stable
security definer
set search_path = ''
as $$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return query
  select r.id, r.daily_offer_id, o.game_date, r.question_id, m.direction, m.pos,
         r.normalized, r.sample,
         array(select distinct e2.raw_text from public.answer_entries e2 where e2.review_id = r.id limit 5),
         r.status, r.canonical, r.lustig, r.auto, r.decided_via,
         r.vorschlag, r.vorschlag_antwort, r.vorschlag_sicher, r.vorschlag_lustig, r.vorschlag_grund,
         s.anzahl, s.spieler, public.recalc_impact(r.id),
         r.first_entered_at, r.decided_at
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
     and (p_from is null or o.game_date >= p_from)
   order by s.spieler desc, r.first_entered_at
   limit greatest(1, least(coalesce(p_limit, 200), 2000));
end;
$$;

-- ───────────────────────── LLM: prijedlozi i „Anwenden“ ─────────────────────────
-- p: [{id, art: alias|neu|falsch, antwort, sicher: bool, lustig: bool, grund}]
-- vraća {angewendet, fuer_dich, fehler[{id, grund}], preracun}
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
  v_sicher boolean;
  v_lustig boolean;
  v_grund text;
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

      select * into v_r from public.answer_reviews where id = (x ->> 'id')::bigint for update;
      if not found then
        v_fehler := v_fehler || jsonb_build_object('id', x ->> 'id', 'grund', 'unbekannte ID');
        continue;
      end if;
      if v_r.status <> 'pending' then
        v_fehler := v_fehler || jsonb_build_object('id', v_r.id, 'grund', 'schon entschieden');
        continue;
      end if;
      if v_art not in ('alias', 'neu', 'falsch') then
        v_fehler := v_fehler || jsonb_build_object('id', v_r.id, 'grund', 'Art muss alias, neu oder falsch sein');
        continue;
      end if;

      -- alias smije pokazivati samo na odgovor s popisa (ime se preuzima točno kako stoji na popisu)
      v_ziel := null;
      if v_art = 'alias' then
        select a ->> 'n' into v_ziel
          from jsonb_array_elements(coalesce(public.frage_aus_tag(v_r.daily_offer_id, v_r.question_id) -> 'antworten', '[]'::jsonb)) a
         where lower(a ->> 'n') = lower(coalesce(v_ant, ''))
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

      if v_sicher and v_art in ('alias', 'falsch') then
        v_res := public.review_entscheiden(v_r.id, v_art, v_ziel, 'Vorschlag LLM: ' || coalesce(v_grund, ''), 'llm', (select auth.uid()));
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

-- ───────────────────────── prava ─────────────────────────
revoke execute on function public.frage_aus_tag(bigint, text),
  public.review_entscheiden(bigint, text, text, text, text, uuid)
  from public, anon, authenticated;
grant execute on function public.frage_aus_tag(bigint, text),
  public.review_entscheiden(bigint, text, text, text, text, uuid)
  to service_role;

revoke execute on function public.admin_queue(text, date, integer), public.admin_vorschlaege(jsonb),
  public.admin_decide(bigint, text, text, text)
  from public, anon;
grant execute on function public.admin_queue(text, date, integer), public.admin_vorschlaege(jsonb),
  public.admin_decide(bigint, text, text, text)
  to authenticated, service_role;
