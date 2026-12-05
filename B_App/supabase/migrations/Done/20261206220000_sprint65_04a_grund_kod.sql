-- Sprint 65-04a (Kresimir 5. 12. 2026: KI mora izabrati jedan od mogućih razloga koje imamo prevedene na sve jezike): razlog odluke kao KOD.
--   answer_reviews.grund_kod           – kod razloga (odbijanje: igrač ga vidi kao tekst moderation.grund_<kod> na svom jeziku)
--   moderation_grund_ok(art, kod)      – popis dopuštenih kodova po vrsti odluke
--       falsch: passt_nicht | grenzen | sachlich_falsch | zu_allgemein | unvollstaendig | kein_begriff | unangemessen
--       alias: schreibweise | synonym      neu: fehlt_in_liste      heute: aktuell        (priznati – vidi samo admin)
--   admin_vorschlaege – KI vraća kod; nevaljan kod → nema automatske odluke (ide adminu); slobodni tekst ostaje samo interna bilješka (reason)
--   admin_decide      – + p_grund (kod s popisa; odbijanje bez koda → passt_nicht); p_reason = interna bilješka, igrač je nikad ne vidi
--   meine_meldungen   – 'grund' = kod (dosad slobodni tekst)
-- Izvori: admin_vorschlaege 20261129140000_sprint45_01b2_ki_moderation.sql, admin_decide 20261129110000_sprint44_06_admin_sprache_spiel.sql, meine_meldungen 20261206210000_sprint65_02b_anzeige_sprache.sql – promijenjeni samo označeni dijelovi.
-- Pokretanje: Supabase → SQL Editor → cijela datoteka → Run (ponovno pokretanje je bezopasno).

alter table public.answer_reviews add column if not exists grund_kod text;
comment on column public.answer_reviews.grund_kod is '65-04a: kod razloga odluke (moderation_grund_ok) – tekst za igrača iz tekstova sučelja (moderation.grund_<kod>)';

create or replace function public.moderation_grund_ok(p_art text, p_kod text)
returns boolean
language sql immutable
as $$
  select case p_art
           when 'falsch' then p_kod in ('passt_nicht', 'grenzen', 'sachlich_falsch', 'zu_allgemein', 'unvollstaendig', 'kein_begriff', 'unangemessen')
           when 'alias' then p_kod in ('schreibweise', 'synonym')
           when 'neu' then p_kod = 'fehlt_in_liste'
           when 'heute' then p_kod = 'aktuell'
           else false end;
$$;

drop function if exists public.admin_decide(bigint, text, text, text);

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

      -- 45-01b2 (odluka Kresimira 29. 11. 2026): KI kad je siguran odlučuje SVE četiri (alias, falsch, heute, neu = dauerhaft); nesigurno ostaje adminu
      if v_sicher and v_art in ('alias', 'falsch', 'heute', 'neu') then
        v_res := public.review_entscheiden(v_r.id, case v_art when 'neu' then 'dauerhaft' else v_art end,
                                           case when v_art in ('neu', 'heute') then coalesce(v_ant, v_r.sample) else v_ziel end,
                                           'Vorschlag LLM: ' || coalesce(v_grund, ''), 'llm', (select auth.uid()));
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

create or replace function public.admin_decide(p_review bigint, p_action text, p_canonical text default null, p_reason text default null, p_grund text default null)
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
  v_res := public.review_entscheiden(p_review, p_action, p_canonical, p_reason, 'admin', (select auth.uid()));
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
revoke all on function public.admin_decide(bigint, text, text, text, text) from public, anon;
grant execute on function public.admin_decide(bigint, text, text, text, text) to authenticated;

create or replace function public.meine_meldungen()
returns jsonb
language sql stable security definer set search_path = public
as $$
  select coalesce(jsonb_agg(z.m order by z.zeit desc), '[]'::jsonb)
    from (
      select jsonb_build_object(
               'd', o.game_date, 'spiel', o.country,
               'frage', coalesce(public.katalog_frage_text(r.question_id, public.anzeige_sprache()), (select e->>'frage' from jsonb_array_elements(coalesce(o.public_day->'fragen', o.public_day->'hin')) e where e->>'id' = r.question_id limit 1),
                                 r.question_id),
               'text', ae.raw_text, 'status', r.status::text, 'antwort', coalesce(public.katalog_antwort_text(r.antwort_kod, public.anzeige_sprache()), r.canonical), 'grund', r.grund_kod) as m,
             coalesce(ae.entered_at, ae.created_at) as zeit
        from public.answer_entries ae
        join public.answer_reviews r on r.id = ae.review_id
        join public.journeys j on j.id = ae.journey_id
        join public.daily_offers o on o.id = j.daily_offer_id
       where j.owner_id = (select auth.uid())
         and (select auth.uid()) is not null
         and o.game_date > public.game_today() - 14
       order by coalesce(ae.entered_at, ae.created_at) desc
       limit 10
    ) z;
$$;
