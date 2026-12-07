# Sprint 71-01a (odluke Kresimira 7. 12. 2026): ciljna skupina u pitanjima I odgovorima, kat_id sa skupinom.
#   * ed_01 → skupina de-DE (sve pitanja imaju skupinu)
#   * katalog_antworten.zielgruppe (iz pitanja), obje kolone NOT NULL
#   * kat_id = kat_<skupina bez crtice, mala slova>_e<izdanje>_<šifra>, npr. kat_dede_e02_06_01_01 (format kao web/scripts/katalog.mjs)
#   * sve veze na kat_id prepisane (kat_e… → kat_dede_e…), funkcije koje čitaju kat_id prihvaćaju oznaku skupine
#   * težina u pogledu: unutar (skupina, izdanje)
# Ulaz: definicije funkcija iz baze (fdefs.json, pg_get_functiondef). Poziv: python sprint71_01a.py <fdefs.json>
import json, os, re, sys
H = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(H, '..', 'migrations', '20261207140000_sprint71_01a_zielgruppe_kat_id.sql')
t = open(sys.argv[1], encoding='utf-8').read()
defs = {r['proname']: r['d'] for r in json.loads(t[t.index('{'):])['rows']}

funcs = []
for name in ['fragen_texte', 'katalog_kod_der_frage', 'katalog_frage_text', 'katalog_antwort_kod', 'katalog_antwort_neu']:
    d = defs[name].replace('\r\n', '\n')
    n1 = d.count("'^kat_e(\\d{2})_'"); n2 = d.count("'^kat_e\\d{2}_(\\d{2}_\\d{2}_\\d{2})$'")
    assert n1 >= 1 and n2 >= 1, (name, n1, n2)
    d = d.replace("'^kat_e(\\d{2})_'", "'^kat_(?:[a-z]+_)?e(\\d{2})_'")
    d = d.replace("'^kat_e\\d{2}_(\\d{2}_\\d{2}_\\d{2})$'", "'^kat_(?:[a-z]+_)?e\\d{2}_(\\d{2}_\\d{2}_\\d{2})$'")
    assert '^kat_e' not in d, name
    funcs.append(f"-- {name}: kat_id s oznakom skupine\n" + d.rstrip() + ";\n")

view_src = open(os.path.join(H, '..', 'migrations', 'Done', '20261207120000_sprint70_02_izdanja_ersetzen_sprache.sql'), encoding='utf-8').read()
view = re.search(r'create or replace view public\.katalog_fragen_spiel as.*?;\n', view_src, re.S).group(0)
a = "(row_number() over (partition by f.zielgruppe\n"
assert view.count(a) == 1
view = view.replace(a, "(row_number() over (partition by f.zielgruppe, f.edition\n")
b = "/ count(*) over (partition by f.zielgruppe) as p"
assert view.count(b) == 1
view = view.replace(b, "/ count(*) over (partition by f.zielgruppe, f.edition) as p")

RX = "'^kat_e([0-9]{2})_'"
sql = f"""-- Sprint 71-01a (odluke Kresimira 7. 12. 2026): ciljna skupina u pitanjima i odgovorima, kat_id sa skupinom.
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
update public.journey_answers       set question_id = regexp_replace(question_id, {RX}, 'kat_dede_e\\1_') where question_id ~ {RX};
update public.answer_daily_stats    set question_id = regexp_replace(question_id, {RX}, 'kat_dede_e\\1_') where question_id ~ {RX};
update public.answer_reviews        set question_id = regexp_replace(question_id, {RX}, 'kat_dede_e\\1_') where question_id ~ {RX};
update public.answer_rules          set question_id = regexp_replace(question_id, {RX}, 'kat_dede_e\\1_') where question_id ~ {RX};
update public.frage_zaehler         set question_id = regexp_replace(question_id, {RX}, 'kat_dede_e\\1_') where question_id ~ {RX};
update public.frage_zaehler_sprache set question_id = regexp_replace(question_id, {RX}, 'kat_dede_e\\1_') where question_id ~ {RX};
update public.katalog_stufen        set kat_id      = regexp_replace(kat_id,      {RX}, 'kat_dede_e\\1_') where kat_id ~ {RX};
update public.tag_pakete set fragen = (select array_agg(regexp_replace(x, {RX}, 'kat_dede_e\\1_') order by i) from unnest(fragen) with ordinality u(x, i));
update public.daily_offers        set public_day = regexp_replace(public_day::text, '"kat_e([0-9]{{2}})_', '"kat_dede_e\\1_', 'g')::jsonb where public_day::text like '%"kat\\_e%';
update public.daily_offer_content set full_day   = regexp_replace(full_day::text,   '"kat_e([0-9]{{2}})_', '"kat_dede_e\\1_', 'g')::jsonb where full_day::text   like '%"kat\\_e%';
update public.spieler_wissen      set listen     = regexp_replace(listen::text,     '"kat_e([0-9]{{2}})_', '"kat_dede_e\\1_', 'g')::jsonb where listen::text     like '%"kat\\_e%';

-- 4) pogled: težina unutar (skupina, izdanje)
{view}grant select on public.katalog_fragen_spiel to service_role;
revoke all on public.katalog_fragen_spiel from public, anon, authenticated;

-- 5) funkcije koje čitaju izdanje i šifru iz kat_id
{chr(10).join(funcs)}
commit;
notify pgrst, 'reload schema';
select public.katalog_stufen_aktualisieren() as stufen;
"""
open(OUT, 'w', encoding='utf-8', newline='\n').write(sql)
print(os.path.basename(OUT), len(sql), 'zagrade', sql.count('(') - sql.count(')'))
