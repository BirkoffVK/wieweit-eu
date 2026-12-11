# Izlaz Haikua → final/<jezik>_{woerter,saetze,fragen}.json + izvjestaj, s automatskim ispravcima (Claude, 11. 12. 2026).
#   py -X utf8 sastavi.py            (zatim: py -X utf8 sastavi.py sql → supabase/migrations/)
# Ispravci: oznaka (un/une/m/f/lo/les … → le/la/il/pl), krivi zapisi (bez točnog oblika i duplikata), praznina (više {} → jedna,
# bez {} → oko riječi ako je u rečenici), distraktori (3, poznate šifre, ≠ rješenje), opis ne smije sadržati riječ.
# Što se ne da popraviti, izostavlja se (igra preskače vrstu pitanja kojoj nešto nedostaje); popis u final/<jezik>_izostavljeno.tsv.
import json, re, sys, unicodedata
from collections import Counter
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
sys.path.insert(0, str(Path(__file__).resolve().parent))
import lern  # noqa: E402

D = lern.D
FIN = D / 'final'
FIN.mkdir(exist_ok=True)
OZN = {'fr': {'le': 'le', 'la': 'la', 'pl': 'pl', 'se': 'se', 'un': 'le', 'une': 'la', 'm': 'le', 'f': 'la', 'les': 'pl', "s'": 'se'},
       'it': {'il': 'il', 'la': 'la', 'pl': 'pl', 'si': 'si', 'lo': 'il', 'un': 'il', 'uno': 'il', 'una': 'la', 'm': 'il', 'f': 'la',
              'i': 'pl', 'gli': 'pl', 'le': 'pl'}}
CLAN = {'fr': [('les ', 'pl'), ('le ', 'le'), ('la ', 'la')], 'it': [('gli ', 'pl'), ('i ', 'pl'), ('le ', 'pl'), ('il ', 'il'), ('lo ', 'il'), ('la ', 'la')]}


def bez(s):
    return ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if unicodedata.category(c) != 'Mn')


import difflib


def bezclana(s):
    return re.sub(r"^(der|die|das|le|la|les|l'|il|lo|gli|i|le|un|une|uno|una) ?", '', s.strip(), flags=re.I)


def njem(x, k):
    """x je njemački oblik riječi k (ili sličniji njemačkoj nego ciljnoj riječi)."""
    de = lern.W.get(k)
    if not de:
        return False
    xs = bez(bezclana(x))
    return xs in {bez(bezclana(de['lema'])), bez(bezclana(de['anzeige']))} or bool(re.search('[äöüß]', x))


def blize_njem(x, k, lema):
    de = bez(bezclana(lern.W[k]['lema'])); xs = bez(x)
    return difflib.SequenceMatcher(None, xs, de).ratio() > difflib.SequenceMatcher(None, xs, bez(lema)).ratio() + 0.1


def napomena(nap, lema):
    if not nap or re.search(r'[äöüß]|\b(hier|nicht|Ort|Richtung|auf|nach|und|sich)\b', nap):
        return None
    dijelovi = [p.strip() for p in re.split(r'\s*;\s*', nap)]
    ok = []
    for p in dijelovi:
        m = re.match(r'CH\s*:\s*(.*)', p)
        if m:
            v = m.group(1)
            if re.search(r'same|idem|uguale|même|stesso', v, re.I) or bez(bezclana(v.split('(')[0].strip(' «»"')))== bez(bezclana(lema)) or re.search('[äöüß]', v):
                continue
        ok.append(p)
    return '; '.join(ok) or None


def krivi_pravilom(lema, jez):
    """Tipične greške učenika, redom od najvjerojatnije."""
    out = []
    s = lema
    akc = {'é': 'e', 'è': 'e', 'ê': 'e', 'à': 'a', 'â': 'a', 'î': 'i', 'ô': 'o', 'û': 'u', 'ù': 'u', 'ç': 'c', 'ë': 'e', 'ï': 'i', 'ì': 'i', 'ò': 'o', 'ó': 'o', 'í': 'i', 'ú': 'u'}
    for i, c in enumerate(s):                           # bez naglaska
        if c in akc:
            out.append(s[:i] + akc[c] + s[i + 1:])
    for i in range(1, len(s)):                          # udvojeni → jednostruki
        if s[i] == s[i - 1] and s[i].isalpha():
            out.append(s[:i] + s[i + 1:])
    for i, c in enumerate(s):                           # jednostruki suglasnik → udvojeni (unutar riječi)
        if 0 < i < len(s) - 1 and c in 'lmnprstcfgz' and s[i - 1] != c and s[i + 1] != c and s[i - 1] in 'aeiouàèéìòù' :
            out.append(s[:i] + c + s[i:])
    zam = [('qu', 'k'), ('ch', 'sh'), ('gn', 'nj'), ('ph', 'f'), ('c', 'k'), ('au', 'o'), ('eau', 'o'), ('ai', 'è'), ('gli', 'li'), ('sc', 'sh'), ('z', 's'), ('h', ''), ('y', 'i')]
    for a, b in zam:
        if a in s:
            out.append(s.replace(a, b, 1))
    if jez == 'fr' and s[-1:] in 'stdex' and len(s) > 3:   # nijemo slovo na kraju
        out.append(s[:-1])
    if jez == 'fr' and s[-1:] not in 'e':
        out.append(s + 'e')
    if jez == 'it' and s[-1:] in 'aeio':
        out.append(s[:-1] + {'a': 'e', 'e': 'i', 'i': 'e', 'o': 'u'}[s[-1]])
    for i in range(len(s) - 1):                         # zamjena susjednih slova
        if s[i].isalpha() and s[i + 1].isalpha() and s[i] != s[i + 1]:
            out.append(s[:i] + s[i + 1] + s[i] + s[i + 2:])
    vid = []
    for x in out:
        if x and x != s and x not in vid:
            vid.append(x)
    return vid


def oznaka(jez, d, kod):
    o = (d[4] if len(d) > 4 else '').strip().lower()
    if o in OZN[jez]:
        return OZN[jez][o]
    anz = d[2].strip().lower()
    for c, v in CLAN[jez]:
        if anz.startswith(c):
            return v
    return None          # npr. l' bez roda: oznaka se u igri ne prikazuje


def popravi_prazninu(satz, w):
    g = re.findall(r'\{([^}]*)\}', satz)
    if len(g) == 1:
        return satz
    if len(g) > 1:                                        # {due} giorni {fa} → {due giorni fa}
        m = re.search(r'\{[^}]*\}.*\{[^}]*\}', satz)
        spoj = m.group(0).replace('{', '').replace('}', '')
        if len(spoj.split()) <= 5:
            return satz[:m.start()] + '{' + spoj + '}' + satz[m.end():]
        return None
    for kand in sorted({w[2].strip(), w[3].strip(), re.sub(r"^(le|la|les|l'|il|lo|gli|i|le) ?", '', w[2].strip())}, key=len, reverse=True):
        if kand and len(kand) > 1:
            m = re.search(r'(?<!\w)' + re.escape(kand) + r'(?!\w)', satz, re.I)
            if m:
                return satz[:m.start()] + '{' + m.group(0) + '}' + satz[m.end():]
    return None


RS, RK = {}, {}
for _l in (D / 'rucno_S.tsv').read_text(encoding='utf-8').splitlines()[1:]:
    _r = _l.split('\t')
    RS.setdefault(_r[0], {})[_r[1]] = (_r[2], _r[3])
for _l in (D / 'rucno_K.tsv').read_text(encoding='utf-8').splitlines()[1:]:
    _r = _l.split('\t')
    RK.setdefault(_r[0], {})[_r[1]] = _r[2].split('|')
RF = {}
for _l in (D / 'rucno_F.tsv').read_text(encoding='utf-8').splitlines()[1:]:
    _r = _l.split('\t')
    RF.setdefault(_r[0], {})[_r[1]] = _r[2]


def sastavi(jez):
    red = lern.citaj_izlaz(jez)
    K = {}
    for p in sorted((D / 'izlaz').glob(f'{jez}__dopPK*.tsv')):
        for l in p.read_text(encoding='utf-8').splitlines():
            d = lern.redak(l)
            if d and d[0] == 'K' and len(d) >= 3:
                K[d[1]] = [x for x in d[2].split('|') if x.strip()]
    izost, stat = [], Counter()
    woerter, saetze, fragen = [], [], []
    poznati = set()
    for k in lern.KODOVI:
        d = red['W'].get(k)
        if not d or len(d) < 4 or lern.DE_RIJEC.search(d[2]):
            izost.append(f'{k}\tW\t' + ('?' if k in red['?'] else 'nema / njemački')); continue
        anz, lema = (d[2].strip() or d[3].strip()), (d[3].strip() or d[2].strip())
        if len(d) == 6 and '|' not in d[5]:          # krivi zapisi izostavljeni, napomena pomaknuta u njihov stupac
            d = d[:5] + ['', d[5]]
        krivo = []
        for x in (d[5] if len(d) > 5 else '').split('|'):
            x = x.strip()
            if x and x.lower() != lema.lower() and x.lower() != anz.lower() and x not in krivo and len(x.split()) <= len(lema.split()) + 1 \
                    and not njem(x, k) and not blize_njem(x, k, lema) and not re.search(r'\b(sie|ein|der|die|das)\b', x):
                krivo.append(x)
        for x in K.get(k, []):                     # popravak (popravak.py): dopuni do 3
            x = x.strip()
            if len(krivo) < 3 and x and x.lower() != lema.lower() and x.lower() != anz.lower() and x not in krivo and not njem(x, k):
                krivo.append(x)
                stat['krivi zapisi dopunjeni'] += 1
        if len(krivo) < 3:
            stat['krivi zapisi < 3'] += 1
        nap = napomena((d[6].strip() if len(d) > 6 else '') or None, lema)
        woerter.append({'kod': k, 'lema': lema, 'anzeige': anz, 'oblik': oznaka(jez, d, k), 'falsch': krivo[:3], 'napomena': nap})
        poznati.add(k)
    imam = {w['kod'] for w in woerter}
    for l in (D / 'rucno_W.tsv').read_text(encoding='utf-8').splitlines()[1:]:
        r = l.split('\t')
        if r[0] == jez and r[1] not in imam:
            woerter.append({'kod': r[1], 'lema': r[3], 'anzeige': r[2], 'oblik': r[4] or None, 'falsch': r[5].split('|'), 'napomena': (r[6] if len(r) > 6 else '') or None})
            stat['ručno (Claude)'] += 1
    woerter.sort(key=lambda w: w['kod'])
    zamjena = {}                                       # rucno_W2.tsv: riječ ostala njemačka → Claudeov prijevod (zamjenjuje Haikuov)
    for l in (D / 'rucno_W2.tsv').read_text(encoding='utf-8').splitlines()[1:]:
        r = l.split('\t')
        if r[0] == jez:
            zamjena[r[1]] = r
    for w in woerter:
        if w['kod'] in zamjena:
            r = zamjena[w['kod']]
            w.update({'anzeige': r[2], 'lema': r[3], 'oblik': None, 'falsch': [], 'napomena': None}); stat['ručno zamijenjeno'] += 1
    rucni = {w['kod'] for w in woerter} - poznati
    sve_lema = {bez(w['lema']) for w in woerter} | {bez(w['anzeige']) for w in woerter}
    for w in woerter:                                  # isto pisanje velikog/malog slova kao riječ, bez duplikata
        nf = []
        for x in w['falsch']:
            if w['lema'][:1].islower() and x[:1].isupper() and not x[1:2].isupper():
                x = x[0].lower() + x[1:]
            if x.lower() != w['lema'].lower() and x.lower() not in [y.lower() for y in nf]:
                nf.append(x)
        w['falsch'] = nf
    for w in woerter:                                  # krivi zapisi do 3: pravilom (tipične greške učenika)
        if len(w['falsch']) < 3:
            for x in krivi_pravilom(w['lema'], jez):
                if len(w['falsch']) >= 3:
                    break
                if x.lower() != w['lema'].lower() and x not in w['falsch'] and bez(x) not in sve_lema - {bez(w['lema'])} or (bez(x) == bez(w['lema']) and x != w['lema'] and x not in w['falsch']):
                    w['falsch'].append(x); stat['krivi zapisi pravilom'] += 1
        if len(w['falsch']) < 3 and w['lema'] in RK.get(jez, {}):
            w['falsch'] = RK[jez][w['lema']]; stat['krivi zapisi ručno'] += 1
        if len(w['falsch']) < 3:
            stat['krivi zapisi < 3 (kraj)'] += 1
    ciljne = {w['kod']: w for w in woerter}
    for k in sorted(ciljne):
        w = ['W', k, ciljne[k]['anzeige'], ciljne[k]['lema']]
        for s in lern.S.get(k, []):
            d = red['S'].get(s['satz_id'])
            if s['satz_id'] in RS.get(jez, {}):           # Claudeova rečenica (pregledana; ime/posuđenica s umlautom dopuštena)
                satz, abl = RS[jez][s['satz_id']]
                ab = [{'form': x.split(':', 1)[1], 'kod': x.split(':', 1)[0]} for x in abl.split('|')]
                saetze.append({'satz_id': s['satz_id'], 'kod': k, 'satz': satz, 'loesung': re.search(r'\{([^}]*)\}', satz).group(1), 'ablenker': ab})
                stat['rečenica ručno'] += 1
                continue
            if not d or len(d) < 4 or lern.DE_RIJEC.search(d[2]):
                izost.append(f"{s['satz_id']}\tS\tnema / njemački"); continue
            satz = popravi_prazninu(d[2].strip(), w)
            if not satz:
                izost.append(f"{s['satz_id']}\tS\tpraznina: {d[2]}"); continue
            if satz != d[2].strip():
                stat['praznina popravljena'] += 1
            loes = re.search(r'\{([^}]*)\}', satz).group(1).strip()
            if k in zamjena and njem(loes, k):
                izost.append(f"{s['satz_id']}\tS\tnjemačka praznina"); continue
            ab = []
            for x in d[3].split('|'):
                if ':' in x:
                    c, f = x.split(':', 1)
                    c, f = c.strip(), f.strip()
                    prev = False
                    if f and njem(f, c) and c in ciljne:
                        prev = True
                        cw = ciljne[c]
                        f = cw['anzeige'] if re.match(r"^(le|la|les|l'|il|lo|gli|i|le|un|une|uno|una)\b", loes, re.I) else bezclana(cw['anzeige'])
                        stat['distraktor preveden'] += 1
                    if f and (prev or not njem(f, c)) and bez(f) != bez(loes) and (c in lern.B) and all(bez(f) != bez(a['form']) for a in ab):
                        ab.append({'form': f, 'kod': c})
            if len(ab) < 3:                          # dopuni drugim pojmom iste vrste (osnovni oblik), bez ponavljanja
                vid = {bez(loes)} | {bez(x['form']) for x in ab}
                vrsta = lern.B[k]['vrsta']
                for z in sorted(ciljne, key=lambda z: (z[2:4] != k[2:4], abs(int(z[5:]) - int(k[5:])))):
                    if len(ab) >= 3:
                        break
                    cw = ciljne[z]
                    f = cw['anzeige'] if re.match(r"^(le|la|les|l'|il|lo|gli|i|le|un|une|uno|una)\b", loes, re.I) else bezclana(cw['anzeige'])
                    if z != k and lern.B.get(z, {}).get('vrsta') == vrsta and bez(f) not in vid and not njem(f, z):
                        ab.append({'form': f, 'kod': z}); vid.add(bez(f)); stat['distraktor zamijenjen'] += 1
            if len(ab) != 3:
                izost.append(f"{s['satz_id']}\tS\tdistraktori: {d[3]}"); continue
            saetze.append({'satz_id': s['satz_id'], 'kod': k, 'satz': satz, 'loesung': loes, 'ablenker': ab})
        for f in lern.F.get(k, []):
            d = red['F'].get(f['frage_id'])
            if f['frage_id'] in RF.get(jez, {}):
                d = ['F', f['frage_id'], RF[jez][f['frage_id']]]; stat['opis ručno'] += 1
            if not d or lern.DE_RIJEC.search(d[2]):
                izost.append(f"{f['frage_id']}\tF\tnema / njemački"); continue
            t = d[2].strip()
            lw = bez(re.sub(r"^(le|la|les|l'|il|lo|gli|i|le) ?", '', w[3].strip() or w[2].strip()))
            if len(lw) >= 4 and re.search(r'(?<!\w)' + re.escape(lw[:max(4, len(lw) - 2)]), bez(t)):
                izost.append(f"{f['frage_id']}\tF\tsadrži riječ: {t}"); continue
            fragen.append({'frage_id': f['frage_id'], 'text': t})
    for n, v in (('woerter', woerter), ('saetze', saetze), ('fragen', fragen)):
        (FIN / f'{jez}_{n}.json').write_text(json.dumps(v, ensure_ascii=False, indent=0), encoding='utf-8')
    (FIN / f'{jez}_izostavljeno.tsv').write_text('\n'.join(izost) + '\n', encoding='utf-8')
    print(f"{jez}: riječi {len(woerter)}/{len(lern.KODOVI)} · rečenice {len(saetze)}/{sum(len(v) for v in lern.S.values())} · "
          f"opisi {len(fragen)}/{sum(len(v) for v in lern.F.values())} · izostavljeno {len(izost)} {dict(Counter(x.split(chr(9))[1] for x in izost))} · {dict(stat)}")


def q(s):
    return 'null' if s is None else "'" + s.replace("'", "''") + "'"


def sql():
    out = Path('C:/B_U_26/wieweit-eu/B_App/supabase/migrations')
    for f in out.glob('20261211710000_lernen_frit_*'):
        f.unlink()
    glava = '-- Lernen fr/it iz de (Haiku + Claudeov pregled, 11. 12. 2026). Izvor: B_App/_tmp/lernen_frit/sastavi.py – ne uređivati ručno.\n'
    for jez in lern.JEZIK:
        dij = {}
        W_ = json.loads((FIN / f'{jez}_woerter.json').read_text(encoding='utf-8'))
        dij['woerter'] = [("insert into public.lern_woerter (kod, sprache, lema, anzeige, oblik, razina, cestoca, falsch, napomena)\n"
                           "select x.kod, x.sprache, x.lema, x.anzeige, x.oblik, d.razina, d.cestoca, x.falsch, x.napomena from (values\n",
                           f"({q(w['kod'])},'{jez}',{q(w['lema'])},{q(w['anzeige'])},{q(w['oblik'])},array[{','.join(q(x) for x in w['falsch'])}]::text[],{q(w['napomena'])})",
                           ") as x(kod, sprache, lema, anzeige, oblik, falsch, napomena)\njoin public.lern_woerter d on d.kod = x.kod and d.sprache = 'de'\n"
                           "on conflict (kod, sprache) do update set lema = excluded.lema, anzeige = excluded.anzeige, oblik = excluded.oblik,\n"
                           "  falsch = excluded.falsch, napomena = excluded.napomena, geaendert = now();\n") for w in W_]
        S_ = json.loads((FIN / f'{jez}_saetze.json').read_text(encoding='utf-8'))
        dij['saetze'] = [("insert into public.lern_saetze (satz_id, sprache, kod, satz, loesung, ablenker) values\n",
                          f"({q(s['satz_id'])},'{jez}',{q(s['kod'])},{q(s['satz'])},{q(s['loesung'])},{q(json.dumps(s['ablenker'], ensure_ascii=False))}::jsonb)",
                          "\non conflict (satz_id, sprache) do update set satz = excluded.satz, loesung = excluded.loesung, ablenker = excluded.ablenker, geaendert = now();\n") for s in S_]
        F_ = json.loads((FIN / f'{jez}_fragen.json').read_text(encoding='utf-8'))
        dij['fragen'] = [("insert into public.lern_fragen_text (frage_id, sprache, text) values\n", f"({q(f['frage_id'])},'{jez}',{q(f['text'])})",
                          "\non conflict (frage_id, sprache) do update set text = excluded.text, geaendert = now();\n") for f in F_]
        for n, redovi in dij.items():
            i, dio, vel = 1, [], 0
            def pisi():
                p = out / f'20261211710000_lernen_frit_{jez}_{n}_{i:02d}.sql'
                p.write_text(glava + redovi[0][0] + ',\n'.join(r[1] for r in dio) + '\n' + redovi[0][2], encoding='utf-8')
                print(p.name, f'{p.stat().st_size // 1024} KB')
            for r in redovi:
                if vel > 850_000:
                    pisi(); i += 1; dio, vel = [], 0
                dio.append(r); vel += len(r[1].encode('utf-8'))
            if dio:
                pisi()


if __name__ == '__main__':
    if sys.argv[1:] == ['sql']:
        sql()
    else:
        for j in lern.JEZIK:
            sastavi(j)
