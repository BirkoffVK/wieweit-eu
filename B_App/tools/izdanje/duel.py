# Duel pitanja iz odgovora gotovih lista izdanja (ed_04 i dalje). Skill: .claude/skills/sadrzaj-duel. Nastalo iz _tmp/duel_152/{gen,pr}.py.
#   py -X utf8 tools/izdanje/duel.py <ed> <ko|ir|nac> <igra> <korak> [--izvor X] [--da]
#     izvor [--pv 10400] [--po N]  liste + ciljevi iz baze, postojeći duel tog jezika (samo čitanje) → izvor/
#     pisanje [--da]               Haiku Batch: jedno pitanje po cilju, oznaka distraktora za Skretnicu
#     spoji                        izlaz/ → kandidati.json + problemi.json (oblik, distraktor na listi, odaje, ponavljanje)
#     distraktori [--da]           slabi distraktori (-) dobivaju uvjerljivu zamjenu; zatim opet spoji
#     provjera [--da] / primijeni  Haiku traži stvarne greške i krivo označene distraktore → problemi.json, oznake
#     paketi                       isto iz pretplate: Sonnet agenti čitaju i odmah ispravljaju (upute/duel_pregled.md); zatim spoji
#     popravak [--da]              pitanja iz problemi.json idu natrag na ISPRAVAK (ništa se ne izbacuje); zatim opet spoji
#     pisi_paketi                  pisanje iz pretplate: pisanje/NNN.txt (oko 100 ciljeva) + pisanje/uputa.md → agenti pišu izlaz/NNN.txt
#     slijepo                      slijepo/NNN.txt bez ključa (izmiješani odgovori) → agenti pišu o_NNN.txt; usporedba duel_slijepo.py
#     stanje | preuzmi | uzorak [N]
# Radna mapa: content/izdanja/ed_NN/duel/<igra>/
import json
import random
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from zajednicko import (IZDANJA, MODEL, UPUTE, batch_posalji, batch_preuzmi, batch_stanje, citaj, igra_cfg, lit, norm, pisi, procjena,  # noqa: E402
                        upit)

sys.stdout.reconfigure(encoding='utf-8')
CILJEVA = 40          # ciljnih odgovora po zahtjevu
PROVJERA = 100        # pitanja po zahtjevu provjere
BEZ_PAKETA = {'BE', 'IE', 'ME', 'MD', 'AL', 'XK'}   # zemlje koje dijele jezični paket → zemlja uvijek piše u pitanju
# Zemlje izvan Europe (27. 12. 2026.): pitanja ostaju u duelu SVOG jezika, bez prijevoda. mapa → (jezik, igrači, pravilo za regije)
SVOJ_JEZIK = {'US': ('us', 'all over the United States'), 'CA': ('cae', 'all over Canada'), 'AU': ('au', 'all over Australia'), 'MX': ('mxs', 'all over Mexico, Central America too'),
              'MXCA': ('mxs', 'Mexico and all of Central America'), 'CA-E': ('caf', 'Quebec and all of French-speaking Canada'),
              # Latinska Amerika i Novi Zeland (28. 12. 2026.): duel ide po jeziku, pa igrači dolaze iz svih zemalja tog jezika → zemlja uvijek piše u pitanju
              **{z: ('ars', 'Argentina, Uruguay and Paraguay (one shared language pool: always name the country the fact belongs to)') for z in ('AR', 'UY', 'PY')},
              'KONUS': ('ars', 'Argentina, Chile, Uruguay and Paraguay (always name the country the fact belongs to)'),
              'CL': ('cls', 'all over Chile'), 'VE': ('ves', 'all over Venezuela'),
              **{z: ('cos', 'Colombia and Ecuador (one shared language pool: always name the country the fact belongs to)') for z in ('CO', 'EC')},
              'ANDI': ('cos', 'Colombia, Venezuela, Ecuador, Peru and Bolivia (always name the country the fact belongs to)'),
              **{z: ('pes', 'Peru and Bolivia (one shared language pool: always name the country the fact belongs to)') for z in ('PE', 'BO')},
              **{z: ('es', 'Spain, Cuba, the Dominican Republic, Puerto Rico and other Spanish-speaking countries (one shared language pool: always name the country or island the fact belongs to)') for z in ('CU', 'KARIB')},
              **{z: ('mxs', 'Mexico and all of Central America (one shared language pool: always name the country the fact belongs to)') for z in ('CR', 'GT', 'HN', 'NI', 'PA', 'SV')},
              'NZ': ('en', 'the United Kingdom, Ireland, New Zealand and other English-speaking countries (one shared language pool: always name New Zealand in the question)')}
DUEL_REZERVA = {'mxs': 'es', 'caf': 'fr', 'ars': 'es', 'cls': 'es', 'cos': 'es', 'pes': 'es', 'ves': 'es'}           # jezik bez svog duela dobiva ovaj: s njim se uspoređuju ponavljanja


def svoj(c):
    z = c['igra'].split('-', 1)[1]
    return SVOJ_JEZIK.get(z) or SVOJ_JEZIK.get(z.split('-')[0])


PROVJERA_UP = (
    'You check multiple-choice quiz questions in {JEZIK} (4 options; * = correct, + = wrong but believable on its own, - = obviously wrong on its own). '
    '{PUBLIKA}\nReport ONLY real errors:\n'
    '- fact: a fact in the question or the correct option is wrong or doubtful\n- correct: the marked option is not correct\n'
    '- ambiguous: a wrong option is also a correct answer (check every wrong option on its own)\n'
    '- giveaway: the question gives away the answer\n- option: an option is nonsense or not the same kind of thing\n'
    '- mark: an option marked + is in fact obviously silly on its own; give its number\n'
    'Normal wording and easy questions are fine.\n'
    'Output one line per error: code<TAB>type<TAB>short reason (for mark: the option number). If no errors: NONE')


def arg(a, k, z):
    return type(z)(a[a.index(k) + 1]) if k in a else z


def popuni(t, c):
    if c['razina'] != 'ko' and svoj(c):
        pub = f'Players come from {svoj(c)[1]}; they all get the same questions, whatever state, province or country they live in.'
        poz = ('**Interesting for all these players**: when the fact belongs to one state, province, country or city and is not widely known, name that place in the question. '
               'The questions stay in this one language, so natural, idiomatic wording of the players is welcome.')
    elif c['razina'] == 'ko':
        pub = 'Players come from all over Europe.'
        poz = ('**Known across Europe**, not only in one country: the questions are translated 1:1 for players in 40 countries – no brands, dishes, TV or '
               'customs of a single country as the point, and nothing that depends on a word, its spelling or first letter.')
    elif c['razina'] == 'ir':
        pub = f'Players come from all countries of this region: {c["opis"]} ({", ".join(c["zemlje"])}).'
        poz = ('**Known in the whole region**; name the country in the question when the fact belongs to one country. The questions are translated 1:1 into '
               'the other languages of the region – nothing that depends on a word, its spelling or first letter.')
    else:
        pub = f'Players live in {c["opis"]}.'
        poz = 'About this country, known to people who live there.'
        if c['gebiet'] in BEZ_PAKETA:
            poz += ' Players of neighbouring countries with the same language see it too, so the question **always names the country**.'
    return t.replace('{JEZIK}', f'{c["jezik_naziv"]} [{c["jezik"]}]').replace('{PUBLIKA}', pub).replace('{POZNATO}', poz)


def k_izvor(ed, c, d, a):
    pv, po = arg(a, '--pv', 10400 if c['razina'] != 'nac' else 8000), arg(a, '--po', 10 ** 6)
    j, zg = lit(c['jezik']), lit(c['izvor']); jd = lit(DUEL_REZERVA.get(c['jezik'], c['jezik']))
    L = upit(f"""select f.code, f.gruppe, coalesce(f.bereich, g.bereich) bereich, t.frage, t.grenzen,
 (select jsonb_agg(jsonb_build_object('c', x.code, 'n', x.name, 'al', x.aliase, 'pv', x.pv_monat) order by x.pv_monat desc nulls last, x.code)
    from (select a.code, at.name, at.aliase, at.pv_monat from public.katalog_antworten a
            join public.katalog_antworten_text at on at.edition = a.edition and at.zielgruppe = a.zielgruppe and at.code = a.code and at.sprache = {j}
           where a.edition = f.edition and a.zielgruppe = f.zielgruppe and a.frage_code = f.code and a.aktiv) x) ant
 from public.katalog_fragen f left join public.katalog_gruppen g on g.edition = f.edition and g.kod = f.gruppe
 join public.katalog_fragen_text t on t.edition = f.edition and t.zielgruppe = f.zielgruppe and t.code = f.code and t.sprache = {j}
 where f.zielgruppe = {zg} and f.edition = {lit(ed)} and f.razina = {lit(c['razina_db'])} and f.aktiv order by f.code""")
    for x in L:
        x['cilj'] = [y['c'] for y in (x['ant'] or []) if (y['pv'] or 0) >= pv][:po]
    pisi(d / 'izvor' / 'liste.json', L)
    st = upit(f"select t.text q, ot.text o from public.duell_fragen f join public.duell_texte t on t.code = f.id and t.sprache = f.sprache "
              f"join public.duell_optionen o on o.frage_id = f.id and o.richtig join public.duell_texte ot on ot.code = o.code and ot.sprache = f.sprache "
              f"where f.sprache = {jd} and f.aktiv")
    pisi(d / 'izvor' / 'postojeci_duel.json', [[x['q'], x['o']] for x in st])
    n = sum(len(x['cilj']) for x in L)
    print(f'{c["igra"]} ({c["izvor"]}, {c["jezik"]}): {len(L)} lista, {n} ciljeva (pv ≥ {pv}), postojećih duel pitanja jezika: {len(st)}')


def lista_txt(x):
    return (f"List question: {x['frage']}\n" + (f"Limits: {x['grenzen']}\n" if x['grenzen'] else '') + f"\nComplete list of accepted answers ({len(x['ant'])}):\n"
            + '\n'.join(y['n'] + (f" ({'; '.join(y['al'])})" if y['al'] else '') for y in x['ant']))


def zahtjev(cid, sustav, tekst, mt=32000):
    return {'custom_id': cid, 'params': {'model': MODEL, 'max_tokens': mt, 'output_config': {'effort': 'low'}, 'system': sustav,
                                         'messages': [{'role': 'user', 'content': tekst}]}}


def k_pisanje(ed, c, d, a):
    L, up, req = citaj(d / 'izvor' / 'liste.json'), popuni((UPUTE / 'duel.md').read_text(encoding='utf-8'), c), []
    for x in L:
        im = {y['c']: y['n'] for y in x['ant'] or []}
        for i in range(0, len(x['cilj']), CILJEVA):
            req.append(zahtjev(f"{x['code'].replace('.', '_')}__{i // CILJEVA + 1}", up, lista_txt(x) + '\n\nTargets (code<TAB>answer):\n'
                               + '\n'.join(f'{k}\t{im[k]}' for k in x['cilj'][i:i + CILJEVA])))
    n = sum(len(x['cilj']) for x in L)
    tu, _, _ = procjena(req)
    ti = n * 390                              # stvarno ed_03: 3,01 M izlaznih tokena za ≈ 7.800 ciljeva
    batch_posalji(d, f'duel_{c["igra"]}', req, a, tu, ti, tu / 1e6 * 0.05 + ti / 1e6 * 0.25)


def parsiraj(txt):
    """Podnosi i izlaz bez „Q“ na početku pitanja i bez broja ispred odgovora."""
    out, cur = [], None
    for l in txt.replace('⇥', '\t').splitlines():
        s = [x.strip() for x in l.strip('`').split('\t')]
        k = next((i for i, x in enumerate(s[:2]) if re.fullmatch(r'\d\d\.\d\d\.\w+_\d+', x)), None)
        if s[0] == '?' and k == 1 or k is not None and len(s) > k + 1 and s[k + 1] == '?':
            out.append({'c': s[k], 'nema': s[-1]}); cur = None
        elif k is not None and len(s) >= k + 3 and s[k + 1] in ('A', 'B'):
            cur = {'c': s[k], 'stil': s[k + 1], 'q': s[k + 2], 'o': []}; out.append(cur)
        elif cur:
            m = next((i for i, x in enumerate(s[:2]) if x in ('*', '+', '-')), None)
            if m is not None and len(s) > m + 1 and s[m + 1]:
                z = s[m]
                cur['o'].append({'r': z == '*', 'w': None if z == '*' else z == '+', 't': s[m + 1], 'e': s[m + 2] if len(s) > m + 2 else ''})
    return out


OPCENITO = re.compile(r'(correct answer|plausible (choice|option|answer)|wrong answer|incorrect)\b[^:]{0,60}\.?$', re.I)


def bez_kurziva(t):
    return re.sub(r'\*+([^*]+)\*+', r'\1', t).strip()


def rijeci(t):
    return {w for w in norm(t).split() if len(w) > 3}


DIS_UP = """You improve wrong answers of multiple-choice quiz questions in {JEZIK}. {PUBLIKA}
In each question the answer marked `-` is a weak wrong answer: silly, a different kind of thing, or obviously impossible. Replace every `-` answer
with a better one:
- the same kind of thing as the correct answer (*), a real thing players know, a real alternative they might pick;
- **definitely wrong** for this question – check it against the question once more; if it could also be correct, choose another;
- not one of the other answers, similar length and form.
If the `-` answer is already the same kind of thing and believable, keep it. Output one line per `-` answer, nothing else:
code<TAB>old answer<TAB>new answer (or = to keep)<TAB>explanation why it is wrong (max. 15 words)"""


def zamjene(d):
    out = {}
    for f in sorted((d / 'izlaz_distraktori').glob('*.txt')) if (d / 'izlaz_distraktori').exists() else []:
        for l in f.read_text(encoding='utf-8').splitlines():
            s = [x.strip() for x in l.split('\t')]
            if len(s) >= 4 and s[2] and s[2] != '=':
                out.setdefault(s[0], {})[re.sub(r'^\d\s*-?\s*|^-\s*', '', s[1])] = (s[2], s[3])
    return out


def k_distraktori(ed, c, d, a):
    P, Z = citaj(d / 'problemi.json', {}), zamjene(d)
    Q = [q for q in citaj(d / 'kandidati.json') if q['c'] not in P and q['c'] not in Z and any(o['w'] is False for o in q['o'])]
    up = popuni(DIS_UP, c)
    kr = len(list((d / 'batch').glob('zahtjevi_distraktori*')))
    req = [zahtjev(f'dis{kr}__{i // 60 + 1:04d}', up, '\n\n'.join(blok(q) for q in Q[i:i + 60]), 24000) for i in range(0, len(Q), 60)]
    tu, _, _ = procjena(req)
    ti = len(Q) * 90
    batch_posalji(d, f'distraktori_{c["igra"]}', req, a, tu, ti, tu / 1e6 * 0.05 + ti / 1e6 * 0.25, 'izlaz_distraktori')


def k_spoji(ed, c, d, a):
    L = citaj(d / 'izvor' / 'liste.json')
    lk = {y['c']: x for x in L for y in x['ant'] or []}
    ime = {y['c']: y['n'] for x in L for y in x['ant'] or []}
    oblici = {x['code']: {norm(v) for y in x['ant'] or [] for v in [y['n'], *(y['al'] or [])]} for x in L}
    post = {}
    for q, o in citaj(d / 'izvor' / 'postojeci_duel.json', []):
        post.setdefault(norm(o), []).append(rijeci(q))
    if c['razina'] != 'ko':                            # KO istog izdanja još nije aktivan u bazi
        ko = d.parent / 'ko' / ('gotovo_en-GB.json' if c['jezik'] == 'en' else f"prijevod/final/{DUEL_REZERVA.get(c['jezik'], c['jezik'])}.json")
        for q in citaj(ko, []):
            post.setdefault(norm(next(o['t'] for o in q['o'] if o['r'])), []).append(rijeci(q['q']))
    if c['razina'] != 'ko' and svoj(c):                # već zaključane mape istog jezika
        for g in d.parent.glob('*/gotovo.json'):
            z = g.parent.name.split('-', 1)[-1]
            if g.parent != d and (SVOJ_JEZIK.get(z) or SVOJ_JEZIK.get(z.split('-')[0]) or [''])[0] == c['jezik']:
                for q in citaj(g):
                    post.setdefault(norm(next(o['t'] for o in q['o'] if o['r'])), []).append(rijeci(q['q']))
    res = {}
    for mapa in ('izlaz', 'izlaz_popravak'):          # popravak zamjenjuje prvu verziju
        for f in sorted((d / mapa).glob('*.txt')) if (d / mapa).exists() else []:
            for q in parsiraj(f.read_text(encoding='utf-8')):
                if q['c'] in lk and not ('nema' in q and q['c'] in res):
                    if 'q' in q:
                        q['q'] = bez_kurziva(q['q'])
                        prije = {o['t']: o['e'] for o in res.get(q['c'], {}).get('o', [])}
                        for o in q['o']:
                            o['t'], o['e'] = bez_kurziva(o['t']), bez_kurziva(o['e'])
                            if OPCENITO.match(o['e']) or not o['e']:      # općenito objašnjenje → izvorno, inače prazno
                                o['e'] = prije.get(o['t'], '')
                    q['kasniji'] = not f.stem[:1].isdigit() and not f.stem.startswith('popravak')
                    res[q['c']] = q
    zam = zamjene(d)
    for k, v in zam.items():
        q = res.get(k)
        if q and q.get('kasniji'):                     # pregled (s_, t_, z_) nastao je NAKON zamjene i ima zadnju riječ
            continue
        for staro, (t, e) in v.items():
            for o in (q or {}).get('o', []):
                if o['t'] == staro and not o['r'] and norm(t) not in {norm(y['t']) for y in q['o']}:
                    o.update(t=t, e=e, w=True)
    obj = {}                                           # izlaz_objasnjenja: šifra⇥odgovor⇥novo objašnjenje
    for f in sorted((d / 'izlaz_objasnjenja').glob('*.txt')) if (d / 'izlaz_objasnjenja').exists() else []:
        for l in f.read_text(encoding='utf-8').splitlines():
            s = [x.strip() for x in l.split('\t')]
            if len(s) >= 3 and s[2]:
                obj[s[0], s[1]] = s[2]
    for k, q in res.items():
        for o in q.get('o', []):
            e = re.sub(r'^(correct|wrong|incorrect)\s*[:,–-]\s*', '', obj.get((k, o['t']), o['e']), flags=re.I)
            e = re.sub(r'^obviously wrong\s*[:,]\s*', '', e, flags=re.I)
            e = re.sub(r"\s*[,;]\s*(so\s+|and\s+|but\s+)?((it|this|she|he|they)('s|\s+is|\s+are)\s+)?(definitely\s+|therefore\s+)?(wrong|correct)(\s+here)?\s*\.?$", '.', e, flags=re.I)
            o['e'] = e[:1].upper() + e[1:]
    ok, prob, nema, br = [], {}, {}, {}
    for x in L:
        for k in x['cilj']:
            q = res.get(k)
            r = None
            if not q:
                r = 'nije napisano'
            elif 'nema' in q:
                nema[k] = q['nema']; br['pisac nije siguran'] = br.get('pisac nije siguran', 0) + 1; continue
            else:
                tocan = next((o['t'] for o in q['o'] if o['r']), '')
                if len(q['o']) != 4 or sum(o['r'] for o in q['o']) != 1:
                    r = 'format: exactly 4 options and 1 correct'
                elif len({norm(o['t']) for o in q['o']}) < 4:
                    r = 'two options are the same'
                elif q['stil'] == 'A' and sum(norm(o['t']) in oblici[x['code']] for o in q['o'] if not o['r']):
                    q['stil'], q['s_liste'] = 'B', True      # provjera posebno gleda je li distraktor s liste također točan
                elif len(norm(tocan)) > 3 and re.search(r'\b' + re.escape(norm(tocan)) + r'\b', norm(q['q'])):
                    r = 'the question contains the answer'
                else:
                    w = rijeci(q['q'])
                    if any(w and len(w & p) / len(w | p) >= 0.6 for p in post.get(norm(tocan), [])):
                        r = 'the same question already exists; ask about another fact'
                    post.setdefault(norm(tocan), []).append(w)
            if r:
                prob[k] = r; br[r] = br.get(r, 0) + 1
            if q and 'q' in q:
                ok.append({**q, 'lista': x['code'], 'gruppe': x['gruppe'], 'bereich': x['bereich'], 'cilj': ime[k]})
    pisi(d / 'kandidati.json', ok); pisi(d / 'problemi.json', prob); pisi(d / 'nema.json', nema)
    u = [sum(1 for o in q['o'] if o['w']) for q in ok]
    print(f'{c["igra"]}: napisano {len(ok)}, za popravak {len(prob)}', br)
    print('uvjerljivih distraktora po pitanju:', {n: u.count(n) for n in range(4)}, '| stil', {s: sum(q['stil'] == s for q in ok) for s in 'AB'})


def blok(q, obj=False):
    return f"### {q['c']}\n{q['q']}\n" + '\n'.join(f"{i + 1} {'*' if o['r'] else '+' if o['w'] else '-'} {o['t']}" + (f"  ({o['e']})" if obj else '') for i, o in enumerate(q['o']))


def k_provjera(ed, c, d, a):
    P = citaj(d / 'problemi.json', {})
    Q = [q for q in citaj(d / 'kandidati.json') if q['c'] not in P]
    up = popuni(PROVJERA_UP, c)
    req = [zahtjev(f'pr__{i // PROVJERA + 1:04d}', up, '\n\n'.join(blok(q) for q in Q[i:i + PROVJERA]), 16000) for i in range(0, len(Q), PROVJERA)]
    tu, _, _ = procjena(req)
    batch_posalji(d, f'provjera_{c["igra"]}', req, a, tu, len(req) * 4000, tu / 1e6 * 0.05 + len(req) * 4000 / 1e6 * 0.25, 'izlaz_provjera')


def k_paketi(ed, c, d, a):
    """Pregled iz pretplate: pregled/NNNN.txt po 100 pitanja → Sonnet agenti (upute/duel_pregled.md) pišu izlaz_popravak/s_NNNN.txt."""
    P = citaj(d / 'problemi.json', {})
    Q = [q for q in citaj(d / 'kandidati.json') if q['c'] not in P]
    for m in ('pregled', 'izlaz_popravak'):
        (d / m).mkdir(exist_ok=True)
    for i in range(0, len(Q), PROVJERA):
        (d / 'pregled' / f'{i // PROVJERA + 1:04d}.txt').write_text('\n\n'.join(blok(q, True) for q in Q[i:i + PROVJERA]), encoding='utf-8')
    print(len(Q), 'pitanja u', -(-len(Q) // PROVJERA), 'paketa')


def k_pisi_paketi(ed, c, d, a):
    L, dio, vel, br = citaj(d / 'izvor' / 'liste.json'), [], 0, 0
    (d / 'pisanje').mkdir(exist_ok=True)
    (d / 'pisanje' / 'uputa.md').write_text(popuni((UPUTE / 'duel.md').read_text(encoding='utf-8'), c) + '\n' + (UPUTE / 'duel_pisanje_agent.md').read_text(encoding='utf-8'), encoding='utf-8')
    for x in [y for y in L if y['cilj']] + [None]:
        if dio and (x is None or vel + len(x['cilj']) > 105):
            br += 1
            (d / 'pisanje' / f'{br:03d}.txt').write_text('\n\n\n'.join(dio), encoding='utf-8'); dio, vel = [], 0
        if x:
            im = {y['c']: y['n'] for y in x['ant']}
            dio.append(f"===== {x['code']}\nList question: {x['frage']}\n" + (f"Limits: {x['grenzen']}\n" if x['grenzen'] else '') + f"Accepted answers ({len(x['ant'])}): "
                       + ' | '.join(y['n'] + (f" (= {'; '.join(y['al'][:3])})" if y['al'] else '') for y in x['ant'])
                       + '\nTargets:\n' + '\n'.join(f'{k}\t{im[k]}' for k in x['cilj']))
            vel += len(x['cilj'])
    print(c['igra'], br, 'paketa,', sum(len(x['cilj']) for x in L), 'ciljeva, znakova', sum(f.stat().st_size for f in (d / 'pisanje').glob('[0-9]*.txt')))


def k_slijepo(ed, c, d, a):
    """Samo pitanja promijenjena od zadnjeg slijepog kruga (slijepo_vidjeno.json); prvi put sva."""
    P, vid = citaj(d / 'problemi.json', {}), citaj(d / 'slijepo_vidjeno.json', {})
    otisak = lambda q: [q['q'], sorted(o['t'] for o in q['o']), next(o['t'] for o in q['o'] if o['r'])]
    Q = [q for q in citaj(d / 'kandidati.json') if q['c'] not in P and vid.get(q['c']) != otisak(q)]
    m = d / 'slijepo'
    if m.exists():
        k = 1
        while (d / f'slijepo_{k}').exists():
            k += 1
        m.rename(d / f'slijepo_{k}')
    m.mkdir(); rnd = random.Random(4); rnd.shuffle(Q)
    for i in range(0, len(Q), 150):
        B = []
        for q in Q[i:i + 150]:
            o = [x['t'] for x in q['o']]; rnd.shuffle(o)
            B.append(f"{q['c']}\n{q['q']}\n" + '\n'.join(f'{n} {t}' for n, t in enumerate(o, 1)))
            vid[q['c']] = otisak(q)
        (m / f'{i // 150 + 1:03d}.txt').write_text('\n\n'.join(B), encoding='utf-8')
    pisi(d / 'slijepo_vidjeno.json', vid)
    print(c['igra'], len(Q), 'pitanja u', -(-len(Q) // 150), 'datoteka')


def k_primijeni(ed, c, d, a):
    Q = citaj(d / 'kandidati.json'); po = {q['c']: q for q in Q}; P = citaj(d / 'problemi.json', {}); br = {}
    for f in sorted((d / 'izlaz_provjera').glob('pr__*.txt')):
        for l in f.read_text(encoding='utf-8').splitlines():
            s = [y.strip() for y in l.split('\t')]
            if len(s) < 2 or s[0] not in po:
                continue
            br[s[1]] = br.get(s[1], 0) + 1
            if s[1] == 'mark':                          # samo oznaka za Skretnicu; pitanje ostaje
                for n in re.findall(r'\b[1-4]\b', s[2] if len(s) > 2 else ''):
                    o = po[s[0]]['o'][int(n) - 1]
                    if not o['r']:
                        o['w'] = False
            elif s[1] in ('fact', 'correct', 'ambiguous', 'giveaway', 'option'):
                P[s[0]] = f'{s[1]}: {s[2] if len(s) > 2 else ""}'
    pisi(d / 'kandidati.json', Q); pisi(d / 'problemi.json', P)
    print(f'{c["igra"]}: provjera {br}; za popravak {len(P)}')


def k_popravak(ed, c, d, a):
    L, P = citaj(d / 'izvor' / 'liste.json'), citaj(d / 'problemi.json', {})
    po = {q['c']: q for q in citaj(d / 'kandidati.json')}
    up, req = popuni((UPUTE / 'duel.md').read_text(encoding='utf-8'), c), []
    for x in L:
        im = {y['c']: y['n'] for y in x['ant'] or []}
        t = [k for k in x['cilj'] if k in P]
        for i in range(0, len(t), CILJEVA):
            tx = '\n\n'.join(f'{k}\t{im[k]}\nProblem: {P[k]}' + (f'\nOld version:\n{blok(po[k])}' if k in po else '') for k in t[i:i + CILJEVA])
            req.append(zahtjev(f"{x['code'].replace('.', '_')}__p{i // CILJEVA + 1}", up, lista_txt(x)
                               + '\n\nThese questions have a problem. Write a corrected question for each target (same output format):\n\n' + tx))
    tu, _, _ = procjena(req)
    ti = len(P) * 390
    batch_posalji(d, f'popravak_{c["igra"]}', req, a, tu, ti, tu / 1e6 * 0.05 + ti / 1e6 * 0.25, 'izlaz_popravak')


def k_uzorak(ed, c, d, a):
    Q = citaj(d / 'kandidati.json')
    for q in random.sample(Q, min(len(Q), int(a[0]) if a and a[0].isdigit() else 15)):
        print(blok(q) + '\n')


KORACI = {'izvor': k_izvor, 'pisi_paketi': k_pisi_paketi, 'slijepo': k_slijepo, 'pisanje': k_pisanje, 'spoji': k_spoji, 'distraktori': k_distraktori, 'provjera': k_provjera, 'primijeni': k_primijeni, 'paketi': k_paketi, 'popravak': k_popravak,
          'uzorak': k_uzorak, 'stanje': lambda ed, c, d, a: batch_stanje(d), 'preuzmi': lambda ed, c, d, a: batch_preuzmi(d)}

if __name__ == '__main__':
    a = sys.argv[1:]
    if len(a) < 4 or a[3] not in KORACI:
        sys.exit('Upotreba: duel.py <ed> <ko|ir|nac> <igra> <korak> – koraci: ' + ', '.join(KORACI))
    cfg = igra_cfg(a[1], a[2], arg(a, '--izvor', '') or None)
    mapa_d = IZDANJA / f'ed_{a[0]}' / 'duel' / cfg['igra']
    for m in ('izvor', 'batch', 'izlaz'):
        (mapa_d / m).mkdir(parents=True, exist_ok=True)
    KORACI[a[3]](a[0], cfg, mapa_d, a[4:])
