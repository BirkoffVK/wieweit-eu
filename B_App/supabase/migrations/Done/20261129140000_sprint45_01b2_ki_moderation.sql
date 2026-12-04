-- Sprint 45-01b2 (odluka Kresimira 29. 11. 2026): KI-moderacija je OSNOVA – poluautomatski, bez API-ja: po paketu prompt u međuspremnik → KI →
-- odgovor u jedno polje → „Anwenden“, za svaki jezik (igru) posebno. Kad je KI siguran, odluka se primjenjuje odmah za SVE vrste:
-- alias, falsch, heute (novo u formatu) i neu (= dauerhaft); nesigurno ostaje adminu („Für dich“).
-- admin_vorschlaege prepisana iz 20261129110000_sprint44_06_admin_sprache_spiel.sql – promijenjeni samo provjera vrste i uvjet automatske primjene.

-- prijedlog smije biti i „heute“ (ograničenje bez imena iz 03g se zamjenjuje)
do $$
declare c text;
begin
  for c in select conname from pg_constraint
            where conrelid = 'public.answer_reviews'::regclass and contype = 'c'
              and pg_get_constraintdef(oid) ilike '%vorschlag%alias%neu%falsch%' loop
    execute format('alter table public.answer_reviews drop constraint %I', c);
  end loop;
end $$;
alter table public.answer_reviews add constraint answer_reviews_vorschlag_check check (vorschlag in ('alias', 'neu', 'heute', 'falsch'));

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
