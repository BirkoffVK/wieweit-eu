# SQL za ed_02 (7. 12. 2026, odobrenje Kresimira):
#   A) stara pitanja ed_02 (23, Sprint 59) → ed_01 (šifre ostaju, kat_id kat_e01_…)
#   B) pomoćna tablica _ed02_import puni se iz de-DE/<grupa>.tsv u blokovima ≤ 1 MB
#   C) 168 pitanja + odgovori u ed_02 (freigabe = false do novog generatora), drugi jezici kopirani iz ed_01, pv iz de
# Poziv: python alati/sql_ed02.py  → datoteke u B_App/supabase/migrations/
import os, glob
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MIG = os.path.join(D, '..', '..', '..', 'supabase', 'migrations')
TS = '2026120710'

def q(s): return "'" + s.replace("'", "''") + "'"
def arr(a):
    xs = [x for x in a.split('|') if x]
    return "array[" + ",".join(q(x) for x in xs) + "]::text[]" if xs else "'{}'::text[]"

FC = "code, gruppe, untergruppe, bereich, typ, komplett, kurzliste, modus, status, freigabe, status_katalog, leichtigkeit, geltung, antworten_art, vorlage, quelle, stand, entstanden, meta, version, qa, aktiv, geaendert, quelle_sprache"
A = f"""-- ed_02 A (7. 12. 2026): stara pitanja ed_02 (Sprint 59) premještena u ed_01; šifre ostaju, kat_id kat_e01_…
begin;
insert into public.katalog_fragen (edition, {FC})
select '01', code, gruppe, untergruppe, bereich, typ, komplett, kurzliste, modus, status, freigabe, status_katalog, leichtigkeit, geltung, antworten_art, vorlage, quelle, stand, entstanden, meta, version, qa, aktiv, now(), quelle_sprache
  from public.katalog_fragen where edition = '02';
insert into public.katalog_fragen_text (edition, code, sprache, frage, grenzen, frage_quelle, version, qa, geaendert)
select '01', code, sprache, frage, grenzen, frage_quelle, version, qa, now() from public.katalog_fragen_text where edition = '02';
insert into public.katalog_antworten (edition, code, frage_code, status, jackpot, neu, version, qa, aktiv, geaendert, quelle_sprache)
select '01', code, frage_code, status, jackpot, neu, version, qa, aktiv, now(), quelle_sprache from public.katalog_antworten where edition = '02';
insert into public.katalog_antworten_text (edition, code, sprache, name, aliase, artikel, pv_monat, pv_quelle, pv_hinweis, pv_zeitraum, pv_excel, version, qa, geaendert)
select '01', code, sprache, name, aliase, artikel, pv_monat, pv_quelle, pv_hinweis, pv_zeitraum, pv_excel, version, qa, now() from public.katalog_antworten_text where edition = '02';
delete from public.katalog_fragen where edition = '02';
commit;
"""

rows = []
for f in sorted(glob.glob(os.path.join(D, '[0-2][0-9].tsv'))):
    for l in open(f, encoding='utf-8'):
        p = l.rstrip('\n').split('\t')
        if p[0] in ('#', 'frage_code'): continue
        p += [''] * (8 - len(p))
        akt = p[6] not in ('inaktiv', 'entfernen')
        pv = p[4] if p[4] else 'null'
        rows.append(f"({q(p[0])},{q(p[1])},{q(p[2])},{arr(p[3])},{pv},{q(p[5]) if p[5] else 'null'},{'true' if akt else 'false'},{'true' if p[6]=='neu' else 'false'})")

files = [('A_ed01_umzug', A)]
head = "create table if not exists public._ed02_import (frage_code text, code text primary key, name text, aliase text[], pv int, quelle text, aktiv boolean, neu boolean);\n"
chunk, size, n = [], 0, 0
def flush():
    global chunk, size, n
    if not chunk: return
    n += 1
    sql = f"-- ed_02 B{n}: pomoćna tablica (de-DE/*.tsv)\n" + head + "insert into public._ed02_import values\n" + ",\n".join(chunk) + ";\n"
    files.append((f'B{n}_import', sql)); chunk, size = [], 0
for r in rows:
    if size + len(r) > 850_000: flush()
    chunk.append(r); size += len(r.encode('utf-8')) + 2
flush()

C = f"""-- ed_02 C (7. 12. 2026): 168 pitanja de-DE u ed_02 (freigabe = false do novog generatora)
-- odgovori iz _ed02_import (de: popravljeni nazivi, aliasi, pv); drugi jezici kopirani iz ed_01, pv preuzet iz de
begin;
insert into public.katalog_fragen (edition, {FC})
select '02', code, gruppe, untergruppe, bereich, typ, komplett, kurzliste, modus, status, false, status_katalog, leichtigkeit, geltung, antworten_art, vorlage, quelle, stand, entstanden, meta, 1, qa, true, now(), quelle_sprache
  from public.katalog_fragen f
 where f.edition = '01' and f.code in (select distinct frage_code from public._ed02_import);
insert into public.katalog_fragen_text (edition, code, sprache, frage, grenzen, frage_quelle, version, qa, geaendert)
select '02', code, sprache, frage, grenzen, frage_quelle, 1, qa, now()
  from public.katalog_fragen_text where edition = '01' and code in (select distinct frage_code from public._ed02_import);
insert into public.katalog_antworten (edition, code, frage_code, status, jackpot, neu, version, qa, aktiv, geaendert, quelle_sprache)
select '02', i.code, i.frage_code, case when i.aktiv then 'Aktivno' else 'Neaktivno' end, coalesce(a.jackpot, false),
       case when i.neu then 'ed02' else a.neu end, 1, coalesce(a.qa, 'neu'), i.aktiv, now(), coalesce(a.quelle_sprache, 'de')
  from public._ed02_import i left join public.katalog_antworten a on a.edition = '01' and a.code = i.code;
insert into public.katalog_antworten_text (edition, code, sprache, name, aliase, artikel, pv_monat, pv_quelle, pv_hinweis, pv_zeitraum, pv_excel, version, qa, geaendert)
select '02', i.code, 'de', i.name, i.aliase, t.artikel, i.pv, i.quelle, t.pv_hinweis, t.pv_zeitraum, t.pv_excel, 1, coalesce(t.qa, 'neu'), now()
  from public._ed02_import i left join public.katalog_antworten_text t on t.edition = '01' and t.code = i.code and t.sprache = 'de';
insert into public.katalog_antworten_text (edition, code, sprache, name, aliase, artikel, pv_monat, pv_quelle, pv_hinweis, pv_zeitraum, pv_excel, version, qa, geaendert)
select '02', t.code, t.sprache, t.name, t.aliase, t.artikel, i.pv, i.quelle, t.pv_hinweis, t.pv_zeitraum, t.pv_excel, 1, t.qa, now()
  from public.katalog_antworten_text t join public._ed02_import i on i.code = t.code
 where t.edition = '01' and t.sprache <> 'de';
drop table public._ed02_import;
commit;
"""
files.append(('C_ed02_einfuegen', C))
os.makedirs(MIG, exist_ok=True)
for k, (nm, sql) in enumerate(files):
    p = os.path.join(MIG, f"{TS}{k:02d}00_ed02_{nm}.sql")
    open(p, 'w', encoding='utf-8', newline='\n').write(sql)
    print(os.path.basename(p), len(sql.encode('utf-8')))
print('redaka', len(rows))
