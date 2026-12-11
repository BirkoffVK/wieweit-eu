# Dopuna nakon primijeni.py: procjena pv za nove odgovore + 5 lokalnih pitanja (lokal_podaci.py) → voznja/final/<grupa>/.
# Samo engleski redak (jezik skupine) – bez de/hr. Idempotentno: lokalna pitanja se najprije uklone pa ponovo dodaju.
#   py -X utf8 dodaj.py
import json, re, sys, unicodedata
from pathlib import Path
from statistics import quantiles
sys.stdout.reconfigure(encoding='utf-8')
D = Path(__file__).resolve().parent
sys.path.insert(0, str(D))
from lokal_podaci import RAZINA_NOVI, LOKAL

TABLICE = ['katalog_fragen', 'katalog_fragen_text', 'katalog_antworten', 'katalog_antworten_text']
GRUPE = ['en-US', 'en-CA', 'en-AU']
PV_LOKAL = {1: 40000, 2: 12000, 3: 4000, 4: 1200, 5: 300}
PERC = {1: 90, 2: 70, 3: 50, 4: 25, 5: 10}
HINWEIS = 'Claude procjena 10. 12. 2026'
# njemačka geografija ne pripada en varijantama (Kresimir 10. 12. 2026) – pitanja se izbacuju s odgovorima
IZBACI = {'01.01.11', '01.01.13', '01.05.11', '01.05.12'}  # Rhine, Danube, North Sea, Baltic Sea


def n(s):
    s = unicodedata.normalize('NFKD', (s or '').lower())
    return re.sub(r'[^a-z0-9]+', ' ', ''.join(c for c in s if not unicodedata.combining(c))).strip()


def rows(p):
    x = json.loads(p.read_text(encoding='utf-8'))
    return x['rows'] if isinstance(x, dict) else x


def main():
    izv_f = {r['code']: r for r in rows(D / 'voznja' / 'izvor' / 'katalog_fragen.json')}
    for g in GRUPE:
        p = D / 'voznja' / 'final' / g
        k = {t: rows(p / f'{t}.json') for t in TABLICE}
        lok_kod = {q['code'] for q in LOKAL[g]}
        for t in TABLICE:                                   # idempotentno; njemačka geografija van
            k[t] = [r for r in k[t] if (r.get('frage_code') or r['code'].split('_')[0]) not in lok_kod | IZBACI]

        # 1) procjena pv za nove odgovore: percentil postojećih pv istog pitanja (en redak)
        pv_po = {}
        for r in k['katalog_antworten_text']:
            if r['sprache'] == 'en' and r['pv_monat'] and r.get('pv_quelle') != 'llm':
                pv_po.setdefault(r['code'].split('_')[0], []).append(r['pv_monat'])
        novi = [r for r in k['katalog_antworten_text'] if r['sprache'] == 'en' and r.get('pv_quelle') in ('llm', 'schaetzung')
                and r['code'].split('_')[0] not in lok_kod]
        bez = []
        for r in novi:
            q = r['code'].split('_')[0]
            raz = RAZINA_NOVI.get((q, r['name']))
            if raz is None:
                bez.append(f'{q} {r["name"]}'); continue
            vals = sorted(pv_po.get(q, [1000]))
            qs = quantiles(vals, n=100, method='inclusive') if len(vals) > 1 else [vals[0]] * 99
            r.update(pv_monat=max(1, int(qs[PERC[raz] - 1])), pv_quelle='schaetzung', pv_hinweis=HINWEIS)

        # 2) lokalna pitanja (iste šifre kao izostavljena pitanja en-GB)
        uzor_a = k['katalog_antworten'][0]
        uzor_t = next(r for r in k['katalog_antworten_text'] if r['sprache'] == 'en')
        kratko = g.replace('-', '').lower()
        brojke = []
        for q in LOKAL[g]:
            c = q['code']
            gb = izv_f[c]
            k['katalog_fragen'].append(dict(gb, code=c, zielgruppe=g, kat_id=f'kat_{kratko}_e02_{c.replace(".", "_")}',
                                            geltung=f'laender:{g[-2:]}', leichtigkeit=q['leicht'], komplett=q.get('komplett'),
                                            kurzliste=q.get('kurzliste', False), quelle_sprache='en',
                                            quelle=f'claude 2026-12-10 ({g})', stand='2026-12-10', version=1, qa='00', aktiv=True))
            k['katalog_fragen_text'].append({'code': c, 'edition': '02', 'frage': q['en'], 'frage_quelle': q['en'], 'grenzen': None,
                                             'qa': '00', 'sprache': 'en', 'version': 1, 'zielgruppe': g})
            vidjeno, i = set(), 0
            for s in q['odg']:
                ime, al, raz = s.split('|')
                jack = raz.endswith('*')
                raz = int(raz.rstrip('*'))
                al = [a for a in al.split(';') if a]
                kljuc = {n(ime)} | {n(a) for a in al}
                if kljuc & vidjeno:
                    print(f'  ⚠ {g} {c}: dvaput „{ime}“ – preskočeno'); continue
                vidjeno |= kljuc
                i += 1
                kod = f'{c}_{i:03d}'
                k['katalog_antworten'].append(dict(uzor_a, code=kod, frage_code=c, status='Aktivno', jackpot=jack, neu=None,
                                                   version=1, qa='00', aktiv=True, quelle_sprache='en', zielgruppe=g))
                k['katalog_antworten_text'].append(dict(uzor_t, code=kod, sprache='en', name=ime, aliase=al, artikel=None,
                                                        pv_monat=PV_LOKAL[raz], pv_quelle='schaetzung', pv_hinweis=HINWEIS,
                                                        pv_zeitraum=None, pv_excel=None, version=1, qa='00', zielgruppe=g))
            brojke.append(f'{c} {i}')
        for t in TABLICE:
            for r in k[t]:
                r.pop('geaendert', None)
            (p / f'{t}.json').write_text(json.dumps(k[t], ensure_ascii=False, indent=0), encoding='utf-8')
        print(f'{g}: pv procjena {len(novi) - len(bez)}/{len(novi)}' + (f' (bez razine: {bez})' if bez else '') +
              f' · pitanja {len(k["katalog_fragen"])} · odgovora {len(k["katalog_antworten"])} · lokalno: ' + ', '.join(brojke))


main()
