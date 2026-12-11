# Primjena pregledanih Haiku prijedloga na kopiju → final/<grupa>/*.json (kopija ostaje netaknuta).
# Pregled: Claude 10. 12. 2026 – IZBACI = broj retka u prijedlozi/<grupa>.tsv (bez zaglavlja) koji se ne primjenjuje (krivo ili sumnjivo).
#   py -X utf8 primijeni.py
import json, re, sys, unicodedata
from pathlib import Path
from collections import Counter
sys.stdout.reconfigure(encoding='utf-8')
D = Path(__file__).resolve().parent
TABLICE = ['katalog_fragen', 'katalog_fragen_text', 'katalog_antworten', 'katalog_antworten_text']

IZBACI = {
    'de-AT': {1, 5, 15, 49, 50, 72, 82, 84, 85, 87, 94, 95, 98, 101, 102, 128, 131, 132, 138, 139, 140, 141, 148, 153, 155,
              157, 158, 159, 160, 167, 170, 171, 182, 183, 184, 185, 198, 206, 209, 211, 213, 215, 217, 220, 222, 223, 230,
              232, 237, 238, 247, 252, 253, 254, 255, 256, 257, 258, 260, 261, 262, 263, 265, 266, 267, 268},
    'de-CH': {6, 25, 36, 38, 41, 46, 47, 61, 62, 65, 69, 75, 79, 86, 89, 91, 92, 94, 95, 100, 101, 106, 110, 118, 139, 144,
              148, 152, 156, 157, 165, 166, 169, 175, 177, 178, 179, 181, 185} | set(range(191, 205)) |
             {213, 218, 219, 221, 222, 225, 229, 230, 231, 232, 236, 245, 246, 248, 257},
}


def n(s):
    s = (s or '').lower().replace('ß', 'ss')
    s = unicodedata.normalize('NFKD', s)
    s = ''.join(c for c in s if not unicodedata.combining(c))
    return re.sub(r'[^a-z0-9+#]+', ' ', s).strip()


def main():
    for g, izb in IZBACI.items():
        k = {t: json.loads((D / 'kopija' / g / f'{t}.json').read_text(encoding='utf-8')) for t in TABLICE}
        ft = {r['code']: r for r in k['katalog_fragen_text'] if r['sprache'] == 'de'}
        an = {r['code']: r for r in k['katalog_antworten']}
        at = {r['code']: r for r in k['katalog_antworten_text'] if r['sprache'] == 'de'}
        rijeci = {}                                   # pitanje → normalizirani nazivi i aliasi (aktivni)
        for c, r in at.items():
            rijeci.setdefault(c.split('_')[0], set()).update([n(r['name'])] + [n(a) for a in r['aliase'] or []])
        redovi = (D / 'prijedlozi' / f'{g}.tsv').read_text(encoding='utf-8').splitlines()[1:]
        cnt, log = Counter(), []
        for i, l in enumerate(redovi, 1):
            f = (l.split('\t') + [''] * 5)[:5]
            vrsta, fc, kod, staro, novo = f
            if i in izb:
                cnt['izbačeno'] += 1; continue
            if vrsta == 'T':
                ft[fc]['frage'] = novo.replace('ß', 'ss') if g == 'de-CH' else novo
                cnt['T'] += 1; log.append(f'T {fc}: {novo}')
            elif vrsta == 'A':
                r = at[kod]
                dodano = []
                for a in [x.strip() for x in novo.split(';') if x.strip()]:
                    if g == 'de-CH':
                        a = a.replace('ß', 'ss')
                    if n(a) in rijeci[fc]:                # već postoji (i kod drugog odgovora) → ne
                        cnt['A preskočeno (postoji)'] += 1; continue
                    r['aliase'] = list(r['aliase'] or []) + [a]
                    rijeci[fc].add(n(a)); dodano.append(a)
                if dodano:
                    cnt['A'] += 1; log.append(f'A {kod} {r["name"]}: + {", ".join(dodano)}')
            elif vrsta == 'N':
                dijelovi = [x.strip().replace('ß', 'ss') if g == 'de-CH' else x.strip() for x in novo.split(';') if x.strip()]
                if any(n(x) in rijeci[fc] for x in dijelovi):
                    cnt['N preskočeno (postoji)'] += 1; continue
                ime, aliasi = dijelovi[0], list(dict.fromkeys(x for x in dijelovi[1:] if n(x) != n(dijelovi[0])))
                br = max(int(c.split('_')[1]) for c in an if c.startswith(fc + '_')) + 1
                novi = f'{fc}_{br:03d}'
                uzor = next(r for c, r in an.items() if c.startswith(fc + '_'))
                an[novi] = dict(uzor, code=novi, status='Aktivno', jackpot=False, neu=None, version=1, aktiv=True, qa='00')
                uzt = at[uzor['code']]
                at[novi] = dict(uzt, code=novi, name=ime, aliase=aliasi, artikel=None, pv_monat=None, pv_quelle='llm',
                                pv_hinweis=f'Haiku prijedlog {g} 10. 12. 2026', pv_zeitraum=None, pv_excel=None, version=1, qa='00')
                k['katalog_antworten'].append(an[novi]); k['katalog_antworten_text'].append(at[novi])
                rijeci[fc].update(n(x) for x in dijelovi)
                cnt['N'] += 1; log.append(f'N {novi}: {ime}' + (f' ({", ".join(aliasi)})' if aliasi else ''))
            elif vrsta == 'X':
                if kod in an:
                    an[kod]['status'] = 'Neaktivno'
                    cnt['X'] += 1; log.append(f'X {kod} {staro}')
        p = D / 'final' / g
        p.mkdir(parents=True, exist_ok=True)
        for t, rows in k.items():
            (p / f'{t}.json').write_text(json.dumps(rows, ensure_ascii=False, indent=0), encoding='utf-8')
        (p / 'primijenjeno.txt').write_text('\n'.join(log) + '\n', encoding='utf-8')
        akt = sum(r['status'] == 'Aktivno' for r in k['katalog_antworten'])
        print(f'{g}: ' + ' · '.join(f'{a} {b}' for a, b in cnt.items()) + f' → odgovora {len(k["katalog_antworten"])} (aktivnih {akt})')


main()
