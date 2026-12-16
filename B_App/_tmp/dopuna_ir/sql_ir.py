# SQL za upis spojene dopune IR lige (spojeno.json iz spoji_ir.py) u izvor lige, edition 02.
# Novi odgovori: šifra <pitanje>_<NNN> iza najveće postojeće (max.json), status Aktivno, pv 400 (poznatost 1 – dugi rep).
# Tekst na jeziku izvora + jezicima koji su kopija izvora (APEN: chi = it); ostali jezici regije idu kroz prijevod (Batch).
# Aliasi postojećim odgovorima: dopisuju se na iste jezike.
# Pokretanje: py -X utf8 sql_ir.py apen --izvor claude   (samo odgovori tog izvora; aliasi samo iz tog izvora nisu odvojeni → --aliasi da|ne)
import json, sys
from pathlib import Path
OV = Path(__file__).parent
MIG = OV.parent.parent / 'supabase' / 'migrations'
REG = {'apen': ('it-APEN', 'it', ['it', 'chi']), 'dach': ('de-DACH', 'de', ['de']), 'exyu': ('hr-EXYU', 'hr', ['hr'])}
reg = sys.argv[1]; izvor = sys.argv[sys.argv.index('--izvor') + 1]
aliasi_da = '--aliasi' in sys.argv and sys.argv[sys.argv.index('--aliasi') + 1] == 'da'
zg, izv_j, jezici = REG[reg]
dat = sys.argv[sys.argv.index('--datoteka') + 1] if '--datoteka' in sys.argv else 'spojeno.json'   # DACH: konacno.json (nakon Haiku + Sonnet pregleda)
d = json.loads((OV / reg / dat).read_text(encoding='utf-8'))
mx = json.loads((OV / reg / 'max.json').read_text(encoding='utf-8'))
HINW = f'Dopuna dugi rep ({izvor}{", Haiku+Sonnet pregled" if dat != "spojeno.json" else ""}), 2026-12-15'
PREF = f'20261215120000_ir_{reg}_dopuna_{izvor}'
red, upd = [], []
for k in sorted(d):
    n = mx[k]
    for a in d[k]['novi']:
        if izvor != 'sve' and a[-1] != '@' + izvor: continue
        n += 1
        red.append({'c': f'{k}_{n:03d}', 'f': k, 'n': a[0], 'a': a[1:-1][:5]})
    if aliasi_da and k.startswith('22.01') and (OV / reg / 'odgovori' / izvor / f'{k}.txt').exists():
        upd += [{'c': c, 'a': al} for c, al in d[k]['aliasi'].items()]
for f in MIG.glob(PREF + '_*.sql'): f.unlink()
dijelovi = []
for i in range(0, len(red), 2500):
    dio = red[i:i + 2500]
    data = json.dumps(dio, ensure_ascii=False).replace("'", "''")
    w = f"with d as (select * from jsonb_to_recordset('{data}'::jsonb) as x(c text, f text, n text, a text[]))\n"
    s = (f"insert into public.katalog_antworten (edition, zielgruppe, code, frage_code, status, jackpot, version, qa, aktiv, quelle_sprache)\n"
         f"{w}select '02', '{zg}', c, f, 'Aktivno', false, 1, '00', true, '{izv_j}' from d on conflict do nothing;\n")
    for j in jezici:
        s += (w + f"insert into public.katalog_antworten_text (edition, zielgruppe, code, sprache, name, aliase, pv_monat, pv_quelle, pv_hinweis, version, qa)\n"
              f"select '02', '{zg}', d.c, '{j}', d.n, coalesce(d.a, '{{}}'), 400, 'schaetzung', '{HINW}', 1, '00' from d\n"
              f"join public.katalog_antworten k on k.edition = '02' and k.zielgruppe = '{zg}' and k.code = d.c\n"
              f"on conflict (edition, zielgruppe, code, sprache) do nothing;\n")
    dijelovi.append(s)
if upd:
    data = json.dumps(upd, ensure_ascii=False).replace("'", "''")
    s = ''
    for j in jezici:
        s += (f"update public.katalog_antworten_text t set aliase = t.aliase || x.a, geaendert = now()\n"
              f"from jsonb_to_recordset('{data}'::jsonb) as x(c text, a text[])\n"
              f"where t.edition = '02' and t.zielgruppe = '{zg}' and t.sprache = '{j}' and t.code = x.c;\n")
    dijelovi.append(s)
for i, s in enumerate(dijelovi, 1):
    p = MIG / f'{PREF}_{i:02d}.sql'
    p.write_text(f'-- IR {zg}: dopuna dugog repa ({izvor}), dio {i}. Generira _tmp/dopuna_ir/sql_ir.py\nbegin;\n{s}commit;\n', encoding='utf-8')
    print(p.name, p.stat().st_size // 1024, 'KB')
print('novih', len(red), 'aliasa (odgovora)', len(upd))
