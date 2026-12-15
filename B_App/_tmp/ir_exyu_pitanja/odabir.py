# IR-EXYU: Claudeov pregled (13. 12. 2026) – indeksi = pitanja.json (pregled.py).
# VAN: nova pitanja (C) o Njemačkoj / Europi ili slaba, „-grad“ (mala zatvorena skupina).
# DOPUNA: regionalne liste koje je Haiku ostavio kratkima (metoda, pravilo 7: što nedostaje dopiše Claude) – (naziv, aliasi, poznatost 1–5).
# NOVO: 05.02.01 (Haiku ga nije vratio) – lista Claude.
import json
from pathlib import Path

D = Path(__file__).parent
VAN = [1, 159, 160, 161, 162, 163, 164, 165, 166, 167, 169, 172, 177, 178, 180]

DOPUNA = {
    46: [('Emmezeta', [], 4), ('Prima', ['Prima namještaj'], 3), ('Harvey Norman', [], 3), ('Mömax', ['Momax'], 2), ('XXXLutz', ['XXXL', 'Lesnina XXXL'], 3),
         ('Forma Ideale', [], 3), ('Matis', [], 1), ('Pevex', [], 3), ('Merkur', [], 2)],
    60: [('Životinjsko carstvo', [], 5), ('Dorina', [], 4), ('Kraš Express', ['Express'], 3), ('Najlepše želje', ['Najljepše želje'], 4),
         ('Bananica', [], 4), ('Gorenjka', [], 3), ('Napolitanke', [], 3), ('Čokolino', [], 3)],
    84: [('Kviskoteka', [], 4), ('Kolo sreće', [], 4), ('Potjera', ['Potera'], 3), ('Najslabija karika', [], 2), ('Survivor', [], 3),
         ('Ples sa zvijezdama', ['Ples sa zvezdama'], 3), ('X Factor Adria', ['X Factor'], 3), ('Zvijezde Granda', ['Zvezde Granda'], 4),
         ('Supertalent', [], 2), ('Gastro kviz', [], 1)],
    86: [('Smogovci', [], 5), ('Kamiondžije', [], 4), ('Grlom u jagode', [], 4), ('Vruć vetar', ['Vruć vjetar'], 4), ('Pozorište u kući', [], 4),
         ('Kuda idu divlje svinje', [], 3), ('Gruntovčani', [], 4), ('Naše malo misto', [], 5), ('Velo misto', [], 4),
         ('Lud, zbunjen, normalan', [], 4), ('Top lista nadrealista', [], 4), ('Otpisani', [], 3), ('Sivi dom', [], 2),
         ('Bitange i princeze', [], 3), ('Kad zvoni?', [], 2), ('Žutokljunac', [], 1), ('Mućke', [], 3)],
    88: [('Šargija', [], 3), ('Diple', [], 2), ('Saz', [], 2), ('Harmonika', ['Harmonika'], 4), ('Mih', [], 1), ('Lijerica', [], 2), ('Sopile', ['Sopela'], 2),
         ('Tambura', [], 3), ('Bisernica', [], 1), ('Bugarija', [], 1)],
    104: [('Životinjsko carstvo', [], 5), ('Bananica', [], 4), ('Bronhi', [], 4), ('505 s crtom', ['505'], 3), ('Kiki', ['Kiki bombone'], 4),
          ('Dorina', [], 3), ('Napolitanke', [], 3), ('Kraš Express', ['Express'], 3), ('Negro', ['Negro bombone'], 3), ('Jaffa', ['Jaffa keks'], 4),
          ('Cipiripi', [], 2), ('Domaćica', [], 3), ('Čokolino', [], 3), ('Bajadera', [], 3), ('Smoki', [], 3), ('Medeno srce', ['Licitarsko srce'], 2)],
    105: [('Ide maca oko tebe', [], 4), ('Zeko i potočić', [], 3), ('Pliva patka preko Save', [], 3), ('Kad si sretan', ['Ako si sretan'], 3),
          ('Visibaba mala', [], 2), ('Na kraj sela žuta kuća', [], 2), ('Mi smo djeca vesela', ['Mi smo deca vesela'], 2)],
    116: [('Cerknica', [], 2), ('Vevčani', [], 3), ('Strumica', [], 3), ('Kotor', [], 3), ('Pančevo', [], 1), ('Zadar', [], 1), ('Šibenik', [], 1)],
    117: [('Pravoslavni Božić', [], 4), ('Uskrsni ponedjeljak', ['Uskrsni ponedeljak'], 3), ('Svi sveti', [], 3),
          ('Velika Gospa', ['Uznesenje Marijino'], 3), ('Pravoslavni Uskrs', [], 3)],
    118: [('Odbrojavanje', [], 4), ('Petarde', [], 4), ('Sarma', [], 4), ('Pečeno prase', ['Odojak', 'Prasetina'], 3), ('Novogodišnja jelka', ['Bor', 'Jelka'], 3),
          ('Djed Mraz', ['Deda Mraz'], 4), ('Kuhano vino', [], 3), ('Ponoćni poljubac', [], 3), ('Koncert na trgu', ['Doček na trgu'], 3)],
}
NOVO = {'code': '05.02.01', 'frage': 'Navedi zemlju izvan bivše Jugoslavije u koju ljudi iz regije rado putuju na odmor.',
        'grenzen': 'Vrijedi svaka država izvan regije koja je poznato odredište za odmor; zemlje bivše Jugoslavije se ne računaju.',
        'antworten': [(n, a, b) for n, a, b in [
            ('Grčka', [], 5), ('Italija', [], 5), ('Turska', [], 5), ('Egipat', [], 4), ('Španjolska', [], 4), ('Austrija', [], 3), ('Njemačka', [], 3),
            ('Francuska', [], 3), ('Tunis', [], 3), ('Cipar', [], 3), ('Malta', [], 2), ('Portugal', [], 3), ('Tajland', [], 3),
            ('Ujedinjeni Arapski Emirati', ['UAE', 'Emirati', 'Dubai'], 4), ('Maldivi', [], 3), ('SAD', ['Amerika', 'Sjedinjene Američke Države'], 3),
            ('Mađarska', [], 3), ('Bugarska', [], 3), ('Albanija', [], 3), ('Češka', [], 2), ('Nizozemska', ['Holandija'], 2),
            ('Velika Britanija', ['Engleska', 'Britanija'], 2), ('Švicarska', [], 2), ('Norveška', [], 2), ('Švedska', [], 1), ('Island', [], 1),
            ('Maroko', [], 2), ('Kuba', [], 2), ('Meksiko', [], 2), ('Japan', [], 2), ('Kina', [], 1), ('Indonezija', ['Bali'], 2),
            ('Šri Lanka', [], 1), ('Rumunjska', ['Rumunija'], 1), ('Slovačka', [], 1), ('Poljska', [], 1), ('Irska', [], 1), ('Danska', [], 1),
            ('Belgija', [], 1), ('Brazil', [], 1), ('Kanada', [], 1), ('Australija', [], 1), ('Dominikanska Republika', [], 1), ('Zanzibar', ['Tanzanija'], 1)]]}

IZBACI = {'09.06.01': ['Burek', 'Kroasan'], '23.04.02': ['Marija Terezija']}
FRAGE = {'19.06.51': 'Navedi tenisača ili tenisačicu s prostora bivše Jugoslavije koji je nastupao na ATP ili WTA turnirima.'}


def j2(ant):
    j = [a for a in ant if a['j']][:2]
    for a in sorted((a for a in ant if not a['j']), key=lambda a: -a['b'] if a['b'] <= 3 else -1):
        if len(j) >= 2:
            break
        j.append(a)
    for a in ant:
        a['j'] = any(a is x for x in j)
    return ant


if __name__ == '__main__':
    pit = json.loads((D / 'pitanja.json').read_text(encoding='utf-8'))
    out, po = [], {}
    for i, q in enumerate(pit):
        if i in VAN:
            continue
        ant, vid = [], set()
        for a in q['antworten'] + [{'name': n, 'aliase': al, 'b': b, 'j': False} for n, al, b in DOPUNA.get(i, [])]:
            if a['name'].lower() in vid:
                continue
            vid.add(a['name'].lower()); ant.append(dict(a))
        code = q['code']
        if len(code) == 5:  # C: nova pitanja – šifra podgrupe + redni broj od 51
            po[code] = po.get(code, 50) + 1
            code = f'{code}.{po[code]}'
        out.append({'code': code, 'frage': q['frage'], 'grenzen': q['grenzen'], 'antworten': j2(ant)})
    out.append({'code': NOVO['code'], 'frage': NOVO['frage'], 'grenzen': NOVO['grenzen'],
                'antworten': j2([{'name': n, 'aliase': a, 'b': b, 'j': False} for n, a, b in NOVO['antworten']])})
    for x in out:
        x['antworten'] = j2([a for a in x['antworten'] if a['name'] not in IZBACI.get(x['code'], [])])
        x['frage'] = FRAGE.get(x['code'], x['frage'])
    out.sort(key=lambda x: x['code'])
    (D / 'odabrana.json').write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding='utf-8')
    print(len(pit), '→', len(out), 'pitanja,', sum(len(x['antworten']) for x in out), 'odgovora; duple šifre:',
          len(out) - len({x['code'] for x in out}))
