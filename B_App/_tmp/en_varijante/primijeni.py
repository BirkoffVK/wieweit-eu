# Primjena pregledanih Haiku prijedloga na kopiju → final/ (kopija ostaje netaknuta). Ništa ne ide u bazu.
# Pregled: Claude – IZBACI = broj retka u prijedlozi/<grupa>.tsv (bez zaglavlja) koji se ne primjenjuje (krivo ili sumnjivo).
#   py -X utf8 primijeni.py voznja | duel
import json, re, sys, unicodedata
from pathlib import Path
from collections import Counter
sys.stdout.reconfigure(encoding='utf-8')
from pravopis import uskladi
R = Path(__file__).resolve().parent
GRUPE = ('en-US', 'en-CA', 'en-AU')
TABLICE = ['katalog_fragen', 'katalog_fragen_text', 'katalog_antworten', 'katalog_antworten_text']

# Pregled Vožnje (Claude, 10. 12. 2026): brojevi iz voznja/prijedlozi/pregled_zajedno.txt (prijedlozi spojeni preko skupina, 793)
IZBACI_VOZNJA_ZAJEDNO = {2, 20, 36, 77, 81, 90, 101, 210, 286, 295, 302, 337, 364, 412, 435, 436, 473, 479, 498, 527, 563, 570, 591,
                         603, 604, 618, 634, 638, 694, 695, 696, 705, 714, 744, 747, 759, 760, 774}
IZBACI_DUEL = {'en-US': set(), 'en-CA': set(), 'en-AU': set()}


def n(s):
    s = unicodedata.normalize('NFKD', (s or '').lower())
    s = ''.join(c for c in s if not unicodedata.combining(c))
    return re.sub(r'[^a-z0-9+#]+', ' ', s).strip()


def redovi(vrsta, g):
    return [(l.split('\t') + [''] * 5)[:5] for l in (R / vrsta / 'prijedlozi' / f'{g}.tsv').read_text(encoding='utf-8').splitlines()[1:] if l]


def voznja():
    D = R / 'voznja'
    kljucevi = json.loads((D / 'prijedlozi' / 'pregled_kljucevi.json').read_text(encoding='utf-8'))
    izbaci = {tuple(kljucevi[i - 1]) for i in IZBACI_VOZNJA_ZAJEDNO}
    for g in GRUPE:
        k = {t: json.loads((D / 'kopija' / g / f'{t}.json').read_text(encoding='utf-8')) for t in TABLICE}
        ft = {r['code']: r for r in k['katalog_fragen_text'] if r['sprache'] == 'en'}
        an = {r['code']: r for r in k['katalog_antworten']}
        at = {r['code']: r for r in k['katalog_antworten_text'] if r['sprache'] == 'en'}
        rijeci = {}
        for c, r in at.items():
            rijeci.setdefault(c.split('_')[0], set()).update([n(r['name'])] + [n(a) for a in r['aliase'] or []])
        cnt, log = Counter(), []
        for vrsta, fc, kod, staro, novo in redovi('voznja', g):
            if (vrsta, fc, kod, staro, novo) in izbaci:
                cnt['izbačeno'] += 1; continue
            novo = uskladi(novo, g)
            if vrsta == 'T':
                ft[fc]['frage'] = novo; cnt['T'] += 1; log.append(f'T {fc}: {novo}')
            elif vrsta == 'M':
                r = at[kod]
                if n(novo) == n(r['name']):
                    continue
                if any(n(novo) in {n(at[c]['name'])} | {n(a) for a in at[c]['aliase'] or []} for c in at if c.startswith(fc + '_') and c != kod):
                    cnt['M preskočeno (drugi odgovor)'] += 1; continue
                stari = r['name']
                if stari[:1].isupper() and novo[:1].islower():
                    novo = novo[0].upper() + novo[1:]
                al = [a for a in (r['aliase'] or []) if n(a) != n(novo)]
                if n(stari) not in {n(a) for a in al}:
                    al.append(stari)
                r['name'], r['aliase'] = novo, al
                rijeci[fc].add(n(novo)); cnt['M'] += 1; log.append(f'M {kod}: {stari} → {novo}')
            elif vrsta == 'A':
                r, dodano = at[kod], []
                for a in [x.strip() for x in novo.split(';') if x.strip()]:
                    if n(a) in rijeci[fc]:
                        cnt['A preskočeno (postoji)'] += 1; continue
                    r['aliase'] = list(r['aliase'] or []) + [a]
                    rijeci[fc].add(n(a)); dodano.append(a)
                if dodano:
                    cnt['A'] += 1; log.append(f'A {kod} {r["name"]}: + {", ".join(dodano)}')
            elif vrsta == 'N':
                dijelovi = [x.strip() for x in novo.split(';') if x.strip()]
                if not dijelovi or any(n(x) in rijeci[fc] for x in dijelovi):
                    cnt['N preskočeno (postoji)'] += 1; continue
                ime, aliasi = dijelovi[0], list(dict.fromkeys(x for x in dijelovi[1:] if n(x) != n(dijelovi[0])))
                br = max(int(c.split('_')[1]) for c in an if c.startswith(fc + '_')) + 1
                novi = f'{fc}_{br:03d}'
                uzor = next(r for c, r in an.items() if c.startswith(fc + '_'))
                an[novi] = dict(uzor, code=novi, status='Aktivno', jackpot=False, neu=None, version=1, aktiv=True, qa='00')
                at[novi] = dict(at[uzor['code']], code=novi, name=ime, aliase=aliasi, artikel=None, pv_monat=None, pv_quelle='llm',
                                pv_hinweis=f'Haiku prijedlog {g} 10. 12. 2026', pv_zeitraum=None, pv_excel=None, version=1, qa='00')
                k['katalog_antworten'].append(an[novi]); k['katalog_antworten_text'].append(at[novi])
                rijeci[fc].update(n(x) for x in dijelovi)
                cnt['N'] += 1; log.append(f'N {novi}: {ime}' + (f' ({", ".join(aliasi)})' if aliasi else ''))
            elif vrsta == 'X' and kod in an:
                an[kod]['status'] = 'Neaktivno'; cnt['X'] += 1; log.append(f'X {kod} {staro}')
        p = D / 'final' / g
        p.mkdir(parents=True, exist_ok=True)
        for t, rows in k.items():
            (p / f'{t}.json').write_text(json.dumps(rows, ensure_ascii=False, indent=0), encoding='utf-8')
        (p / 'primijenjeno.txt').write_text('\n'.join(log) + '\n', encoding='utf-8')
        akt = sum(r['status'] == 'Aktivno' for r in k['katalog_antworten'])
        print(f'Vožnja {g}: ' + ' · '.join(f'{a} {b}' for a, b in cnt.items()) + f' → odgovora {len(k["katalog_antworten"])} (aktivnih {akt})')


def duel():
    D = R / 'duell'
    for g in GRUPE:
        pit = json.loads((D / 'kopija' / f'{g}.json').read_text(encoding='utf-8'))
        po = {q['id'][2:]: q for q in pit}            # bez prefiksa (US-/CA-/AU- ↔ GB-)
        cnt, log, iskljuceno = Counter(), [], set()
        # odbijeno u Claudeovu pregledu: ključevi (vrsta, id, red, staro, novo) – vrijede za svaku skupinu s tim prijedlogom
        odb = {tuple(k) for k in json.loads((D / 'prijedlozi' / 'odbijeno_kljucevi.json').read_text(encoding='utf-8'))}
        sv = list(redovi('duell', g))
        bez_t = {(k[1], k[2]) for k in sv if tuple(k) in odb and k[0] == 'T'}   # odbijen tekst opcije → ni objašnjenje
        for i, k in enumerate(sv, 1):
            vrsta, qid, red, staro, novo = k
            if i in IZBACI_DUEL[g] or tuple(k) in odb or (vrsta == 'E' and (qid, red) in bez_t):
                cnt['izbačeno'] += 1; continue
            q = po.get(qid[2:])
            if q is None:
                continue
            novo = uskladi(novo, g)
            if vrsta == 'X':
                iskljuceno.add(q['id']); cnt['X'] += 1; log.append(f'X {q["id"]}: {novo}'); continue
            j = int(red)
            cilj = q if j == 0 else q['opcije'][j - 1]
            cilj['text' if vrsta == 'T' else 'erklaerung'] = novo
            q.setdefault('prilagodjeno', True)
            cnt[vrsta] += 1; log.append(f'{vrsta} {q["id"]}/{j}: {novo}')
        for q in pit:
            q['aktiv'] = q['id'] not in iskljuceno
            t = [o['text'].strip().lower() for o in q['opcije']]
            if len(set(t)) < len(t):
                print(f'  ⚠ {g} {q["id"]}: ista opcija dvaput: {[o["text"] for o in q["opcije"]]}')
            if sum(o['richtig'] for o in q['opcije']) != 1:
                print(f'  ⚠ {g} {q["id"]}: broj točnih ≠ 1')
            for o in q['opcije']:
                if len(o['text']) > 45 and o['text'].endswith('.'):
                    print(f'  ⚠ {g} {q["id"]}: opcija izgleda kao objašnjenje: {o["text"]}')
        (D / 'final').mkdir(parents=True, exist_ok=True)
        (D / 'final' / f'{g}.json').write_text(json.dumps(pit, ensure_ascii=False, indent=0), encoding='utf-8')
        (D / 'final' / f'{g}_primijenjeno.txt').write_text('\n'.join(log) + '\n', encoding='utf-8')
        print(f'Duel {g}: ' + ' · '.join(f'{a} {b}' for a, b in cnt.items()) +
              f' → {len(pit)} pitanja (aktivnih {sum(q["aktiv"] for q in pit)}, prilagođenih {sum(bool(q.get("prilagodjeno")) for q in pit)})')


if __name__ == '__main__':
    {'voznja': voznja, 'duel': duel}.get((sys.argv[1:] or ['?'])[0], lambda: print(__doc__ or 'py -X utf8 primijeni.py voznja | duel'))()
