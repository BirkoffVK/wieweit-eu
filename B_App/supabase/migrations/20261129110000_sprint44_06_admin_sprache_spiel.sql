-- Sprint 44-06 (odluke Kresimira 28. 11. 2026): admin – jezik sučelja i igra koja se administrira, odvojeno.
-- Temelj: admins.ui_sprache / admins.spiele, provjera igre u redu za pregled i radnjama nad odgovorima. Uloge i delegiranje: Sprint 45-03.
-- Funkcije su prepisane iz zadnje migracije u kojoj su definirane – dodane su samo provjere/filtar igre; ostalo je doslovna kopija.
-- admin_queue i admin_pending_count dobivaju parametar p_spiel (i admin_queue stupac spiel) – zato drop + create.
-- Izvori (zadnja definicija):
--   admin_queue: 20261118230000_sprint03g_llm.sql
--   admin_pending_count: 20261118170000_sprint03a_moderation.sql
--   admin_decide: 20261118230000_sprint03g_llm.sql
--   admin_frage: 20261118170000_sprint03a_moderation.sql
--   admin_lustig: 20261118170000_sprint03a_moderation.sql
--   admin_vorschlaege: 20261118230000_sprint03g_llm.sql
--   admin_statistik_spiele: 20261124100000_sprint22_statistik.sql

-- ---------- admins: jezik sučelja i igre ----------
-- ui_sprache: jezik admina (null = osnova de-DE); spiele: glavne igre koje admin smije administrirati (s njihovim Regio ligama),
-- null = sve (Kresimir). Igra koja se trenutačno administrira bira se u zaglavlju admina (pamti se u pregledniku).
alter table public.admins
  add column if not exists ui_sprache text check (ui_sprache is null or ui_sprache ~ '^[a-z]{2}-[A-Z]{2}$'),
  add column if not exists spiele text[];
comment on column public.admins.ui_sprache is '44-06: jezik sučelja admina (null = de-DE)';
comment on column public.admins.spiele is '44-06: glavne igre koje admin smije (null = sve); uloge: Sprint 45-03';

-- smije li prijavljeni admin ovu igru (Regio liga → njezina glavna igra)
create or replace function public.admin_spiel_erlaubt(p_spiel text)
returns boolean language sql stable security definer set search_path = ''
as $$
  select public.is_admin()
     and exists (select 1 from public.admins a
                  where a.user_id = (select auth.uid())
                    and (a.spiele is null or public.spiel_haupt(p_spiel) = any (a.spiele)))
$$;

-- smije li admin odgovor (igra dana u kojem je upisan)
create or replace function public.admin_review_erlaubt(p_review bigint)
returns boolean language sql stable security definer set search_path = ''
as $$
  select public.admin_spiel_erlaubt((select o.country from public.answer_reviews r
                                       join public.daily_offers o on o.id = r.daily_offer_id
                                      where r.id = p_review))
$$;

-- zaglavlje admina: jezik sučelja i igre koje admin smije (redom, s jezikom i zonom)
create or replace function public.admin_ich()
returns jsonb language plpgsql stable security definer set search_path = ''
as $$
declare a public.admins;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  select * into a from public.admins where user_id = (select auth.uid());
  return jsonb_build_object(
    'ui_sprache', a.ui_sprache,
    'alle', a.spiele is null,
    'spiele', coalesce((select jsonb_agg(jsonb_build_object('id', s.id, 'name', s.name, 'sprache', s.sprache, 'zeitzone', s.zeitzone)
                                         order by s.reihenfolge, s.id)
                          from public.spiele s
                         where s.art = 'haupt' and (a.spiele is null or s.id = any (a.spiele))), '[]'::jsonb));
end;
$$;

create or replace function public.admin_ui_sprache_setzen(p_ui text)
returns text language plpgsql security definer set search_path = ''
as $$
declare v text := nullif(btrim(coalesce(p_ui, '')), '');
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if v is not null and v !~ '^[a-z]{2}-[A-Z]{2}$' then raise exception 'sprache:ui_ungueltig' using errcode = 'P0001'; end if;
  update public.admins set ui_sprache = v where user_id = (select auth.uid());
  return v;
end;
$$;

revoke execute on function public.admin_spiel_erlaubt(text), public.admin_review_erlaubt(bigint), public.admin_ich(),
  public.admin_ui_sprache_setzen(text) from public, anon;
grant execute on function public.admin_spiel_erlaubt(text), public.admin_review_erlaubt(bigint), public.admin_ich(),
  public.admin_ui_sprache_setzen(text) to authenticated, service_role;

-- ---------- funkcije ----------
drop function if exists public.admin_queue(text, date, integer);
drop function if exists public.admin_pending_count();

create function public.admin_queue(p_status text default 'pending', p_from date default null, p_limit integer default 200, p_spiel text default null)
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
  select r.id, r.daily_offer_id, o.country, o.game_date, r.question_id, m.direction, m.pos,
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
    and public.admin_spiel_erlaubt(o.country)
    and (p_spiel is null or public.spiel_haupt(o.country) = p_spiel)
   order by s.spieler desc, r.first_entered_at
   limit greatest(1, least(coalesce(p_limit, 200), 2000));
end;
$$;

create function public.admin_pending_count(p_spiel text default null)
returns integer
language plpgsql
stable
security definer
set search_path = ''
as $$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return (select count(*)::integer from public.answer_reviews r join public.daily_offers o on o.id = r.daily_offer_id
           where r.status = 'pending' and public.admin_spiel_erlaubt(o.country)
             and (p_spiel is null or public.spiel_haupt(o.country) = p_spiel));
end;
$$;

create or replace function public.admin_decide(p_review bigint, p_action text, p_canonical text default null, p_reason text default null)
returns jsonb
language plpgsql
security definer
set search_path = ''
as $$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if not public.admin_review_erlaubt(p_review) then raise exception 'nur für Admin'; end if; -- 44-06: igra koju admin smije
  return public.review_entscheiden(p_review, p_action, p_canonical, p_reason, 'admin', (select auth.uid()));
end;
$$;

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
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if not public.admin_review_erlaubt(p_review) then raise exception 'nur für Admin'; end if; -- 44-06: igra koju admin smije
  select * into v_r from public.answer_reviews where id = p_review;
  if not found then raise exception 'Eintrag % nicht gefunden', p_review; end if;
  select c.full_day into v_day from public.daily_offer_content c where c.daily_offer_id = v_r.daily_offer_id;

  select s.q into v_q
    from (
      select value as q from jsonb_array_elements(coalesce(v_day -> 'hin', '[]'::jsonb))
      union all
      select value from jsonb_array_elements(coalesce(v_day -> 'rueck', '[]'::jsonb))
      union all
      select value from jsonb_each(coalesce(v_day -> 'routenfragen', '{}'::jsonb))
    ) s
   where s.q ->> 'id' = v_r.question_id
   limit 1;

  return jsonb_build_object(
    'id', v_r.question_id,
    'frage', v_q ->> 'frage',
    'grenzen', v_q ->> 'grenzen',
    'typ', v_q ->> 'typ',
    'antworten', (select coalesce(jsonb_agg(a ->> 'n' order by a ->> 'n'), '[]'::jsonb)
                    from jsonb_array_elements(coalesce(v_q -> 'antworten', '[]'::jsonb)) a),
    'regeln', (select coalesce(jsonb_agg(jsonb_build_object('upis', ru.display, 'art', ru.kind, 'antwort', ru.canonical)
                                         order by ru.created_at), '[]'::jsonb)
                 from public.answer_rules ru where ru.question_id = v_r.question_id)
  );
end;
$$;

create or replace function public.admin_lustig(p_review bigint, p_lustig boolean, p_reason text default null)
returns jsonb
language plpgsql
security definer
set search_path = ''
as $$
declare
  v_old public.answer_reviews;
  v_new public.answer_reviews;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if not public.admin_review_erlaubt(p_review) then raise exception 'nur für Admin'; end if; -- 44-06: igra koju admin smije
  select * into v_old from public.answer_reviews where id = p_review for update;
  if not found then raise exception 'Eintrag % nicht gefunden', p_review; end if;

  update public.answer_reviews set
    lustig = p_lustig,
    lustig_at = case when p_lustig is null then null else now() end
  where id = p_review
  returning * into v_new;

  insert into public.moderation_events (review_id, actor, action, before, after, reason)
  values (p_review, (select auth.uid()),
          case when p_lustig then 'lustig_ja' when not p_lustig then 'lustig_nein' else 'lustig_offen' end,
          to_jsonb(v_old), to_jsonb(v_new), p_reason);

  return to_jsonb(v_new);
end;
$$;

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
      if not public.admin_review_erlaubt(v_r.id) then -- 44-06
        v_fehler := v_fehler || jsonb_build_object('id', v_r.id, 'grund', 'nur für Admin');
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

create or replace function public.admin_statistik_spiele()
returns jsonb
language plpgsql stable security definer set search_path = ''
as $$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return (select coalesce(jsonb_agg(jsonb_build_object('spiel', x.country, 'name', coalesce(sp.name, x.country))
                                    order by coalesce(sp.reihenfolge, 999), x.country), '[]'::jsonb)
            from (select distinct o.country from public.daily_offers o) x
            left join public.spiele sp on sp.id = x.country
           where public.admin_spiel_erlaubt(x.country));
end;
$$;

-- prava kao prije (03a/03g): samo prijavljeni; funkcije same provjeravaju is_admin()
revoke execute on function public.admin_queue(text, date, integer, text), public.admin_pending_count(text) from public, anon;
grant execute on function public.admin_queue(text, date, integer, text), public.admin_pending_count(text) to authenticated, service_role;
