# Nakon primijeni.py: procjena pv za nove odgovore, gradovi na rijekama (01.01.14) i lokalna pitanja (lokal_podaci.py) → final/<grupa>/.
# Pokreće se uvijek nakon primijeni.py (primijeni.py iznova piše final/).   py -X utf8 dodaj.py
import json, re, sys, unicodedata
from pathlib import Path
from statistics import quantiles
sys.stdout.reconfigure(encoding='utf-8')
D = Path(__file__).resolve().parent
sys.path.insert(0, str(D))
from lokal_podaci import RAZINA_NOVI, RIJEKE_NOVI, LOKAL

TABLICE = ['katalog_fragen', 'katalog_fragen_text', 'katalog_antworten', 'katalog_antworten_text']
JEZIK = {'sr-RS': 'sr', 'bs-BA': 'bs'}
KRATKO = {'sr-RS': 'srrs', 'bs-BA': 'bsba'}
PV_LOKAL = {1: 40000, 2: 12000, 3: 4000, 4: 1200, 5: 300}
PERC = {1: 90, 2: 70, 3: 50, 4: 25, 5: 10}
HINWEIS = 'Claude procjena 10. 12. 2026'


def n(s):
    s = (s or '').lower().replace('đ', 'dj')
    s = unicodedata.normalize('NFKD', s)
    return re.sub(r'[^a-z0-9]+', ' ', ''.join(c for c in s if not unicodedata.combining(c))).strip()


def pv_percentil(vals, raz):
    vals = sorted(vals or [1000])
    q = quantiles(vals, n=100, method='inclusive') if len(vals) > 1 else [vals[0]] * 99
    return max(1, int(q[PERC[raz] - 1]))


def main():
    uzor_f = {r['code']: r for r in json.loads((D / 'izvor' / 'katalog_fragen.json').read_text(encoding='utf-8'))['rows']}['01.02.12']
    for g, jez in JEZIK.items():
        p = D / 'final' / g
        k = {t: json.loads((p / f'{t}.json').read_text(encoding='utf-8')) for t in TABLICE}
        jezici = (jez, 'hr', 'de', 'en')
        an = {r['code']: r for r in k['katalog_antworten']}
        tj = {r['code']: r for r in k['katalog_antworten_text'] if r['sprache'] == jez}
        pv_po = {}
        for c, r in tj.items():
            if r['pv_monat'] and an[c]['status'] == 'Aktivno':
                pv_po.setdefault(c.split('_')[0], []).append(r['pv_monat'])

        # 1) procjena za nove odgovore (Haiku N) + hr/de/en redak (isti naziv)
        ima = {(r['code'], r['sprache']) for r in k['katalog_antworten_text']}
        for kod, raz in RAZINA_NOVI[g].items():
            r = tj[kod]
            r.update(pv_monat=pv_percentil(pv_po.get(kod.split('_')[0]), raz), pv_quelle='schaetzung', pv_hinweis=HINWEIS)
            for sp in jezici[1:]:
                if (kod, sp) not in ima:
                    k['katalog_antworten_text'].append(dict(r, sprache=sp, aliase=[]))

        # 2) 01.01.14 – gradovi na novim rijekama
        fc = '01.01.14'
        rijeci = {n(w) for c, r in tj.items() if c.startswith(fc + '_') and an[c]['status'] == 'Aktivno'
                  for w in [r['name']] + list(r['aliase'] or [])}
        uzor_a = next(r for c, r in an.items() if c.startswith(fc + '_') and r['status'] == 'Aktivno')
        uzor_t = tj[uzor_a['code']]
        br = max(int(c.split('_')[1]) for c in an if c.startswith(fc + '_'))
        rijeke = 0
        for s in RIJEKE_NOVI[g]:
            ime, al, raz = s.split('|')
            al = [a for a in al.split(';') if a]
            if ({n(ime)} | {n(a) for a in al}) & rijeci:
                print(f'  {g} {fc}: „{ime}“ već postoji – preskočeno'); continue
            rijeci |= {n(ime)} | {n(a) for a in al}
            br += 1
            kod = f'{fc}_{br:03d}'
            k['katalog_antworten'].append(dict(uzor_a, code=kod, status='Aktivno', jackpot=False, neu=None, version=1, qa='00', aktiv=True))
            for sp in jezici:
                k['katalog_antworten_text'].append(dict(uzor_t, code=kod, sprache=sp, name=ime, aliase=(al if sp == jez else []),
                                                        artikel=None, pv_monat=pv_percentil(pv_po.get(fc), int(raz)), pv_quelle='schaetzung',
                                                        pv_hinweis=HINWEIS, pv_zeitraum=None, pv_excel=None, version=1, qa='00'))
            rijeke += 1

        # 3) lokalna pitanja
        brojke = []
        for q in LOKAL[g]:
            c = q['code']
            k['katalog_fragen'].append(dict(uzor_f, code=c, zielgruppe=g, kat_id=f'kat_{KRATKO[g]}_e02_{c.replace(".", "_")}',
                                            geltung=f'land:{g[-2:]}', untergruppe=q['untergruppe'], vorlage=q['vorlage'],
                                            leichtigkeit=q['leicht'], komplett=None, kurzliste=False, antworten_art='universal',
                                            quelle=f'claude 2026-12-10 ({g})', quelle_sprache=jez, stand='2026-12-10',
                                            version=1, qa='00', aktiv=True, freigabe=True, status='bereit', status_katalog='Spremno', meta={}))
            for sp in jezici:
                k['katalog_fragen_text'].append({'code': c, 'edition': '02', 'frage': q[sp], 'frage_quelle': q[jez], 'grenzen': None,
                                                 'qa': '00', 'sprache': sp, 'version': 1, 'zielgruppe': g})
            vidjeno, jp, i = set(), 0, 0
            for s in q['odg']:
                ime, al, raz = s.split('|')
                jack = raz.endswith('*')
                raz = int(raz.rstrip('*'))
                al = [a for a in al.split(';') if a]
                kljuc = {n(ime)} | {n(a) for a in al}
                if kljuc & vidjeno:
                    print(f'  ⚠ {g} {c}: dvaput „{ime}“ – preskočeno'); continue
                vidjeno |= kljuc
                jp += jack; i += 1
                kod = f'{c}_{i:03d}'
                k['katalog_antworten'].append(dict(uzor_a, code=kod, frage_code=c, status='Aktivno', jackpot=jack, neu=None,
                                                   version=1, qa='00', aktiv=True, quelle_sprache=jez, zielgruppe=g))
                for sp in jezici:
                    k['katalog_antworten_text'].append(dict(uzor_t, code=kod, sprache=sp, name=ime, aliase=(al if sp == jez else []),
                                                            artikel=None, pv_monat=PV_LOKAL[raz], pv_quelle='schaetzung', pv_hinweis=HINWEIS,
                                                            pv_zeitraum=None, pv_excel=None, version=1, qa='00', zielgruppe=g))
            assert jp == 2, (g, c, jp)
            brojke.append(f'{c} {i}')
        for r in k['katalog_fragen'] + k['katalog_antworten'] + k['katalog_antworten_text'] + k['katalog_fragen_text']:
            r.pop('geaendert', None)
        for t, rows in k.items():
            (p / f'{t}.json').write_text(json.dumps(rows, ensure_ascii=False, indent=0), encoding='utf-8')
        akt = sum(r['status'] == 'Aktivno' for r in k['katalog_antworten'])
        print(f'{g}: procjena {len(RAZINA_NOVI[g])} · 01.01.14 +{rijeke} · pitanja {len(k["katalog_fragen"])} · '
              f'odgovora {len(k["katalog_antworten"])} (aktivnih {akt}) · lokalno: ' + ' · '.join(brojke))


main()
