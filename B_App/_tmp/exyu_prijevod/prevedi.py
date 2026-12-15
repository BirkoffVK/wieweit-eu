# Ex-YU: hr-HR → sl (sl-SI), mk (mk-MK), sq (sq-XK) – Vožnja ed_02, Duel ed_02, nazivi grupa. 12. 12. 2026.
# Metoda: A_Doku/AA_Strategija/wie-weit-metoda-prijevod-sadrzaja.md; uzorak _tmp/schweiz_prijevod/prevedi_ch.py.
# Kresimir 12. 12.: Haiku radi kao AGENT unutar pretplate (ne Batch API); Vožnja: 152 zajednička pitanja 1:1 (isti odgovori, iste šifre).
#
#   py -X utf8 prevedi.py pripremi            – ulaz/<vrsta>/<jezik>/NNN.txt + upute/<vrsta>_<jezik>.md (bez modela)
#   py -X utf8 prevedi.py spoji voznja|duel|grupe   – izlaz/ → final/<vrsta>_<jezik>.tsv + izvjestaj (+ popis paketa za ponovo)
import json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')

D = Path(__file__).resolve().parent
PAKET = {'voznja': 900, 'duel': 80}        # voznja: odgovora po paketu (pitanja se ne dijele); duel: pitanja po paketu

# hrvatska geografija – ne prevodi se (lokalna pitanja skupine dopisuje Claude)
GEO_HR = {'01.02.12', '01.02.13', '01.03.18', '01.04.13', '01.05.19'}
SAVA_DRAVA = '01.01.14'                    # ostaje samo za Sloveniju (Sava i Drava teku kroz SI)

JEZICI = {
    'sl': {
        'SKUPINA': 'sl-SI', 'JEZIK': 'slovenski', 'ZEMLJA': 'Slovenija', 'GRAD': 'Ljubljana', 'JEZIK_LOK': 'slovenskom',
        'GLAGOL': '„Navedi …“',
        'OPIS_JEZIKA': 'standardni (knjižni) slovenski, bez hrvatskih oblika i lažnih prijatelja. Primjeri PRAVILNIH slovenskih riječi (njih koristi): '
                       'mesto (ne grad), kruh, mleko, krompir, vlak, letalo, nogomet, hladilnik, sladoled, sir, ura.',
        'MJESTA': 'slovenski eksonimi gdje postoje: Dunaj, Gradec, Celovec, Benetke, Trst, Gorica, Reka, Zagreb, Beograd, München, Rim, '
                  'Pariz, Carigrad; inače izvorni naziv.',
        'PISMO': 'latinica (č, š, ž).',
    },
    'mk': {
        'SKUPINA': 'mk-MK', 'JEZIK': 'makedonski', 'ZEMLJA': 'Sjeverna Makedonija', 'GRAD': 'Skopje', 'JEZIK_LOK': 'makedonskom',
        'GLAGOL': '„Наведи …“',
        'OPIS_JEZIKA': 'standardni makedonski jezik, bez srpskih i bugarskih oblika. Primjeri PRAVILNIH makedonskih riječi (njih koristi): воз, авион, фудбал, леб, млеко, компир, сирење.',
        'MJESTA': 'makedonski oblici: Виена, Загреб, Белград, Сараево, Љубљана, Минхен, Рим, Париз, Солун, Истанбул; strana imena osoba '
                  'i mjesta fonetski ćirilicom (Шекспир, Минхен).',
        'PISMO': '**samo ćirilica** (makedonska abeceda: ѓ, ќ, ѕ, љ, њ, џ, ј). Marke, kratice i simboli ostaju izvorno latinicom '
                 '(BMW, iPhone, UNESCO, km, Fe). Latinični zapis za aliase dodaje skripta – ti ga NE pišeš.',
    },
    'sq': {
        'SKUPINA': 'sq-XK', 'JEZIK': 'albanski', 'ZEMLJA': 'Kosovo', 'GRAD': 'Priština (Prishtinë)', 'JEZIK_LOK': 'albanskom',
        'GLAGOL': '„Përmend …“',
        'OPIS_JEZIKA': 'standardni albanski (gjuha standarde), kako se piše na Kosovu i u Albaniji; ne gegijski dijalekt.',
        'MJESTA': 'albanski oblici: Vjenë, Romë, Paris, Mynih, Zagreb, Beograd, Shkup, Prishtinë, Prizren, Tiranë, Selanik, Stamboll; '
                  'strana imena osoba u uobičajenom albanskom zapisu.',
        'PISMO': 'latinica (ç, ë). Naziv u obliku koji igrač najčešće upiše (obično neodređeni oblik: Prishtinë, Tiranë); '
                 'drugi oblik (određeni: Prishtina, Tirana) ide u alias.',
    },
}


def ucitaj(ime):
    s = (D / 'izvor' / f'{ime}.json').read_text(encoding='utf-8')
    return json.loads(s[s.index('{'):])['rows']


def cisto(s):
    return (s or '').replace('\t', ' ').replace('\n', ' ').strip()


def voznja_pitanja(j):
    return [r for r in ucitaj('voznja') if r['ant'] and r['code'] not in GEO_HR and (r['code'] != SAVA_DRAVA or j == 'sl')]


def duel_pitanja(j):
    return [r for r in ucitaj('duel') if r['katalog_code'] not in GEO_HR and (r['katalog_code'] != SAVA_DRAVA or j == 'sl')]


def blok_voznja(r):
    return '\n'.join(['\t'.join(['Q', r['code'], cisto(r['frage']), cisto(r['grenzen'])])]
                     + ['\t'.join(['A', a['c'], cisto(a['n']), ' | '.join(cisto(x) for x in a['a']), cisto(a['e'])]) for a in r['ant']])


def blok_duel(r):
    return '\n'.join(['\t'.join(['Q', r['id'], cisto(r['frage'])])]
                     + ['\t'.join([str(o['nr']), '*' if o['r'] else '-', cisto(o['t']), cisto(o['e'])]) for o in r['opt']])


def paketi(vrsta, j):
    if vrsta == 'grupe':
        return [[r for r in ucitaj('grupe')]]
    if vrsta == 'voznja':
        out, cur, n = [], [], 0
        for r in voznja_pitanja(j):
            if cur and n + len(r['ant']) > PAKET['voznja']:
                out.append(cur); cur, n = [], 0
            cur.append(r); n += len(r['ant'])
        return out + ([cur] if cur else [])
    sve = duel_pitanja(j)
    return [sve[i:i + PAKET['duel']] for i in range(0, len(sve), PAKET['duel'])]


def upute(vrsta, j):
    t = (D / 'upute' / f'{vrsta}.md').read_text(encoding='utf-8')
    for k, v in JEZICI[j].items():
        t = t.replace('{' + k + '}', v)
    return t


def pripremi():
    for vrsta in ('voznja', 'duel', 'grupe'):
        for j in JEZICI:
            p = D / 'ulaz' / vrsta / j
            p.mkdir(parents=True, exist_ok=True)
            for f in p.glob('*.txt'):
                f.unlink()
            pk = paketi(vrsta, j)
            for i, d in enumerate(pk, 1):
                if vrsta == 'grupe':
                    txt = '\n'.join(f'G\t{r["kod"]}\t{cisto(r["name"])}' for r in d)
                else:
                    txt = '\n\n'.join((blok_voznja if vrsta == 'voznja' else blok_duel)(x) for x in d)
                (p / f'{i:03d}.txt').write_text(txt + '\n', encoding='utf-8')
            (D / 'upute' / f'{vrsta}_{j}.md').write_text(upute(vrsta, j), encoding='utf-8')
            n = sum(len(x['ant']) for d in pk for x in d) if vrsta == 'voznja' else sum(len(d) for d in pk)
            print(f'{vrsta} {j}: {len(pk)} paketa, {n} {"odgovora" if vrsta == "voznja" else "stavki"}')


# ---------- spajanje ----------
def citaj_izlaz(vrsta, j):
    p = D / 'izlaz' / vrsta / j
    out = {}
    for f in (sorted(p.glob('*.txt')) if p.exists() else []):          # 003.txt + nastavci 003b.txt, 003c.txt …
        out[f.stem[:3]] = out.get(f.stem[:3], '') + f.read_text(encoding='utf-8').replace('⇥', '\t') + '\n'
    return out


def parsiraj_voznja(txt):
    res, cur = {}, None
    for l in txt.splitlines():
        f = l.rstrip('\r').split('\t')
        if f[0] == 'Q' and len(f) >= 3:
            cur = {'frage': f[2].strip(), 'grenzen': f[3].strip() if len(f) > 3 else '', 'ant': {}}; res[f[1].strip()] = cur
        elif f[0] == 'A' and cur is not None and len(f) >= 3:
            cur['ant'][f[1].strip()] = (f[2].strip(), [x.strip() for x in (f[3] if len(f) > 3 else '').split('|') if x.strip()])
    return res


def parsiraj_duel(txt):
    res, cur = {}, None
    for l in txt.splitlines():
        l = l.rstrip('\r')
        if not l.strip() or l.startswith('```'):
            continue
        m = re.match(r'^\?\s*(HR-[\d.]+-\d{3})\s*(.*)$', l)
        if m:
            res[m.group(1)] = {'st': '?', 'razlog': m.group(2).strip()}; cur = None; continue
        f = l.split('\t')
        if f[0] == 'Q' and len(f) >= 3:
            q = [x.strip() for x in f[2:] if x.strip()]
            if q and q[0] in ('T', 'STATUS: T'):
                q = q[1:]
            cur = {'st': 'T', 'q': ' '.join(q), 'opt': {}}; res[f[1].strip()] = cur
            continue
        f[0] = f[0].strip().rstrip('*').strip()
        if cur is not None and f[0] in ('1', '2', '3', '4') and len(f) >= 2:
            if f[1].strip() in ('*', '-') and len(f) >= 3:
                f = [f[0]] + f[2:]
            cur['opt'][int(f[0])] = (f[1].strip(), f[2].strip() if len(f) > 2 else '')
    return res


def spoji(vrsta):
    (D / 'final').mkdir(exist_ok=True)
    for j in JEZICI:
        izl = citaj_izlaz(vrsta, j)
        pk = paketi(vrsta, j)
        red, izv, br, ponovo = [], [], {}, []
        for i, d in enumerate(pk, 1):
            txt = izl.get(f'{i:03d}')
            if txt is None:
                ponovo.append(f'{i:03d}'); br['paket_nedostaje'] = br.get('paket_nedostaje', 0) + 1; continue
            if vrsta == 'grupe':
                res = {f[1].strip(): f[2].strip() for f in (l.split('\t') for l in txt.splitlines()) if f[0] == 'G' and len(f) >= 3}
                for r in d:
                    if res.get(r['kod']):
                        red.append(f'{r["kod"]}\t{res[r["kod"]]}'); br['ok'] = br.get('ok', 0) + 1
                    else:
                        izv.append(f'{r["kod"]}\tnedostaje\t'); br['nedostaje'] = br.get('nedostaje', 0) + 1
                continue
            res = (parsiraj_voznja if vrsta == 'voznja' else parsiraj_duel)(txt)
            los = 0
            for x in d:
                code = x['code'] if vrsta == 'voznja' else x['id']
                r = res.get(code)
                if vrsta == 'voznja':
                    if r is None:
                        st = 'nedostaje'; izv.append(f'{code}\tnedostaje\t'); los += 1
                    else:
                        sifre = [a['c'] for a in x['ant']]
                        fali = [s for s in sifre if s not in r['ant'] or not r['ant'][s][0]]
                        st = 'ok' if not fali else 'nepotpuno'
                        if fali:
                            izv.append(f'{code}\tnepotpuno\t{len(fali)}: {" ".join(fali[:10])}'); los += 1
                        red.append('\t'.join(['Q', code, r['frage'], r['grenzen']]))
                        red += ['\t'.join(['A', s, r['ant'][s][0], ' | '.join(r['ant'][s][1])]) for s in sifre if s in r['ant'] and r['ant'][s][0]]
                else:
                    if r is None:
                        st = 'nedostaje'; izv.append(f'{code}\tnedostaje\t'); los += 1
                    elif r['st'] == '?':
                        st = '?'; izv.append(f'{code}\t?\t{r["razlog"]}')
                    elif sorted(r['opt']) != [1, 2, 3, 4] or not r['q'] or any(not t for t, _ in r['opt'].values()):
                        st = 'neispravno'; izv.append(f'{code}\tneispravno\t{len(r["opt"])} odgovora'); los += 1
                    else:
                        st = 'T'
                        red.append('\t'.join(['Q', code, r['q']]))
                        red += ['\t'.join([str(n), '*' if next(o['r'] for o in x['opt'] if o['nr'] == n) else '-', *r['opt'][n]]) for n in (1, 2, 3, 4)]
                br[st] = br.get(st, 0) + 1
            if los > len(d) // 4:
                ponovo.append(f'{i:03d}')
        (D / 'final' / f'{vrsta}_{j}.tsv').write_text('\n'.join(red) + '\n', encoding='utf-8')
        (D / 'final' / f'{vrsta}_{j}_izvjestaj.tsv').write_text('šifra\tstanje\tnapomena\n' + '\n'.join(izv) + '\n', encoding='utf-8')
        print(f'{vrsta} {j}: {len(pk)} paketa → {br}' + (f' · ponovo pakete: {" ".join(ponovo)}' if ponovo else ''))


if __name__ == '__main__':
    a = sys.argv[1:]
    {'pripremi': pripremi, 'spoji': lambda: spoji(a[1])}[a[0]]()
