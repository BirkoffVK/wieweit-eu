# Primjena pregledanih Haiku prijedloga na kopiju → final/<grupa>/*.json (kopija ostaje netaknuta). 10. 12. 2026.
# Pregled: Claude – IZBACI = broj retka u prijedlozi/<grupa>.tsv (bez zaglavlja) koji se ne primjenjuje (krivo ili sumnjivo);
# ISPRAVI = redak se primjenjuje s ispravljenom vrijednošću; DODATNO = Claudeovi retci (pitanje koje je Haiku preskočio).
# R (novi naziv): stari (hrvatski) naziv ostaje alias; veliko/malo početno slovo kao u izvoru; novi naziv koji je već naziv/alias
# drugog odgovora istog pitanja se preskače (nema dvoznačnosti).
#   py -X utf8 primijeni.py
import json, re, sys, unicodedata
from pathlib import Path
from collections import Counter
sys.stdout.reconfigure(encoding='utf-8')
sys.path.insert(0, str(Path(__file__).resolve().parent))
from rucno import RUCNO
D = Path(__file__).resolve().parent
TABLICE = ['katalog_fragen', 'katalog_fragen_text', 'katalog_antworten', 'katalog_antworten_text']
JEZIK = {'sr-RS': 'sr', 'bs-BA': 'bs'}

IZBACI = {
    'bs-BA': {38, 122, 123, 124, 162, 217, 218, 219, 222, 229, 234, 235, 236, 237, 238, 239, 240},
    'sr-RS': {31, 56, 60, 61, 94, 101, 104, 224, 245, 247, 271, 282, 399, 546, 561, 576, 589,
              746, 770, 799, 825, 826, 827, 1037, 1042, 1045, 1048, 1072, 1074, 1083, 1334, 1438, 1461, 1462,
              1706, 1928, 1956, 1959, 1983, 1993, 2360, 2365, 2387, 2388},
}
ISPRAVI = {
    'bs-BA': {
        116: 'Šta spada u svaku dobro opskrbljenu kućnu apoteku?',
        193: 'Navedi jedan nacionalni praznik u Evropi ili svijetu.',
        204: '31. oktobra',
        206: 'Navedi jedan poznat fudbalski klub iz Španije ili Italije.',
        207: 'Navedi jedan svjetski poznat fudbalski stadion u Evropi (izvan Njemačke).',
        260: 'Demokratija', 266: 'Prahistorija',
    },
    'sr-RS': {
        26: 'Dvorac Grijer', 69: 'Kjelce', 71: 'Glivice', 77: 'Svinoujšće', 89: 'Dombrova Gurniča', 102: 'Leba',
        116: 'Vjelička', 118: 'Kališ', 164: 'Salcburg', 189: 'Briž',
        262: 'Navedi pojam vezan uz plimnu ravnicu (Vat), oseku i plimu.',
        280: 'Navedi oblik reljefa.',
        640: 'Trpezarijski sto',
        645: 'Šta spada uz mašinu za veš i pranje veša?',
        653: 'Beli veš', 660: 'Deterdžent za fini veš', 727: 'Mešano testo', 730: 'Kuvano testo', 744: 'Peščana masa',
        782: 'Sir sa biberom',
        824: 'Navedi vrstu sladoleda u poslastičarnici.', 828: 'Navedi vrstu sladoleda u poslastičarnici.',
        865: 'Tečni gas', 892: 'Put sa prvenstvom prolaza', 894: 'Kraj puta sa prvenstvom prolaza',
        933: 'Senzor kvaliteta vazduha',
        1046: 'Makaze za cik-cak rez', 1047: 'Makaze za rupice za dugmad', 1058: 'Dugmad', 1082: 'Molerske pantalone',
        1096: 'Herkul Poaro', 1148: 'Ejs Ventura', 1196: 'Postojani olovni vojnik', 1198: 'Sneško Belić',
        1247: 'Verner Hercog', 1264: 'Robert Zemekis', 1268: 'Gaj Riči', 1275: 'Alehandro Gonsales Injaritu',
        1286: 'Lik Beson', 1289: 'Kloi Džao', 1331: 'Tina – mjuzikl o Tini Tarner', 1382: 'Džango Rajnhart',
        1386: 'Kit Džaret', 1392: 'Al Grin', 1404: 'Lorin Hil', 1416: 'Klaus Doldinger', 1427: 'Vilson Piket',
        1435: 'Frenk Oušn', 1547: 'Igra ubice', 1560: 'Vakcinacija', 1612: 'Preslikavanje ekrana',
        1625: 'Fabrička podešavanja', 1793: 'Aston Vila', 1839: 'Đeorđe Hađi',
        1937: 'Velika senica', 1938: 'Plava senica', 1944: 'Senica', 1962: 'Matični mleč', 1999: 'Letnji dremovac',
        2126: 'Sletanje na Mesec', 2221: 'Sletanje na Mesec', 2131: 'Druga kosmička brzina', 2141: 'Vat-čas',
        2207: 'Praistorija', 2239: 'Hirošima', 2283: 'Seren Kjerkegor', 2287: 'Deni Didro', 2302: 'Peter Sloterdajk',
        2332: 'Isabel Aljende', 2359: 'Veštac', 2366: 'Deca iz Bulerbija', 2376: 'Žan-Batist Grenuj',
    },
}
# Haiku je preskočio 06.04.01 (bs-BA) – Claude
DODATNO = {
    'bs-BA': [('A', '06.04.01', '06.04.01_034', 'ekser'), ('A', '06.04.01', '06.04.01_004', 'mašinski vijak'),
              ('A', '06.04.01', '06.04.01_035', 'žičani ekser')],
    'sr-RS': [],
}


def n(s):
    s = (s or '').lower()
    s = s.replace('đ', 'dj')
    s = unicodedata.normalize('NFKD', s)
    s = ''.join(c for c in s if not unicodedata.combining(c))
    return re.sub(r'[^a-z0-9+#]+', ' ', s).strip()


def velicina(novo, staro):
    if novo and staro and staro[0].isupper() and novo[0].islower():
        return novo[0].upper() + novo[1:]
    return novo


def main():
    for g, jez in JEZIK.items():
        k = {t: json.loads((D / 'kopija' / g / f'{t}.json').read_text(encoding='utf-8')) for t in TABLICE}
        ft = {r['code']: r for r in k['katalog_fragen_text'] if r['sprache'] == jez}
        an = {r['code']: r for r in k['katalog_antworten']}
        at = {r['code']: r for r in k['katalog_antworten_text'] if r['sprache'] == jez}
        rijeci, vlasnik = {}, {}                      # pitanje → normalizirani nazivi/aliasi; (pitanje, riječ) → šifra odgovora
        for c, r in at.items():
            if an[c]['status'] != 'Aktivno':
                continue
            for w in [r['name']] + list(r['aliase'] or []):
                rijeci.setdefault(c.split('_')[0], set()).add(n(w)); vlasnik[(c.split('_')[0], n(w))] = c
        redovi = (D / 'prijedlozi' / f'{g}.tsv').read_text(encoding='utf-8').splitlines()[1:]
        stavke = []
        for i, l in enumerate(redovi, 1):
            f = (l.split('\t') + [''] * 5)[:5]
            if i in IZBACI[g]:
                stavke.append(None); continue
            if i in ISPRAVI[g]:
                f[4] = ISPRAVI[g][i]
            stavke.append(f)
        stavke += [[v, fc, kod, at[kod]['name'], novo] for v, fc, kod, novo in DODATNO[g]]
        stavke += [['R', c.split('_')[0], c, '', v] if '_' in c else ['T', c, '', '', v] for c, v in RUCNO[g].items()]
        cnt, log = Counter(), []
        for f in stavke:
            if f is None:
                cnt['izbačeno'] += 1; continue
            vrsta, fc, kod, staro, novo = f
            if vrsta == 'T':
                ft[fc]['frage'] = novo
                cnt['T'] += 1; log.append(f'T {fc}: {novo}')
            elif vrsta == 'R':
                r = at[kod]
                novo = velicina(novo.strip(), r['name'])
                if n(novo) == n(r['name']):
                    cnt['R bez razlike'] += 1; continue
                tko = vlasnik.get((fc, n(novo)))
                if tko and tko != kod:
                    cnt['R preskočeno (drugi odgovor)'] += 1; log.append(f'R- {kod} {r["name"]} → {novo} (postoji kod {tko})'); continue
                stari = r['name']
                al = [a for a in (r['aliase'] or []) if n(a) != n(novo)]
                if n(stari) not in {n(a) for a in al}:
                    al = [stari] + al
                r['name'], r['aliase'] = novo, al
                rijeci[fc].add(n(novo)); vlasnik[(fc, n(novo))] = kod
                cnt['R'] += 1; log.append(f'R {kod}: {stari} → {novo}')
            elif vrsta == 'A':
                r = at[kod]
                dodano = []
                for a in [x.strip() for x in novo.split(';') if x.strip()]:
                    if n(a) in rijeci[fc]:                # već postoji (i kod drugog odgovora) → ne
                        cnt['A preskočeno (postoji)'] += 1; continue
                    r['aliase'] = list(r['aliase'] or []) + [a]
                    rijeci[fc].add(n(a)); vlasnik[(fc, n(a))] = kod; dodano.append(a)
                if dodano:
                    cnt['A'] += 1; log.append(f'A {kod} {r["name"]}: + {", ".join(dodano)}')
            elif vrsta == 'N':
                dijelovi = [x.strip() for x in novo.split(';') if x.strip()]
                if any(n(x) in rijeci[fc] for x in dijelovi):
                    cnt['N preskočeno (postoji)'] += 1; continue
                ime, aliasi = dijelovi[0], list(dict.fromkeys(x for x in dijelovi[1:] if n(x) != n(dijelovi[0])))
                br = max(int(c.split('_')[1]) for c in an if c.startswith(fc + '_')) + 1
                novi = f'{fc}_{br:03d}'
                uzor = next(r for c, r in an.items() if c.startswith(fc + '_') and r['status'] == 'Aktivno')
                an[novi] = dict(uzor, code=novi, status='Aktivno', jackpot=False, neu=None, version=1, aktiv=True, qa='00')
                uzt = at[uzor['code']]
                at[novi] = dict(uzt, code=novi, name=ime, aliase=aliasi, artikel=None, pv_monat=None, pv_quelle='llm',
                                pv_hinweis=f'Haiku prijedlog {g} 10. 12. 2026', pv_zeitraum=None, pv_excel=None, version=1, qa='00')
                k['katalog_antworten'].append(an[novi]); k['katalog_antworten_text'].append(at[novi])
                for x in dijelovi:
                    rijeci[fc].add(n(x)); vlasnik[(fc, n(x))] = novi
                cnt['N'] += 1; log.append(f'N {novi}: {ime}' + (f' ({", ".join(aliasi)})' if aliasi else ''))
        p = D / 'final' / g
        p.mkdir(parents=True, exist_ok=True)
        for t, rows in k.items():
            (p / f'{t}.json').write_text(json.dumps(rows, ensure_ascii=False, indent=0), encoding='utf-8')
        (p / 'primijenjeno.txt').write_text('\n'.join(log) + '\n', encoding='utf-8')
        akt = sum(r['status'] == 'Aktivno' for r in k['katalog_antworten'])
        print(f'{g}: ' + ' · '.join(f'{a} {b}' for a, b in cnt.items()) + f' → odgovora {len(k["katalog_antworten"])} (aktivnih {akt})')


main()
