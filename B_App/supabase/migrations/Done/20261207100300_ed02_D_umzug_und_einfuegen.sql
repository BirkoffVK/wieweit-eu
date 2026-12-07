-- ed_02 D (7. 12. 2026, rješenje 1 – odobrenje Kresimira): šifra pitanja postoji samo u jednom izdanju
-- (katalog_fragen_code_uidx), kat_id = kat_e<izdanje>_<šifra> se računa sam. Zato:
--   * 168 pitanja de-DE (iz _ed02_import) premještaju se ed_01 → ed_02, odgovori iz _ed02_import (popravljeni)
--   * 23 stara pitanja ed_02 (Sprint 59) premještaju se ed_02 → ed_01 (sadržaj nepromijenjen)
--   * sve veze na kat_id prepisane: povijest/statistika, paketi dana, objave, JSON dana i znanja igrača
-- Jedna transakcija: prođe sve ili ništa. Na kraju se briše _ed02_import.
begin;

create temp table _m on commit drop as
  select code, '01'::text as old_ed, '02'::text as new_ed from (select distinct frage_code as code from public._ed02_import) x
  union all
  select code, '02', '01' from public.katalog_fragen where edition = '02';
alter table _m add column old_id text, add column new_id text;
update _m set old_id = 'kat_e' || old_ed || '_' || replace(code, '.', '_'),
              new_id = 'kat_e' || new_ed || '_' || replace(code, '.', '_');

create temp table _f  on commit drop as select f.* from public.katalog_fragen f join _m on f.edition = _m.old_ed and f.code = _m.code;
create temp table _ft on commit drop as select t.* from public.katalog_fragen_text t join _m on t.edition = _m.old_ed and t.code = _m.code;
create temp table _a  on commit drop as select a.* from public.katalog_antworten a join _m on a.edition = _m.old_ed and a.frage_code = _m.code;
create temp table _at on commit drop as select t.* from public.katalog_antworten_text t join _a on t.edition = _a.edition and t.code = _a.code;
create temp table _o  on commit drop as select o.* from public.katalog_objave o join _m on o.edition = _m.old_ed and o.code = _m.code;

delete from public.katalog_fragen f using _m where f.edition = _m.old_ed and f.code = _m.code;

insert into public.katalog_fragen (edition, code, gruppe, untergruppe, bereich, typ, komplett, kurzliste, modus, status, freigabe, status_katalog,
                                   leichtigkeit, geltung, antworten_art, vorlage, quelle, stand, entstanden, meta, version, qa, aktiv, geaendert, quelle_sprache)
select m.new_ed, f.code, f.gruppe, f.untergruppe, f.bereich, f.typ, f.komplett, f.kurzliste, f.modus, f.status, f.freigabe, f.status_katalog,
       f.leichtigkeit, f.geltung, f.antworten_art, f.vorlage, f.quelle, f.stand, f.entstanden, f.meta, f.version, f.qa, f.aktiv, now(), f.quelle_sprache
  from _f f join _m m on m.code = f.code;

insert into public.katalog_fragen_text (edition, code, sprache, frage, grenzen, frage_quelle, version, qa, geaendert)
select m.new_ed, t.code, t.sprache, t.frage, t.grenzen, t.frage_quelle, t.version, t.qa, now()
  from _ft t join _m m on m.code = t.code;

-- 23 stara (ed_02 → ed_01): odgovori nepromijenjeni
insert into public.katalog_antworten (edition, code, frage_code, status, jackpot, neu, version, qa, aktiv, geaendert, quelle_sprache)
select '01', a.code, a.frage_code, a.status, a.jackpot, a.neu, a.version, a.qa, a.aktiv, now(), a.quelle_sprache
  from _a a join _m m on m.code = a.frage_code and m.new_ed = '01';
insert into public.katalog_antworten_text (edition, code, sprache, name, aliase, artikel, pv_monat, pv_quelle, pv_hinweis, pv_zeitraum, pv_excel, version, qa, geaendert)
select '01', t.code, t.sprache, t.name, t.aliase, t.artikel, t.pv_monat, t.pv_quelle, t.pv_hinweis, t.pv_zeitraum, t.pv_excel, t.version, t.qa, now()
  from _at t join _a a on a.code = t.code join _m m on m.code = a.frage_code and m.new_ed = '01';

-- 168 de-DE (ed_01 → ed_02): odgovori iz _ed02_import
insert into public.katalog_antworten (edition, code, frage_code, status, jackpot, neu, version, qa, aktiv, geaendert, quelle_sprache)
select '02', i.code, i.frage_code, case when i.aktiv then 'Aktivno' else 'Neaktivno' end, coalesce(a.jackpot, false),
       case when i.neu then 'ed02' else a.neu end, coalesce(a.version, 1), coalesce(a.qa, 'neu'), i.aktiv, now(), coalesce(a.quelle_sprache, 'de')
  from public._ed02_import i left join _a a on a.code = i.code;
insert into public.katalog_antworten_text (edition, code, sprache, name, aliase, artikel, pv_monat, pv_quelle, pv_hinweis, pv_zeitraum, pv_excel, version, qa, geaendert)
select '02', i.code, 'de', i.name, i.aliase, t.artikel, i.pv, i.quelle, t.pv_hinweis, t.pv_zeitraum, t.pv_excel, coalesce(t.version, 1), coalesce(t.qa, 'neu'), now()
  from public._ed02_import i left join _at t on t.code = i.code and t.sprache = 'de';
insert into public.katalog_antworten_text (edition, code, sprache, name, aliase, artikel, pv_monat, pv_quelle, pv_hinweis, pv_zeitraum, pv_excel, version, qa, geaendert)
select '02', t.code, t.sprache, t.name, t.aliase, t.artikel, i.pv, i.quelle, t.pv_hinweis, t.pv_zeitraum, t.pv_excel, t.version, t.qa, now()
  from _at t join public._ed02_import i on i.code = t.code
 where t.sprache <> 'de';

-- objave dana s novim izdanjem
insert into public.katalog_objave (edition, code, spiel, tag, datum)
select m.new_ed, o.code, o.spiel, o.tag, o.datum from _o o join _m m on m.code = o.code;

-- veze na kat_id
update public.journey_answers      t set question_id = m.new_id from _m m where t.question_id = m.old_id;
update public.answer_daily_stats   t set question_id = m.new_id from _m m where t.question_id = m.old_id;
update public.answer_reviews       t set question_id = m.new_id from _m m where t.question_id = m.old_id;
update public.answer_rules         t set question_id = m.new_id from _m m where t.question_id = m.old_id;
update public.frage_zaehler        t set question_id = m.new_id from _m m where t.question_id = m.old_id;
update public.frage_zaehler_sprache t set question_id = m.new_id from _m m where t.question_id = m.old_id;
update public.katalog_stufen       t set kat_id      = m.new_id from _m m where t.kat_id      = m.old_id;
update public.tag_pakete p
   set fragen = (select array_agg(coalesce(m.new_id, u.x) order by u.i) from unnest(p.fragen) with ordinality u(x, i) left join _m m on m.old_id = u.x)
 where p.fragen && (select array_agg(old_id) from _m);
do $$
declare r record;
begin
  for r in select old_id, new_id from _m loop
    update public.daily_offers         set public_day = replace(public_day::text, '"' || r.old_id || '"', '"' || r.new_id || '"')::jsonb where public_day::text like '%"' || r.old_id || '"%';
    update public.daily_offer_content  set full_day   = replace(full_day::text,   '"' || r.old_id || '"', '"' || r.new_id || '"')::jsonb where full_day::text   like '%"' || r.old_id || '"%';
    update public.spieler_wissen       set listen     = replace(listen::text,     '"' || r.old_id || '"', '"' || r.new_id || '"')::jsonb where listen::text     like '%"' || r.old_id || '"%';
  end loop;
end $$;

drop table public._ed02_import;
commit;
