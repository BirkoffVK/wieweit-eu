# prijedlozi/<oznaka>.json (Haiku batch + Claudeov pregled) → SQL: nova skupina kao kopija izvora u bazi (es-ES / fr-FR, 152 zajednička pitanja)
# + regionalni aliasi, novi odgovori (šifre _900+), tekst pitanja, isključenja; nazivi grupa iz izvora s imenom zemlje. freigabe = false, qa '00'.
#   py -X utf8 spoji.py  →  py -X utf8 sql_bauen.py
import json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
D = Path(__file__).resolve().parent
sys.path.insert(0, str(D))
from var import VARIJANTE

OUT = Path('C:/B_U_26/wieweit-eu/B_App/supabase/migrations')
PREFIX = '20261214284000_var152_'
GLAVA = ('-- Varijante 152 zajedničkih pitanja (es-MX/AR/CL/CO/PE/VE iz es-ES, fr-BE iz fr-FR), Haiku Batch + Claudeov pregled, 14. 12. 2026. '
         'Izvor: B_App/_tmp/varijante_152/sql_bauen.py – ne uređivati ručno.\n')
# Claudeov pregled: izbaci promašaje
VAN_N = {('ars', '17.04.03', 'Día de la Independencia de Paraguay'), ('ars', '16.03.02', 'Dendy')}
T_RUCNO = {('ars', '16.04.01'): 'Nombra un componente de hardware de una computadora de escritorio o notebook.'}
ADJ = {'mxs': ('México', 'mexican'), 'ars': ('Argentina', 'argentin'), 'cls': ('Chile', 'chilen'), 'cos': ('Colombia', 'colombian'),
       'pes': ('Perú', 'peruan'), 'ves': ('Venezuela', 'venezolan')}


def q(s):
    return s.replace("'", "''")


def grupa_naziv(v, t):
    if v == 'bef':
        return t.replace('de France', 'de Belgique').replace('en France', 'en Belgique').replace('France :', 'Belgique :')
    zem, a = ADJ[v]
    t = t.replace('de España', f'de {zem}')
    for es, sufiks in (('españolas', 'as'), ('españoles', 'os'), ('española', 'a'), ('español', 'o')):
        t = t.replace(es, a + sufiks)
    return t


def main():
    for f in OUT.glob(PREFIX + '*'):
        f.unlink()
    for i, (v, (izv, zg, geb, naziv, _hr, _zem)) in enumerate(VARIJANTE.items(), 1):
        p = json.loads((D / 'prijedlozi' / f'{v}.json').read_text(encoding='utf-8'))
        T = {}
        for c, t in p['T'].items():
            t = T_RUCNO.get((v, c), t).replace('Nombrá', 'Nombra')
            if '(' in t and 'promjen' in t or not t.endswith(('.', '?')):
                continue
            T[c] = t
        T.update({c: t for (vv, c), t in T_RUCNO.items() if vv == v})
        A = [{'code': c, 'al': al} for c, al in p['A'].items()]
        N = []
        for c, L in p['N'].items():
            for k, x in enumerate([x for x in L if (v, c, x[0]) not in VAN_N]):
                N.append({'code': f'{c}_{900 + k}', 'frage': c, 'name': x[0], 'al': x[1:]})
        X = list(p['X'])
        tq = f"(select code from public.katalog_fragen where zielgruppe = '{izv}' and razina = 'zajednicko' and aktiv)"
        s = GLAVA + f'-- {zg} ({v}) iz {izv}: {len(T)} tekstova pitanja, {sum(len(a["al"]) for a in A)} aliasa, {len(N)} novih odgovora, {len(X)} isključeno\n'
        s += (f"insert into public.zielgruppen (id, sprache, gebiet, name, dodatni_jezici, sortierung)\n"
              f"select '{zg}', '{v}', '{geb}', '{q(naziv)}', '{{}}', coalesce(max(sortierung), 0) + 1 from public.zielgruppen\non conflict (id) do nothing;\n")
        s += (f"insert into public.katalog_fragen (edition, zielgruppe, code, gruppe, untergruppe, bereich, typ, komplett, kurzliste, modus, status, freigabe,\n"
              f"  status_katalog, leichtigkeit, geltung, antworten_art, vorlage, quelle, stand, entstanden, meta, qa, aktiv, quelle_sprache, razina)\n"
              f"select k.edition, '{zg}', k.code, k.gruppe, k.untergruppe, k.bereich, k.typ, k.komplett, k.kurzliste, k.modus, k.status, false,\n"
              f"  k.status_katalog, k.leichtigkeit, k.geltung, k.antworten_art, k.vorlage, 'claude 2026-12-14 ({zg} iz {izv}, Haiku)', '2026-12-14', k.entstanden, k.meta, '00', k.aktiv, '{v}', k.razina\n"
              f"  from public.katalog_fragen k where k.zielgruppe = '{izv}' and k.razina = 'zajednicko' and k.aktiv\non conflict do nothing;\n")
        s += (f"insert into public.katalog_fragen_text (edition, zielgruppe, code, sprache, frage, grenzen, frage_quelle, qa)\n"
              f"select t.edition, '{zg}', t.code, '{v}', coalesce(x.frage, t.frage), t.grenzen, t.frage_quelle, '00'\n"
              f"  from public.katalog_fragen_text t left join jsonb_to_recordset($ex${json.dumps([{'code': c, 'frage': t} for c, t in T.items()], ensure_ascii=False)}$ex$::jsonb)"
              f" as x(code text, frage text) on x.code = t.code\n"
              f"  where t.zielgruppe = '{izv}' and t.code in {tq}\non conflict do nothing;\n")
        s += (f"insert into public.katalog_antworten (edition, zielgruppe, code, frage_code, status, jackpot, neu, qa, aktiv, quelle_sprache)\n"
              f"select a.edition, '{zg}', a.code, a.frage_code, a.status, a.jackpot, a.neu, '00', a.aktiv and not (a.code = any(array[{', '.join(chr(39) + x + chr(39) for x in X)}]::text[])), '{v}'\n"
              f"  from public.katalog_antworten a where a.zielgruppe = '{izv}' and a.frage_code in {tq}\non conflict do nothing;\n")
        s += (f"insert into public.katalog_antworten_text (edition, zielgruppe, code, sprache, name, aliase, artikel, pv_monat, pv_quelle, pv_hinweis, pv_zeitraum, pv_excel, qa)\n"
              f"select t.edition, '{zg}', t.code, '{v}', t.name, t.aliase || coalesce(x.al, '{{}}'), t.artikel, t.pv_monat, t.pv_quelle, t.pv_hinweis, t.pv_zeitraum, t.pv_excel, '00'\n"
              f"  from public.katalog_antworten_text t join public.katalog_antworten a on a.zielgruppe = t.zielgruppe and a.edition = t.edition and a.code = t.code\n"
              f"  left join jsonb_to_recordset($ex${json.dumps(A, ensure_ascii=False)}$ex$::jsonb) as x(code text, al text[]) on x.code = t.code\n"
              f"  where t.zielgruppe = '{izv}' and a.frage_code in {tq}\non conflict do nothing;\n")
        if N:
            nj = json.dumps(N, ensure_ascii=False)
            s += (f"insert into public.katalog_antworten (edition, zielgruppe, code, frage_code, status, jackpot, neu, qa, aktiv, quelle_sprache)\n"
                  f"select '02', '{zg}', x.code, x.frage, 'Aktivno', false, null, '00', true, '{v}'\n"
                  f"  from jsonb_to_recordset($ex${nj}$ex$::jsonb) as x(code text, frage text, name text, al text[])\non conflict do nothing;\n")
            s += (f"insert into public.katalog_antworten_text (edition, zielgruppe, code, sprache, name, aliase, qa)\n"
                  f"select '02', '{zg}', x.code, '{v}', x.name, coalesce(x.al, '{{}}'), '00'\n"
                  f"  from jsonb_to_recordset($ex${nj}$ex$::jsonb) as x(code text, frage text, name text, al text[])\non conflict do nothing;\n")
        if v == 'bef':
            zam = [('de France', 'de Belgique'), ('en France', 'en Belgique'), ('France :', 'Belgique :')]
        else:
            zem, a = ADJ[v]
            zam = [('de España', f'de {zem}'), ('españolas', a + 'as'), ('españoles', a + 'os'), ('española', a + 'a'), ('español', a + 'o')]
        izraz = 'g.name'
        for x, y in zam:
            izraz = f"replace({izraz}, '{q(x)}', '{q(y)}')"
        s += (f"insert into public.gruppen_namen (zielgruppe, kod, name, qa)\nselect '{zg}', g.kod, {izraz}, 'ki'\n"
              f"  from public.gruppen_namen g where g.zielgruppe = '{izv}'\non conflict do nothing;\n")
        (OUT / f'{PREFIX}{i:02d}_{v}.sql').write_text(s, encoding='utf-8')
        print(v, zg, 'T', len(T), 'A', sum(len(a['al']) for a in A), 'N', len(N), 'X', len(X))


main()
