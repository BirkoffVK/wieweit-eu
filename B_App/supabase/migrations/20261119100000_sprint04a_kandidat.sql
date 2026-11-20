-- Wie weit? – Sprint 04a: po pitanju igrač kandidira najviše JEDAN nepriznati odgovor za ulazak na popis
-- Pokretanje: Supabase → SQL Editor → zalijepiti cijelu datoteku → Run (jednom, nakon migracija Sprinta 03).
--
-- Odluke Kresimira (19. 11. 2026, A_Doku/AC_Sprint/04_…, toč. 17):
-- - po pitanju najviše jedan kandidat; igrač ga sam bira NAKON vožnje (akcija `kandidat` u Edge Function „fahrt“)
-- - samo jedan nepriznati upis na pitanju → automatski kandidat (nema što birati)
-- - pitanje s pogođenim poljem → nema kandidata (pogođeno polje ostaje, 03b)
-- - rok: do kraja dana igre (23:59 Europe/Berlin), samo službena vožnja
-- - u red za pregled (answer_reviews/answer_entries) ulaze samo kandidati; ostali upisi ostaju samo u journey_answers.attempts
-- - preračun (03b) uzima kandidata umjesto „prvog priznatog pokušaja po vremenu“ (Edge Function, eingabeNeu)
-- Zamjenjuje okidač iz 03a (answer_entries_from_answer); redci spremljeni prije ove migracije ostaju kakvi jesu
-- (kandidat_upisi = null → stari način preračuna).

-- ───────────────────────── journey_answers: kandidat ─────────────────────────
alter table public.journey_answers
  add column kandidat_upisi jsonb,             -- zamrznuti popis nepriznatih upisa [{nr, text, norm, zeit}]; null = redak prije 04a
  add column candidate_no smallint,            -- izabrani kandidat: nr iz kandidat_upisi (0 = konačni upis polja, 1, 2 … = pokušaj)
  add column candidate_auto boolean not null default false,  -- automatski (jedini upis)
  add column candidate_at timestamptz;

-- trag: igrač je izabrao kandidata
alter table public.journey_events drop constraint if exists journey_events_event_check;
alter table public.journey_events add constraint journey_events_event_check
  check (event in ('hin_completed', 'rueck_completed', 'recalculated', 'owner_changed', 'superseded', 'kandidat'));

-- ───────────────────────── prije upisa: popis upisa i automatski kandidat ─────────────────────────
-- upisi = krivi pokušaji (attempts [{text, grund, norm?, zeit?}], redom) + konačni upis bez pogotka
-- (ako nije isti kao neki pokušaj; bez upisa iz Testmodusa); isti normalizirani oblik samo jednom (prvi)
create or replace function public.journey_answers_kandidat()
returns trigger
language plpgsql
security definer
set search_path = ''
as $$
begin
  new.candidate_no := null;
  new.candidate_auto := false;
  new.candidate_at := null;
  if new.canonical is not null then
    new.kandidat_upisi := '[]'::jsonb;  -- polje pogođeno → nema kandidata
    return new;
  end if;

  select coalesce(jsonb_agg(jsonb_build_object('nr', d.no, 'text', d.txt, 'norm', d.norm, 'zeit', d.zeit) order by (d.no = 0), d.no), '[]'::jsonb)
    into new.kandidat_upisi
    from (
      select distinct on (x.norm) x.no, left(x.txt, 200) as txt, x.norm, x.zeit
        from (
          select t.ord::smallint as no,
                 btrim(t.a ->> 'text') as txt,
                 coalesce(nullif(t.a ->> 'norm', ''), lower(btrim(t.a ->> 'text'))) as norm,
                 case when t.a ->> 'zeit' ~ '^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}' then t.a ->> 'zeit' end as zeit
            from jsonb_array_elements(coalesce(new.attempts, '[]'::jsonb)) with ordinality as t(a, ord)
          union all
          select 0::smallint, btrim(new.raw_answer), new.normalized,
                 case when new.answered_at is not null then to_char(new.answered_at at time zone 'UTC', 'YYYY-MM-DD"T"HH24:MI:SS"Z"') end
           where btrim(new.raw_answer) <> ''
             and new.recognition not like 'Test %'
             and not exists (
               select 1 from jsonb_array_elements(coalesce(new.attempts, '[]'::jsonb)) a
                where lower(btrim(a ->> 'text')) = lower(btrim(new.raw_answer)))
        ) x
       where coalesce(x.txt, '') <> ''
         and coalesce(x.norm, '') <> ''
       order by x.norm, (x.no = 0), x.no
    ) d;

  if jsonb_array_length(new.kandidat_upisi) = 1 then
    new.candidate_no := (new.kandidat_upisi -> 0 ->> 'nr')::smallint;
    new.candidate_auto := true;
    new.candidate_at := now();
  end if;
  return new;
end;
$$;

create trigger journey_answers_kandidat
  before insert on public.journey_answers
  for each row execute function public.journey_answers_kandidat();

-- ───────────────────────── kandidat → red za pregled ─────────────────────────
-- upiše izabranog kandidata u answer_reviews/answer_entries; trajno pravilo ga rješava odmah;
-- ako je isti upis već priznat (npr. drugi igrač), vožnja ide u red za preračun (samo danas i jučer)
create or replace function public.kandidat_eintragen(p_journey uuid, p_direction public.direction, p_position smallint)
returns bigint
language plpgsql
security definer
set search_path = ''
as $$
declare
  v_a public.journey_answers;
  v_e jsonb;
  v_offer bigint;
  v_date date;
  v_done timestamptz;
  v_zeit timestamptz;
  v_review bigint;
  v_status public.review_status;
  v_rule public.answer_rules;
begin
  select * into v_a from public.journey_answers
   where journey_id = p_journey and direction = p_direction and position = p_position;
  if not found or v_a.candidate_no is null then return null; end if;

  select e into v_e
    from jsonb_array_elements(coalesce(v_a.kandidat_upisi, '[]'::jsonb)) e
   where (e ->> 'nr')::smallint = v_a.candidate_no
   limit 1;
  if v_e is null then return null; end if;

  select j.daily_offer_id, o.game_date,
         coalesce(case when p_direction = 'hin' then j.hin_completed_at else j.rueck_completed_at end, now())
    into v_offer, v_date, v_done
    from public.journeys j
    join public.daily_offers o on o.id = j.daily_offer_id
   where j.id = p_journey;

  v_zeit := case when v_e ->> 'zeit' ~ '^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}' then (v_e ->> 'zeit')::timestamptz end;

  insert into public.answer_reviews as r (daily_offer_id, question_id, normalized, sample, first_entered_at)
  values (v_offer, v_a.question_id, v_e ->> 'norm', v_e ->> 'text', coalesce(v_zeit, v_done))
  on conflict (daily_offer_id, question_id, normalized) do update
    set first_entered_at = least(r.first_entered_at, excluded.first_entered_at)
  returning r.id, r.status into v_review, v_status;

  insert into public.answer_entries (review_id, journey_id, direction, position, attempt_no, raw_text, entered_at, field_hit)
  values (v_review, p_journey, p_direction, p_position, v_a.candidate_no, v_e ->> 'text', v_zeit, false)
  on conflict (journey_id, direction, position, attempt_no) do nothing;

  if v_status = 'pending' then
    -- već postoji trajna odluka za ovaj upis → riješi automatski (i preračunaj ako treba)
    select * into v_rule from public.answer_rules
     where question_id = v_a.question_id and normalized = v_e ->> 'norm';
    if found then
      update public.answer_reviews set
        status = v_rule.kind,
        canonical = v_rule.canonical,
        auto = true,
        decided_at = now()
      where id = v_review;
      if v_rule.kind <> 'falsch' then
        insert into public.recalc_jobs (journey_id, reason)
        values (p_journey, 'rule:' || v_rule.id)
        on conflict (journey_id, reason) do nothing;
      end if;
    end if;
  elsif v_status in ('heute', 'dauerhaft', 'alias') and v_date >= public.game_today() - 1 then
    insert into public.recalc_jobs (journey_id, reason)
    values (p_journey, 'kandidat:' || v_review)
    on conflict (journey_id, reason) do nothing;
  end if;

  return v_review;
end;
$$;

-- ───────────────────────── nakon upisa: automatski kandidat u red ─────────────────────────
-- (zamjenjuje tijelo okidača iz 03a; okidač journey_answers_to_review ostaje isti)
create or replace function public.answer_entries_from_answer()
returns trigger
language plpgsql
security definer
set search_path = ''
as $$
begin
  if new.candidate_no is null then return new; end if;
  -- greška ovdje nikad ne smije srušiti spremanje službene vožnje (upozorenje u logu)
  begin
    perform public.kandidat_eintragen(new.journey_id, new.direction, new.position);
  exception when others then
    raise warning 'kandidat_eintragen (%, %, %): %', new.journey_id, new.direction, new.position, sqlerrm;
  end;
  return new;
end;
$$;

-- ───────────────────────── igrač bira kandidata (Edge Function, akcija kandidat) ─────────────────────────
-- poruke greške igrač vidi (njemački)
create or replace function public.kandidat_waehlen(p_owner uuid, p_journey uuid, p_direction text, p_position smallint, p_nr smallint)
returns jsonb
language plpgsql
security definer
set search_path = ''
as $$
declare
  v_j public.journeys;
  v_date date;
  v_a public.journey_answers;
  v_dir public.direction;
  v_review bigint;
  v_status public.review_status;
begin
  if p_direction not in ('hin', 'rueck') then raise exception 'Unbekannte Richtung'; end if;
  v_dir := p_direction::public.direction;

  select j.* into v_j from public.journeys j where j.id = p_journey for update;
  if not found or v_j.owner_id <> p_owner then raise exception 'Fahrt nicht gefunden'; end if;
  if v_j.superseded_at is not null then raise exception 'Nur für die offizielle Fahrt'; end if;
  select o.game_date into v_date from public.daily_offers o where o.id = v_j.daily_offer_id;
  if v_date <> public.game_today() then raise exception 'Einreichen ist nur bis Mitternacht des Spieltags möglich'; end if;

  select * into v_a from public.journey_answers
   where journey_id = p_journey and direction = v_dir and position = p_position
   for update;
  if not found then raise exception 'Frage nicht gefunden'; end if;
  if v_a.candidate_no is not null then raise exception 'Für diese Frage ist schon eine Antwort eingereicht'; end if;
  if coalesce(jsonb_array_length(v_a.kandidat_upisi), 0) = 0 then raise exception 'Bei dieser Frage gibt es nichts einzureichen'; end if;
  if not exists (select 1 from jsonb_array_elements(v_a.kandidat_upisi) e where (e ->> 'nr')::smallint = p_nr) then
    raise exception 'Antwort nicht gefunden';
  end if;

  update public.journey_answers set
    candidate_no = p_nr,
    candidate_auto = false,
    candidate_at = now()
  where journey_id = p_journey and direction = v_dir and position = p_position;

  v_review := public.kandidat_eintragen(p_journey, v_dir, p_position);
  select status into v_status from public.answer_reviews where id = v_review;

  insert into public.journey_events (journey_id, owner_id, event, data)
  values (p_journey, p_owner, 'kandidat',
          jsonb_build_object('direction', p_direction, 'position', p_position, 'nr', p_nr, 'review', v_review));

  return jsonb_build_object('review', v_review, 'status', v_status);
end;
$$;

-- ───────────────────────── prava: samo server ─────────────────────────
revoke execute on function public.journey_answers_kandidat(), public.kandidat_eintragen(uuid, public.direction, smallint),
  public.kandidat_waehlen(uuid, uuid, text, smallint, smallint)
  from public, anon, authenticated;
grant execute on function public.kandidat_eintragen(uuid, public.direction, smallint),
  public.kandidat_waehlen(uuid, uuid, text, smallint, smallint)
  to service_role;
