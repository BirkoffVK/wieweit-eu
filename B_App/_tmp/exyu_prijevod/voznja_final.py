# Vožnja sl-SI / mk-MK / sq-XK: izlaz Haiku agenata + Claudeova lokalna pitanja → final/voznja_<skupina>.json
#   py -X utf8 voznja_final.py
# Pravila: 152 zajednička pitanja 1:1 (isti odgovori, iste šifre, pv iz hr-HR); odgovor koji bi dobio isti naziv kao raniji odgovor
# istog pitanja ne ulazi (kao chf/chi); alias koji je naziv ili alias drugog odgovora istog pitanja se briše; mk: latinica kao alias.
import json, re, unicodedata
from pathlib import Path
from prevedi import JEZICI, voznja_pitanja, citaj_izlaz, parsiraj_voznja, ucitaj
from lokal_exyu import LOKAL

# Claudeove ručne ispravke (pregled): (jezik, šifra) → (naziv, [aliasi])
RUCNO = {
    ('sl', '09.03.08_084'): ('Sladoledni špageti', ['špageti sladoled']),
    ('mk', '24.03.04_016'): ('Џуџињата', ['Џуџиња']),
    ('sq', '09.02.06_042'): ('Troftë e Arktikut', []),
    ('sq', '09.02.06_049'): ('Purtekë', ['purteka']),
    ('sq', '09.02.06_050'): ('Purtekë lumi', []),
    ('sq', '09.02.06_053'): ('Bli', ['blini']),
    ('sq', '09.04.02_062'): ('Kantarel', []),
    ('sq', '08.05.03_005'): ('Kapëse rrobash', ['kapëse']),
    ('sq', '08.05.03_029'): ('Shportë për kapëse', []),
    ('sq', '08.05.03_071'): ('Kapëse për çorape', []),
    ('sq', '08.05.03_072'): ('Qese për kapëse', []),
    ('sq', '11.04.02_039'): ('Çaj mullage', ['çaj me mullagë']),
    ('sq', '17.06.05_011'): ('Lakuriq nate', ['lakuriqi']),
    ('sq', '20.04.01_075'): ('Krillë', ['krilla']),
    ('sq', '20.03.10_008'): ('Gushëkuqi', ['gushëkuq']),
    ('sq', '20.03.10_010'): ('Trishtili', ['trishtil']),
    ('sq', '20.03.10_014'): ('Kryekuqi', ['kryekuq']),
    ('sq', '20.03.10_044'): ('Vida', []),
    ('sq', '09.02.06_013'): ('Lucë', []),
    ('sq', '09.02.06_038'): ('Peshk-shpatë', []),
    ('sq', '09.02.06_041'): ('Purtekë e Nilit', []),
    ('sq', '09.02.06_073'): ('Iriq deti', []),
    ('sq', '17.02.02_046'): ('Langosh', []),
    ('sq', '17.03.03_028'): ('Laureshë', []),
    ('sq', '20.01.05_032'): ('Sander', ['sudak']),
    ('sq', '10.01.07_032'): ('Spoiler i përparmë', ['parakolp i përparmë']),
    ('sq', '10.01.07_033'): ('Spoiler i pasmë', ['parakolp i pasmë']),
}

D = Path(__file__).resolve().parent
PV_LOKAL = {1: 40000, 2: 12000, 3: 4000, 4: 1200, 5: 300}
MK_LAT = dict(zip('абвгдѓежзѕијклљмнњопрстќуфхцчџш',
                  ['a', 'b', 'v', 'g', 'd', 'gj', 'e', 'zh', 'z', 'dz', 'i', 'j', 'k', 'l', 'lj', 'm', 'n', 'nj', 'o', 'p', 'r', 's', 't',
                   'kj', 'u', 'f', 'h', 'c', 'ch', 'dzh', 'sh']))


def n(t):
    t = unicodedata.normalize('NFKD', (t or '').lower())
    t = ''.join(c for c in t if not unicodedata.combining(c))
    return re.sub(r'[\W_]+', ' ', t).strip()


def lat(t):
    out = ''.join(MK_LAT.get(c.lower(), c) if c.lower() in MK_LAT else c for c in t)
    return out[:1].upper() + out[1:] if t[:1].isupper() else out


def main():
    pv = {r['code']: r['pv_monat'] for r in ucitaj('pv')}
    for j, cfg in JEZICI.items():
        zg = cfg['SKUPINA']
        res = {}
        for txt in citaj_izlaz('voznja', j).values():
            res.update(parsiraj_voznja(txt))
        fragen, odg, izv = {}, [], []
        for x in voznja_pitanja(j):
            r = res.get(x['code'])
            if not r:
                izv.append(f'{x["code"]}\tpitanje bez prijevoda'); continue
            fragen[x['code']] = {'frage': r['frage'], 'grenzen': r['grenzen'] or None, 'lokal': False}
            lista = []
            for a in x['ant']:
                t = RUCNO.get((j, a['c'])) or r['ant'].get(a['c'])
                if not t or not t[0]:
                    izv.append(f'{a["c"]}\tbez prijevoda'); continue
                al = [y for y in t[1] if y and not y.startswith('?')]
                lista.append({'code': a['c'], 'pitanje': x['code'], 'name': t[0].strip(), 'aliase': al, 'pv_monat': pv.get(a['c']),
                              'jackpot': False, 'novo': False})
            odg += cisti(lista, j, izv)
        for q in LOKAL[zg]:
            fragen[q['code']] = {'frage': q['frage'], 'grenzen': q.get('grenzen'), 'lokal': True}
            lista = []
            for i, s in enumerate(q['odg'], 1):
                ime, al, raz = s.split('|')
                jack = raz.endswith('*')
                lista.append({'code': f'{q["code"]}_{i:03d}', 'pitanje': q['code'], 'name': ime, 'aliase': [y for y in al.split(';') if y],
                              'pv_monat': PV_LOKAL[int(raz.rstrip('*'))], 'jackpot': jack, 'novo': True})
            odg += cisti(lista, j, izv)
        (D / 'final').mkdir(exist_ok=True)
        (D / 'final' / f'voznja_{zg}.json').write_text(json.dumps({'fragen': fragen, 'antworten': odg}, ensure_ascii=False, indent=0), encoding='utf-8')
        (D / 'final' / f'voznja_{zg}_izvjestaj.tsv').write_text('\n'.join(izv) + '\n', encoding='utf-8')
        print(f'{zg}: pitanja {len(fragen)} (lokalnih {sum(f["lokal"] for f in fragen.values())}) · odgovora {len(odg)} '
              f'(novih {sum(o["novo"] for o in odg)}) · izvještaj {len(izv)}')


def cisti(lista, j, izv):
    """Dvostruki nazivi van; aliasi bez dvoznačnosti; mk + latinica; najviše 6 aliasa."""
    vidjeno, out = {}, []
    for o in lista:
        k = n(o['name'])
        if not k or k in vidjeno:
            izv.append(f'{o["code"]}\tisti naziv kao {vidjeno.get(k)}\t{o["name"]}'); continue
        vidjeno[k] = o['code']; out.append(o)
    if j == 'mk':
        for o in out:                                   # latinica naziva odmah iza ćirilice, pa aliasi i njihova latinica
            o['aliase'] = [lat(o['name'])] + o['aliase'] + [lat(t) for t in o['aliase']]
    zauzeto = {}
    for o in out:
        for t in [o['name']] + o['aliase']:
            zauzeto.setdefault(n(t), set()).add(o['code'])
    for o in out:
        al, seen = [], {n(o['name'])}
        for t in o['aliase']:
            k = n(t)
            if not k or k in seen or len(zauzeto.get(k, ())) > 1:
                continue
            seen.add(k); al.append(t.strip())
        o['aliase'] = al[:6]
    return out


if __name__ == '__main__':
    main()
