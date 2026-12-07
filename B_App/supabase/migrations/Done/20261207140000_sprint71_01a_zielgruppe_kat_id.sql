-- Sprint 71-01a (odluke Kresimira 7. 12. 2026): ciljna skupina u pitanjima i odgovorima, kat_id sa skupinom.
-- Jedna transakcija. Igrača još nema; sve veze na kat_id prepisane (kao 20261207100300_ed02_D).
begin;

-- 1) skupina: ed_01 → de-DE; odgovori dobivaju skupinu svog pitanja
update public.katalog_fragen set zielgruppe = 'de-DE' where zielgruppe is null;
alter table public.katalog_fragen alter column zielgruppe set not null;
alter table public.katalog_antworten add column if not exists zielgruppe text references public.zielgruppen (id);
update public.katalog_antworten a set zielgruppe = f.zielgruppe
  from public.katalog_fragen f where f.edition = a.edition and f.code = a.frage_code and a.zielgruppe is null;
-- novi odgovori (moderacija, prijedlozi, uvoz) dobivaju skupinu svog pitanja sami
create or replace function public.katalog_antworten_zielgruppe_setzen()
returns trigger language plpgsql set search_path = ''
as $$
begin
  if new.zielgruppe is null then
    select f.zielgruppe into new.zielgruppe from public.katalog_fragen f where f.edition = new.edition and f.code = new.frage_code;
  end if;
  return new;
end;
$$;
drop trigger if exists katalog_antworten_zielgruppe on public.katalog_antworten;
create trigger katalog_antworten_zielgruppe before insert on public.katalog_antworten
  for each row execute function public.katalog_antworten_zielgruppe_setzen();
alter table public.katalog_antworten alter column zielgruppe set not null;
create index if not exists katalog_antworten_zielgruppe_idx on public.katalog_antworten (zielgruppe);
comment on column public.katalog_antworten.zielgruppe is 'Sprint 71-01a: ciljna skupina u kojoj odgovor vrijedi';

-- 2) kat_id sa skupinom: kat_<skupina>_e<izdanje>_<šifra>
drop view if exists public.katalog_fragen_spiel;
alter table public.katalog_fragen alter column kat_id set expression as
  ('kat_' || lower(replace(zielgruppe, '-', '')) || '_e' || edition || '_' || replace(code, '.', '_'));

-- 3) veze: kat_eNN_… → kat_dede_eNN_… (sva pitanja su sada de-DE)
update public.journey_answers       set question_id = regexp_replace(question_id, '^kat_e([0-9]{2})_', 'kat_dede_e\1_') where question_id ~ '^kat_e([0-9]{2})_';
update public.answer_daily_stats    set question_id = regexp_replace(question_id, '^kat_e([0-9]{2})_', 'kat_dede_e\1_') where question_id ~ '^kat_e([0-9]{2})_';
update public.answer_reviews        set question_id = regexp_replace(question_id, '^kat_e([0-9]{2})_', 'kat_dede_e\1_') where question_id ~ '^kat_e([0-9]{2})_';
update public.answer_rules          set question_id = regexp_replace(question_id, '^kat_e([0-9]{2})_', 'kat_dede_e\1_') where question_id ~ '^kat_e([0-9]{2})_';
update public.frage_zaehler         set question_id = regexp_replace(question_id, '^kat_e([0-9]{2})_', 'kat_dede_e\1_') where question_id ~ '^kat_e([0-9]{2})_';
update public.frage_zaehler_sprache set question_id = regexp_replace(question_id, '^kat_e([0-9]{2})_', 'kat_dede_e\1_') where question_id ~ '^kat_e([0-9]{2})_';
update public.katalog_stufen        set kat_id      = regexp_replace(kat_id,      '^kat_e([0-9]{2})_', 'kat_dede_e\1_') where kat_id ~ '^kat_e([0-9]{2})_';
update public.tag_pakete set fragen = (select array_agg(regexp_replace(x, '^kat_e([0-9]{2})_', 'kat_dede_e\1_') order by i) from unnest(fragen) with ordinality u(x, i));
update public.daily_offers        set public_day = regexp_replace(public_day::text, '"kat_e([0-9]{2})_', '"kat_dede_e\1_', 'g')::jsonb where public_day::text like '%"kat\_e%';
update public.daily_offer_content set full_day   = regexp_replace(full_day::text,   '"kat_e([0-9]{2})_', '"kat_dede_e\1_', 'g')::jsonb where full_day::text   like '%"kat\_e%';
update public.spieler_wissen      set listen     = regexp_replace(listen::text,     '"kat_e([0-9]{2})_', '"kat_dede_e\1_', 'g')::jsonb where listen::text     like '%"kat\_e%';

-- 4) pogled: težina unutar (skupina, izdanje)
create or replace view public.katalog_fragen_spiel as
with top5 as (
  select a.edition, a.frage_code as code,
         (array_agg(t.pv_monat order by t.pv_monat desc))[1:5] as pv
    from public.katalog_antworten a
    join public.katalog_fragen f0 on f0.edition = a.edition and f0.code = a.frage_code
    left join public.zielgruppen z on z.id = f0.zielgruppe
    join public.katalog_antworten_text t on t.edition = a.edition and t.code = a.code and t.sprache = coalesce(z.sprache, 'de')
   where t.pv_monat is not null
   group by a.edition, a.frage_code
),
rang as (
  select f.edition, f.code,
         (row_number() over (partition by f.zielgruppe, f.edition
                             order by f.leichtigkeit desc,
                                      coalesce(p.pv[cardinality(p.pv) / 2 + 1], 0) desc,
                                      f.code) - 0.5)
         / count(*) over (partition by f.zielgruppe, f.edition) as p
    from public.katalog_fragen f
    left join top5 p on p.edition = f.edition and p.code = f.code
   where f.leichtigkeit is not null and f.status = 'bereit' and f.freigabe and f.aktiv
)
select f.kat_id,
       f.edition,
       f.code,
       coalesce(f.bereich, g.bereich) as bereich,
       coalesce(f.meta ->> 'schwierigkeit',
                case when r.p is null then 'mittel'
                     when r.p < 4.0 / 7 then 'leicht'
                     when r.p < 6.0 / 7 then 'mittel'
                     else 'schwer' end) as stufe,
       f.untergruppe as basis,
       f.kurzliste,
       coalesce(f.typ, 'geschlossen') as typ,
       f.zielgruppe
  from public.katalog_fragen f
  left join public.katalog_gruppen g on g.edition = f.edition and g.kod = f.gruppe
  left join rang r on r.edition = f.edition and r.code = f.code
 where f.status = 'bereit' and f.freigabe and f.aktiv;
grant select on public.katalog_fragen_spiel to service_role;
revoke all on public.katalog_fragen_spiel from public, anon, authenticated;

-- 5) funkcije koje čitaju izdanje i šifru iz kat_id
-- fragen_texte: kat_id s oznakom skupine
CREATE OR REPLACE FUNCTION public.fragen_texte(p_ids text[], p_sprache text)
 RETURNS jsonb
 LANGUAGE sql
 STABLE SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
  select coalesce(jsonb_object_agg(q.id, jsonb_strip_nulls(jsonb_build_object('frage', t.frage, 'grenzen', t.grenzen))), '{}'::jsonb)
    from unnest(coalesce(p_ids, '{}')) as q (id)
    join public.katalog_fragen_text t
      on t.edition = substring(q.id from '^kat_(?:[a-z]+_)?e(\d{2})_')
     and t.code = replace(substring(q.id from '^kat_(?:[a-z]+_)?e\d{2}_(\d{2}_\d{2}_\d{2})$'), '_', '.')
     and t.sprache = left(p_sprache, 2)
   where cardinality(p_ids) <= 2000;
$function$;

-- katalog_kod_der_frage: kat_id s oznakom skupine
CREATE OR REPLACE FUNCTION public.katalog_kod_der_frage(p_question text, p_kod text)
 RETURNS boolean
 LANGUAGE sql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
  select exists (
    select 1 from public.katalog_antworten a
     where a.code = p_kod
       and a.edition = substring(p_question from '^kat_(?:[a-z]+_)?e(\d{2})_')
       and a.frage_code = replace(substring(p_question from '^kat_(?:[a-z]+_)?e\d{2}_(\d{2}_\d{2}_\d{2})$'), '_', '.'));
$function$;

-- katalog_frage_text: kat_id s oznakom skupine
CREATE OR REPLACE FUNCTION public.katalog_frage_text(p_question text, p_sprache text)
 RETURNS text
 LANGUAGE sql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
  select t.frage from public.katalog_fragen_text t
   where p_question is not null
     and t.edition = substring(p_question from '^kat_(?:[a-z]+_)?e(\d{2})_')
     and t.code = replace(substring(p_question from '^kat_(?:[a-z]+_)?e\d{2}_(\d{2}_\d{2}_\d{2})$'), '_', '.')
     and t.sprache = p_sprache;
$function$;

-- katalog_antwort_kod: kat_id s oznakom skupine
CREATE OR REPLACE FUNCTION public.katalog_antwort_kod(p_question text, p_name text, p_sprache text DEFAULT 'de'::text)
 RETURNS text
 LANGUAGE sql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
  select a.code
    from public.katalog_antworten a
    join public.katalog_antworten_text t on t.edition = a.edition and t.code = a.code and t.sprache = p_sprache
   where a.edition = substring(p_question from '^kat_(?:[a-z]+_)?e(\d{2})_')
     and a.frage_code = replace(substring(p_question from '^kat_(?:[a-z]+_)?e\d{2}_(\d{2}_\d{2}_\d{2})$'), '_', '.')
     and (t.name = p_name or p_name = any (t.aliase))
   order by (t.name = p_name) desc
   limit 1;
$function$;

-- katalog_antwort_neu: kat_id s oznakom skupine
CREATE OR REPLACE FUNCTION public.katalog_antwort_neu(p_question text, p_name text, p_upis text, p_sprache text DEFAULT 'de'::text)
 RETURNS text
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  v_ed text := substring(p_question from '^kat_(?:[a-z]+_)?e(\d{2})_');
  v_fc text := replace(substring(p_question from '^kat_(?:[a-z]+_)?e\d{2}_(\d{2}_\d{2}_\d{2})$'), '_', '.');
  v_kod text;
  v_nr int;
begin
  if v_ed is null or v_fc is null or coalesce(btrim(p_name), '') = '' then return null; end if;
  if not exists (select 1 from public.katalog_fragen where edition = v_ed and code = v_fc) then return null; end if;
  -- 1. već postoji (naziv ili alias, na jeziku upisa)
  v_kod := public.katalog_antwort_kod(p_question, p_name, p_sprache);
  if v_kod is not null then return v_kod; end if;
  -- 2. sljedeća slobodna šifra (zaključavanje po pitanju – dva admina istodobno ne dobiju istu šifru)
  perform pg_advisory_xact_lock(hashtext('katalog_antwort:' || v_ed || ':' || v_fc));
  select coalesce(max(nullif(substring(a.code from '_(\d+)$'), '')::int), 0) + 1 into v_nr
    from public.katalog_antworten a where a.edition = v_ed and a.frage_code = v_fc;
  v_kod := v_fc || '_' || lpad(v_nr::text, 3, '0');
  insert into public.katalog_antworten (edition, code, frage_code, status, jackpot, neu, aktiv, quelle_sprache)
  values (v_ed, v_kod, v_fc, 'Aktivno', false, 'spieler', true, p_sprache);
  insert into public.katalog_antworten_text (edition, code, sprache, name, aliase, pv_quelle, qa)
  values (v_ed, v_kod, p_sprache, btrim(p_name),
          case when p_upis is not null and lower(btrim(p_upis)) <> lower(btrim(p_name)) then array[btrim(p_upis)] else '{}' end,
          'spieler', 'neu');
  return v_kod;
end;
$function$;

commit;
notify pgrst, 'reload schema';
select public.katalog_stufen_aktualisieren() as stufen;
