# Vožnja fr-FR / it-IT iz CH (chf/chi) + Claudeova lokalna pitanja.  py -X utf8 voznja_final.py → final/voznja_<g>.json
import json, re, unicodedata
from pathlib import Path
from lokal_frit import LOKAL, HOTEL, STADION
from duel_final import zamijeni
D = Path(__file__).resolve().parent; I = D / 'izvor'
PV_LOKAL = {1: 40000, 2: 12000, 3: 4000, 4: 1200, 5: 300}
ISPRAVCI = {  # (sprache, code) → (name ili None = ostaje, aliase ili None = ostaje)
 ('chf', '05.01.02_005'): ('Téléphone portable', ['Portable', 'Mobile']), ('chf', '17.01.06_098'): ('Téléphone portable', ['Portable', 'Mobile']),
 ('chf', '22.04.02_069'): ('Téléphone portable', ['Portable']), ('chf', '05.01.02_032'): (None, ['Permis']),
 ('chf', '05.01.03_071'): (None, ['Séchoir', 'Séchoir à cheveux']), ('chf', '05.01.08_001'): (None, ['Portable']),
 ('chf', '05.01.08_024'): (None, ['Séchoir à cheveux']), ('chf', '11.06.06_008'): ('Sèche-cheveux', ['Séchoir', 'Séchoir à cheveux']),
 ('chf', '15.01.10_046'): ('Proviseur', ['Proviseure', 'Recteur']), ('chf', '15.01.10_076'): ('Professeur de lycée', ['Professeure de lycée', 'Enseignant de lycée']),
 ('chf', '15.01.10_082'): ('Enseignant au lycée', ['Enseignante au lycée', 'Professeur au lycée', 'Prof de lycée']),
 ('chf', '04.02.09_124'): ('CAF', ['Club alpin français']), ('chf', '18.04.08_021'): (None, ['La Nati']),
 ('chi', '05.01.02_005'): (None, ['Telefonino']), ('chi', '05.01.02_032'): ('Patente di guida', ['Patente']), ('chi', '05.01.08_001'): (None, ['Telefonino', 'Cellulare']),
 ('chi', '17.01.06_098'): ('Cellulare', ['Telefonino']), ('chi', '22.04.02_069'): (None, []), ('chi', '15.05.07_044'): ('Esame della patente', ['Esame di guida', 'Esame di patente']),
 ('chi', '04.02.09_124'): ('CAI', ['Club Alpino Italiano']), ('chi', '03.05.01_065'): ('Corriera', ['Bus postale', 'Pullman di linea']),
}
def n(t): return re.sub(r'[^a-z0-9]+', ' ', unicodedata.normalize('NFKD', t.lower()).encode('ascii', 'ignore').decode()).strip()
def main():
    F = json.load(open(I / 'voznja_fragen.json', encoding='utf-8'))
    O = json.load(open(I / 'voznja_odgovori.json', encoding='utf-8'))
    for s, g in (('chf', 'fr-FR'), ('chi', 'it-IT')):
        lok = {q['code']: q for q in LOKAL[g]}
        fragen, odg, izv = {}, [], []
        for r in F:
            if r['sprache'] != s: continue
            c = r['code']
            if c in lok: fragen[c] = {'frage': lok[c]['frage'], 'grenzen': lok[c].get('grenzen'), 'lokal': True, 'komplett': lok[c].get('komplett')}
            elif c == '05.06.08': fragen[c] = {'frage': HOTEL[g][0], 'grenzen': None}
            elif c == '18.03.03': fragen[c] = {'frage': STADION[g][0], 'grenzen': None}
            else: fragen[c] = {'frage': zamijeni(s, r['frage']).replace('(p. ex. D, A, CH)', '(p. ex. D, I, E)').replace('(ad es. D, A, CH)', '(ad es. D, F, E)'), 'grenzen': zamijeni(s, r['grenzen'])}
        for r in sorted(O, key=lambda r: r['code']):
            if r['sprache'] != s: continue
            q = r['code'].split('_')[0]
            if q in lok or (q == '18.03.03' and r['code'][-3:] in STADION[g][1]): continue
            name, al = r['name'], list(r['aliase'] or [])
            if (s, r['code']) in ISPRAVCI:
                a, b = ISPRAVCI[(s, r['code'])]; name = a or name; al = al if b is None else b
            if s == 'chf':
                name = re.sub(r'\bnatel\b', 'téléphone', name); al = [re.sub(r'\bnatel\b', 'téléphone', x) for x in al]
            al = [x for x in al if not re.search(r'\bnatel\b|autopostale|\bFFS\b|licenza di condurre', x, re.I)]
            odg.append({'code': r['code'], 'pitanje': q, 'name': name, 'aliase': al, 'pv_monat': r['pv_monat'], 'jackpot': r['jackpot'], 'novo': False})
        def dodaj(q, nizovi, start):
            i = start
            for x in nizovi:
                ime, al, raz = x.split('|'); jack = raz.endswith('*'); raz = int(raz.rstrip('*'))
                i += 1
                odg.append({'code': f'{q}_{i:03d}', 'pitanje': q, 'name': ime, 'aliase': [a for a in al.split(';') if a], 'pv_monat': PV_LOKAL[raz],
                            'pv_quelle': 'schaetzung', 'jackpot': jack, 'novo': True})
        for c, q in lok.items(): dodaj(c, q['odg'], 0)
        zadnji = max(int(o['code'][-3:]) for o in odg if o['pitanje'] == '05.06.08'); dodaj('05.06.08', HOTEL[g][1], zadnji)
        # duplikati unutar pitanja: alias tuđeg odgovora van; isti naziv → kasniji van
        po = {}
        for o in odg: po.setdefault(o['pitanje'], []).append(o)
        konacno = []
        for q, lst in po.items():
            vid = {}
            for o in lst:
                k = n(o['name'])
                if k in vid: izv.append(f"{q}\t{o['code']}\t{o['name']}\tisti naziv kao {vid[k]}"); continue
                vid[k] = o['code']
            for o in lst:
                if o['code'] not in vid.values(): continue
                o['aliase'] = [a for a in dict.fromkeys(o['aliase']) if n(a) != n(o['name']) and vid.get(n(a), o['code']) == o['code']]
                konacno.append(o)
        (D / 'final' / f'voznja_{g}.json').write_text(json.dumps({'fragen': fragen, 'antworten': konacno}, ensure_ascii=False, indent=0), encoding='utf-8')
        (D / 'final' / f'voznja_{g}_izostavljeno.tsv').write_text('\n'.join(izv) + '\n', encoding='utf-8')
        print(g, 'pitanja', len(fragen), 'odgovora', len(konacno), 'novih', sum(o['novo'] for o in konacno), 'duplikata van', len(izv))
main()
