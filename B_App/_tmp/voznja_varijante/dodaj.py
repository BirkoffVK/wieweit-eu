# Nakon primijeni.py: procjena pv za nove odgovore + lokalna pitanja (lokal_podaci.py) → final/<grupa>/.
# Idempotentno: lokalna pitanja se najprije uklone pa ponovo dodaju.   py -X utf8 dodaj.py
import json, re, sys, unicodedata
from pathlib import Path
from statistics import quantiles
sys.stdout.reconfigure(encoding='utf-8')
D = Path(__file__).resolve().parent
sys.path.insert(0, str(D))
from lokal_podaci import RAZINA_NOVI, HR_EN_PITANJA, LOKAL, EGZONIMI

TABLICE = ['katalog_fragen', 'katalog_fragen_text', 'katalog_antworten', 'katalog_antworten_text']
PV_LOKAL = {1: 40000, 2: 12000, 3: 4000, 4: 1200, 5: 300}
PERC = {1: 90, 2: 70, 3: 50, 4: 25, 5: 10}
KRATKO = {'de-AT': 'deat', 'de-CH': 'dech'}
HINWEIS = 'Claude procjena 10. 12. 2026'


def n(s):
    s = (s or '').lower().replace('ß', 'ss')
    s = unicodedata.normalize('NFKD', s)
    return re.sub(r'[^a-z0-9]+', ' ', ''.join(c for c in s if not unicodedata.combining(c))).strip()


def main():
    izv_f = {r['code']: r for r in json.loads((D / 'izvor' / 'katalog_fragen.json').read_text(encoding='utf-8'))['rows']}
    uzor_f = izv_f['01.02.07']
    for g in ('de-AT', 'de-CH'):
        p = D / 'final' / g
        k = {t: json.loads((p / f'{t}.json').read_text(encoding='utf-8')) for t in TABLICE}
        lok_kod = {q['code'] for q in LOKAL[g]}
        for t in TABLICE:                                   # idempotentno
            k[t] = [r for r in k[t] if (r.get('frage_code') or r['code'].split('_')[0]) not in lok_kod]

        # 1) hr/en tekst preformuliranih pitanja
        for r in k['katalog_fragen_text']:
            v = HR_EN_PITANJA[g].get((r['code'], r['sprache']))
            if v:
                r['frage'] = v

        # 2) procjena pv za nove odgovore (percentil postojećih pv istog pitanja)
        pv_po = {}
        for r in k['katalog_antworten_text']:
            if r['sprache'] == 'de' and r['pv_monat']:
                pv_po.setdefault(r['code'].split('_')[0], []).append(r['pv_monat'])
        pv_novi = {}
        for kod, raz in RAZINA_NOVI[g].items():
            vals = sorted(pv_po.get(kod.split('_')[0], [1000]))
            q = quantiles(vals, n=100, method='inclusive') if len(vals) > 1 else [vals[0]] * 99
            pv_novi[kod] = max(1, int(q[PERC[raz] - 1]))
        stavljeno = 0
        for r in k['katalog_antworten_text']:
            if r['code'] in pv_novi:
                r.update(pv_monat=pv_novi[r['code']], pv_quelle='schaetzung', pv_hinweis=HINWEIS)
                stavljeno += r['sprache'] == 'de'
        nedostaje = set(RAZINA_NOVI[g]) - {r['code'] for r in k['katalog_antworten_text']}

        # nove odgovore iz primijeni.py dobivaju i hr/en redak (isti naziv; pv iz de)
        ima = {(r['code'], r['sprache']) for r in k['katalog_antworten_text']}
        for r in [r for r in k['katalog_antworten_text'] if r['sprache'] == 'de' and r['code'] in pv_novi]:
            for sp in ('hr', 'en'):
                if (r['code'], sp) not in ima:
                    k['katalog_antworten_text'].append(dict(r, sprache=sp, aliase=[]))

        # 3) lokalna pitanja
        uzor_a = next(r for r in k['katalog_antworten'])
        uzor_t = next(r for r in k['katalog_antworten_text'] if r['sprache'] == 'de')
        brojke = []
        for q in LOKAL[g]:
            c = q['code']
            k['katalog_fragen'].append(dict(uzor_f, code=c, zielgruppe=g, kat_id=f'kat_{KRATKO[g]}_e02_{c.replace(".", "_")}',
                                            geltung=f'land:{g[-2:]}', untergruppe=q['untergruppe'], vorlage=q['vorlage'],
                                            leichtigkeit=q['leicht'], komplett=q.get('komplett'), kurzliste=q.get('kurzliste', False),
                                            antworten_art='universal', quelle=f'claude 2026-12-10 ({g})', stand='2026-12-10',
                                            version=1, qa='00', aktiv=True, freigabe=True, status='bereit', status_katalog='Spremno', meta={}))
            for r in k['katalog_fragen']:
                r.pop('geaendert', None)
            for sp in ('de', 'hr', 'en'):
                k['katalog_fragen_text'].append({'code': c, 'edition': '02', 'frage': q[sp], 'frage_quelle': q['de'], 'grenzen': None,
                                                 'qa': '00', 'sprache': sp, 'version': 1, 'zielgruppe': g})
            vidjeno, jp = set(), 0
            for i, s in enumerate(q['odg'], 1):
                ime, al, raz = s.split('|')
                jack = raz.endswith('*')
                raz = int(raz.rstrip('*'))
                al = [a for a in al.split(';') if a]
                kljuc = {n(ime)} | {n(a) for a in al}
                if kljuc & vidjeno:
                    print(f'  ⚠ {g} {c}: dvaput „{ime}“ – preskočeno'); continue
                vidjeno |= kljuc
                jp += jack
                kod = f'{c}_{i:03d}'
                k['katalog_antworten'].append(dict(uzor_a, code=kod, frage_code=c, status='Aktivno', jackpot=jack, neu=None,
                                                   version=1, qa='00', aktiv=True, quelle_sprache='de', zielgruppe=g))
                for sp in ('de', 'hr', 'en'):
                    naziv = EGZONIMI.get(ime, (ime, ime))[{'hr': 0, 'en': 1}[sp]] if sp != 'de' else ime
                    k['katalog_antworten_text'].append(dict(uzor_t, code=kod, sprache=sp, name=naziv,
                                                            aliase=(al if sp == 'de' else []), artikel=None, pv_monat=PV_LOKAL[raz],
                                                            pv_quelle='schaetzung', pv_hinweis=HINWEIS, pv_zeitraum=None, pv_excel=None,
                                                            version=1, qa='00', zielgruppe=g))
            brojke.append(f'{c} {len(vidjeno and [1]) and sum(1 for r in k["katalog_antworten"] if r["frage_code"] == c)} odg. (jackpot {jp})')
        for r in k['katalog_antworten'] + k['katalog_antworten_text'] + k['katalog_fragen_text']:
            r.pop('geaendert', None)
        for t, rows in k.items():
            (p / f'{t}.json').write_text(json.dumps(rows, ensure_ascii=False, indent=0), encoding='utf-8')
        akt = sum(r['status'] == 'Aktivno' for r in k['katalog_antworten'])
        print(f'{g}: pv procjena {stavljeno}/{len(RAZINA_NOVI[g])}' + (f' (nema: {sorted(nedostaje)})' if nedostaje else '') +
              f' · pitanja {len(k["katalog_fragen"])} · odgovora {len(k["katalog_antworten"])} (aktivnih {akt}) · lokalno: ' + ' · '.join(brojke))


main()
