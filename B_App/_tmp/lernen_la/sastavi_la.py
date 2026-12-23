# izlaz + ispravci -> final/la_*.json i SQL (upsert). py -X utf8 sastavi_la.py [sql]
import json, re, sys
import la
from pathlib import Path
w = la.rijeci()
red = {}
for i in la.PS:
    for l in la.tsv(la.D / 'izlaz' / f'{i}.tsv') + la.tsv(la.D / 'ispravci_S' / f'{i}.tsv'): red[l[1]] = l
for l in la.tsv(la.D / 'ispravci_SF.tsv'): red[l[1]] = l
WO = [{'kod': k, 'lema': w[k][2].strip(), 'anzeige': w[k][1].strip(), 'falsch': [x.strip() for x in w[k][3].split('|')]} for k in la.K if k in w]
SA, FR = [], []
def slova(satz, loes, abl):
    # praznina na pocetku recenice: svi odgovori velikim slovom; inace pocetno slovo kao u popisu rijeci (vlastita imena veliko)
    poc = re.search(r'(^|[.!?:]\s|[„“"\u2013-]\s?)\W*\{', satz) is not None and loes[:1].isupper()
    for a in abl:
        f = a['form']
        if poc: a['form'] = f[:1].upper() + f[1:]
        elif a['kod'] in w and w[a['kod']][1][:1].islower(): a['form'] = f[:1].lower() + f[1:]
    return abl
for k in la.K:
    for s in la.S[k]:
        l = red.get(s['satz_id'])
        if l: SA.append({'satz_id': s['satz_id'], 'kod': k, 'satz': l[2].strip(), 'loesung': re.search(r'\{([^}]*)\}', l[2]).group(1).strip(),
                         'ablenker': slova(l[2].strip(), re.search(r'\{([^}]*)\}', l[2]).group(1).strip(), [{'form': y.split(':', 1)[1].strip(), 'kod': y.split(':', 1)[0].strip()} for y in l[3].split('|')])})
    if k in la.F and la.F[k]['frage_id'] in red: FR.append({'frage_id': la.F[k]['frage_id'], 'text': red[la.F[k]['frage_id']][2].strip()})
print('W', len(WO), '/ 5804   S', len(SA), '/ 11602   F', len(FR), '/ 5507')
for n, v in (('woerter', WO), ('saetze', SA), ('fragen', FR)): (la.D / 'final' / f'la_{n}.json').write_text(json.dumps(v, ensure_ascii=False, indent=0), encoding='utf-8')
n = [x for x in SA if x['loesung'][:1].isupper() != x['ablenker'][0]['form'][:1].isupper() or len({a['form'][:1].isupper() for a in x['ablenker']}) > 1]
print('razlika u velikom slovu:', len(n)); print('\n'.join(f"  {x['satz']} | {[a['form'] for a in x['ablenker']]}" for x in n[:12]))
if 'sql' in sys.argv:
    assert (len(WO), len(SA), len(FR)) == (5804, 11602, 5507)
    out = la.D.parents[1] / 'supabase' / 'migrations'
    q = lambda s: "'" + s.replace("'", "''") + "'"
    G = '-- Lernen na latinski (la), 22. 12. 2026: agenti iz pretplate + nezavisni pregled. Izvor: B_App/_tmp/lernen_la/sastavi_la.py - ne uredjivati rucno.\n'
    D3 = {'1_woerter': ("insert into public.lern_woerter (kod, sprache, lema, anzeige, oblik, razina, cestoca, falsch)\nselect x.kod, 'la', x.lema, x.anzeige, null, d.razina, d.cestoca, x.falsch from (values\n",
            [f"({q(x['kod'])},{q(x['lema'])},{q(x['anzeige'])},array[{','.join(map(q, x['falsch']))}]::text[])" for x in WO],
            "\n) as x(kod, lema, anzeige, falsch)\njoin public.lern_woerter d on d.kod = x.kod and d.sprache = 'de'\non conflict (kod, sprache) do update set lema = excluded.lema, anzeige = excluded.anzeige, falsch = excluded.falsch, geaendert = now();\n"),
          '2_saetze': ("insert into public.lern_saetze (satz_id, sprache, kod, satz, loesung, ablenker) values\n",
            [f"({q(x['satz_id'])},'la',{q(x['kod'])},{q(x['satz'])},{q(x['loesung'])},{q(json.dumps(x['ablenker'], ensure_ascii=False))}::jsonb)" for x in SA],
            "\non conflict (satz_id, sprache) do update set satz = excluded.satz, loesung = excluded.loesung, ablenker = excluded.ablenker, geaendert = now();\n"),
          '3_fragen': ("insert into public.lern_fragen_text (frage_id, sprache, text) values\n",
            [f"({q(x['frage_id'])},'la',{q(x['text'])})" for x in FR],
            "\non conflict (frage_id, sprache) do update set text = excluded.text, geaendert = now();\n")}
    for n, (a, rr, z) in D3.items():
        dij, vel, i = [], 0, 1
        def pisi():
            (out / f'20261222900000_lernen_la_{n}_{i:02d}.sql').write_text(G + a + ',\n'.join(dij) + z, encoding='utf-8', newline='\n')
        for r in rr:
            if vel > 800_000: pisi(); i += 1; dij, vel = [], 0
            dij.append(r); vel += len(r.encode()) + 2
        pisi(); print(n, i, 'datoteka')
