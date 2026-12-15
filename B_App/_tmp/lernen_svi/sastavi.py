# Izlaz batcha → final/<jezik>_{woerter,saetze,fragen}.json s automatskim ispravcima (Claude, 14. 12. 2026; iz _tmp/lernen_frit/sastavi.py).
#   py -X utf8 sastavi.py [jezik …]      sastavi + izvještaj (što još treba dopunu: lern.py posalji --dopuna)
#   py -X utf8 sastavi.py sql            → supabase/migrations/20261214287000_lernen_svi_*
# Pravilo (fr/it): validator ne izbacuje stavke – šalje ih na dopunu; jezik je gotov kad su brojevi jednaki de (5.804 / 11.602 / 5.507).
import json, re, sys, unicodedata
from collections import Counter
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
sys.path.insert(0, str(Path(__file__).resolve().parent))
import lern  # noqa: E402

D = lern.D
FIN = D / 'final'
FIN.mkdir(exist_ok=True)
PISMO = {'bg': '[Ѐ-ӿ]', 'mk': '[Ѐ-ӿ]', 'uk': '[Ѐ-ӿ]', 'ru': '[Ѐ-ӿ]', 'el': '[Ͱ-Ͽ]', 'hy': '[԰-֏]', 'ka': '[Ⴀ-ჿ]'}
DE = re.compile(r'\b(und|nicht|eine|einen|für|sich|wird|werden|oder|dass|auch|Sie)\b|ß')
DE_LB = re.compile(r'\b(und|nicht|eine|einen|für|wird|werden)\b|ß')
CLAN = re.compile(r"^(der|die|das|el|la|los|las|lo|o|a|os|as|les|l'|de|het|en|ett|et|η|ο|το|οι|τα|an|an t-|il-|l-|d'|den|dat|di)\s?", re.I)


IZNIMKE = {'nl': {'nicht', 'werden'}, 'sl': {'oder'}, 'et': {'und', 'oder'}, 'da': set(), 'nb': set()}   # riječi koje su u tom jeziku ispravne


def njemacki(jez, t):
    if jez in IZNIMKE:
        t = re.sub(r'\b(' + '|'.join(IZNIMKE[jez] or {'#'}) + r')\b', ' ', t)
    if (DE_LB if jez == 'lb' else DE).search(t):
        return True
    if jez in PISMO and re.search(r'[äöüß]', t):
        return True
    return False


def bez_pisma(jez, t):
    return jez in PISMO and not re.search(PISMO[jez], t)


def bez(s):
    return ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if unicodedata.category(c) != 'Mn')


def redak(l):
    l = l.replace('\\t', '\t').replace('⇥', '\t').strip('\r')
    if '\t' not in l:
        return None
    d = [x.strip() for x in l.split('\t')]
    if re.match(r'^W-\d\d-\d{4}$', d[0]):
        d = ['W'] + d
    if d[0] == 'F' and len(d) > 1 and re.match(r'^W-\d\d-\d{4}-\d$', d[1]):
        d[1] = 'F-' + d[1]
    return d


def citaj_izlaz(jez):
    red = {'W': {}, 'S': {}, 'F': {}}
    dat = sorted((D / 'izlaz').glob(f'{jez}__*.tsv'))
    dat = [x for x in dat if '__p' in x.name] + [x for x in dat if '__dop' in x.name] + [x for x in dat if '__fnew' in x.name]   # dopune pa novi opisi zadnji (pregaze)
    for p in dat:
        for l in p.read_text(encoding='utf-8').splitlines():
            d = redak(l)
            if d and d[0] in red and len(d) >= 3:
                red[d[0]][d[1]] = d
    for r in RUCNO.get(jez, []):                           # Claudeovi ručni ispravci (rucno.tsv) – zadnji, pregaze sve
        if r[0] == 'W':
            red['W'][r[1]] = ['W', r[1], r[2], r[3], r[4] if len(r) > 4 else '', '']
        elif r[0] == 'S':
            red['S'][r[1]] = ['S', r[1], r[2], r[3] if len(r) > 3 else '']
        elif r[0] == 'F':
            red['F'][r[1]] = ['F', r[1], r[2]]
    return red


def krivi_pravilom(lema):
    out = []; s = lema
    nfd = bez(s)
    if nfd != s.lower():
        out.append(''.join(c for c in unicodedata.normalize('NFD', s) if unicodedata.category(c) != 'Mn'))
    for i in range(1, len(s)):
        if s[i] == s[i - 1] and s[i].isalpha():
            out.append(s[:i] + s[i + 1:])
    for i in range(1, len(s) - 1):
        if s[i].isalpha() and s[i] not in 'aeiouаеиоуαεηιουաեիոუაეიოუ' and s[i - 1] != s[i] and s[i + 1] != s[i]:
            out.append(s[:i] + s[i] + s[i:]); break
    for i in range(len(s) - 1):
        if s[i].isalpha() and s[i + 1].isalpha() and s[i] != s[i + 1]:
            out.append(s[:i] + s[i + 1] + s[i] + s[i + 2:])
    vid = []
    for x in out:
        if x and x != s and x not in vid:
            vid.append(x)
    return vid


def korijen_u(lema, t):
    lw = bez(CLAN.sub('', lema.strip()))
    lw = max(lw.split(), key=len) if lw.split() else lw
    return len(lw) >= 4 and bool(re.search(r'(?<!\w)' + re.escape(lw[:max(4, len(lw) - 2)]), bez(t)))


def maskiraj(lema, t):
    lw = bez(CLAN.sub('', lema.strip()))
    dij = [x for x in lw.split() if len(x) >= 3] or [lw]
    pref = [x[:max(4, len(x) - 2)] if len(x) >= 4 else x for x in dij]
    def zam(m):
        b = bez(m.group(0))
        return '___' if any(b.startswith(p) for p in pref if len(p) >= 3) else m.group(0)
    novo = re.sub(r'\w+', zam, t)
    novo = re.sub(r'___(\s*___)+', '___', novo)
    if korijen_u(lema, novo) or len([x for x in re.findall(r'\w+', novo)]) < 3 or novo.count('___') > 2:
        return None
    return novo


RUCNO = {}
for _l in ((D / 'rucno.tsv').read_text(encoding='utf-8').splitlines() if (D / 'rucno.tsv').exists() else []):
    _r = _l.split('\t')
    if len(_r) >= 4 and not _l.startswith('#'):
        RUCNO.setdefault(_r[0], []).append(_r[1:])


for _p in sorted((D / 'rucno').glob('ispravak_*.tsv')):           # ispravci pomoćnika (14. 12.): ispravak_<jez>.tsv bez stupca jezika, ispravak_ostaci.tsv s njim
    _j = _p.stem.split('_', 1)[1]
    for _l in _p.read_text(encoding='utf-8').splitlines():
        _r = _l.split('\t')
        if not _j.startswith('ostaci'):
            _r = [_j] + _r
        if len(_r) >= 4 and _r[1] in ('W', 'S', 'F'):
            RUCNO.setdefault(_r[0], []).append(_r[1:])
RUC = {j: {r[1] for r in v} for j, v in RUCNO.items()}


def popravi_prazninu(satz, anz, lema):
    g = re.findall(r'\{([^}]*)\}', satz)
    if len(g) == 1:
        return satz
    if len(g) > 1:
        m = re.search(r'\{[^}]*\}.*\{[^}]*\}', satz)
        spoj = m.group(0).replace('{', '').replace('}', '')
        return satz[:m.start()] + '{' + spoj + '}' + satz[m.end():] if len(spoj.split()) <= 5 else None
    for kand in sorted({anz, lema, CLAN.sub('', anz)}, key=len, reverse=True):
        if kand and len(kand) > 1:
            m = re.search(r'(?<!\w)' + re.escape(kand) + r'(?!\w)', satz, re.I)
            if m:
                return satz[:m.start()] + '{' + m.group(0) + '}' + satz[m.end():]
    rijeci = re.findall(r'\w+', satz)                     # oblik riječi: isti početak (≥ 4 slova) kao lema ili prikaz
    for kand in (lema, CLAN.sub('', anz)):
        kb = bez(kand.split()[0]) if kand.split() else ''
        n = min(len(kb), max(4, len(kb) - 2))
        if n >= 4:
            pog = [x for x in rijeci if bez(x)[:n] == kb[:n]]
            if len(pog) == 1:
                m = re.search(r'(?<!\w)' + re.escape(pog[0]) + r'(?!\w)', satz)
                return satz[:m.start()] + '{' + pog[0] + '}' + satz[m.end():]
    import difflib                                          # zadnje: riječ najsličnija lemi (mutacije, prefiksi: ga, mt, lv)
    kb = bez(CLAN.sub('', lema))
    if len(kb) >= 3 and rijeci:
        naj = max(rijeci, key=lambda x: difflib.SequenceMatcher(None, bez(x), kb).ratio())
        if difflib.SequenceMatcher(None, bez(naj), kb).ratio() >= 0.6:
            m = re.search(r'(?<!\w)' + re.escape(naj) + r'(?!\w)', satz)
            return satz[:m.start()] + '{' + naj + '}' + satz[m.end():]
    return None


def obradi(jez):
    """→ (woerter, saetze, fragen, losi: {kod: [razlozi]})"""
    red = citaj_izlaz(jez)
    losi, stat = {}, Counter()
    def los(k, r):
        losi.setdefault(k, []).append(r)
    woerter = {}
    for k in lern.KODOVI:
        d = red['W'].get(k)
        if not d or len(d) < 4:
            los(k, 'W nema'); continue
        if len(d) >= 6 and '|' not in d[4] and '|' in d[5]:            # stari oblik s oznakom
            d = d[:4] + d[5:]
        anz, lema = (d[2] or d[3]), (d[3] or d[2])
        if (njemacki(jez, anz + ' ' + lema) or bez_pisma(jez, lema)) and k not in RUC.get(jez, set()):
            los(k, 'W njemački/pismo'); continue
        de = lern.W[k]
        krivo = []
        for x in (d[4] if len(d) > 4 else '').split('|'):
            x = x.strip()
            if x and x.lower() not in (lema.lower(), anz.lower()) and x not in krivo and len(x.split()) <= len(lema.split()) + 1 \
                    and bez(x) not in (bez(de['lema']), bez(de['anzeige'])) and not njemacki(jez, x):
                krivo.append(x)
        for x in krivi_pravilom(lema):
            if len(krivo) >= 3:
                break
            if x.lower() != lema.lower() and x not in krivo:
                krivo.append(x); stat['krivi pravilom'] += 1
        nap = d[5] if len(d) > 5 and d[5] and not njemacki(jez, d[5]) else None
        woerter[k] = {'kod': k, 'lema': lema, 'anzeige': anz, 'oblik': None, 'falsch': krivo[:3], 'napomena': nap}
    saetze, fragen = [], []
    for k in lern.KODOVI:
        w = woerter.get(k)
        for s in lern.S.get(k, []):
            d = red['S'].get(s['satz_id'])
            if not w:
                continue
            if not d or len(d) < 4 or ((njemacki(jez, d[2]) or bez_pisma(jez, d[2])) and s['satz_id'] not in RUC.get(jez, set())):
                los(k, 'S nema/njemački'); continue
            satz = popravi_prazninu(d[2], w['anzeige'], w['lema'])
            if not satz:
                los(k, 'S praznina'); continue
            loes = re.search(r'\{([^}]*)\}', satz).group(1).strip()
            if not loes:
                los(k, 'S praznina'); continue
            ab = []
            for x in d[3].split('|'):
                if ':' in x:
                    c, f = (y.strip() for y in x.split(':', 1))
                    if f and c in woerter and (njemacki(jez, f) or bez_pisma(jez, f) or (jez != 'lb' and bez(f) in (bez(lern.W.get(c, {}).get('lema', '#')), bez(lern.W.get(c, {}).get('anzeige', '#'))))) \
                            and bez(woerter[c]['lema']) != bez(lern.W[c]['lema']):
                        f = woerter[c]['lema']; stat['distraktor preveden'] += 1
                    if f and c in lern.B and bez(f) != bez(loes) and not njemacki(jez, f) and not bez_pisma(jez, f) \
                            and (jez == 'lb' or bez(f) not in (bez(lern.W.get(c, {}).get('lema', '#')), bez(lern.W.get(c, {}).get('anzeige', '#')))) \
                            and all(bez(f) != bez(a['form']) for a in ab):
                        ab.append({'form': f, 'kod': c})
            if len(ab) < 3:
                vid = {bez(loes)} | {bez(a['form']) for a in ab}
                vrsta = lern.B[k]['vrsta']
                for z in sorted(woerter, key=lambda z: (z[2:4] != k[2:4], abs(int(z[5:]) - int(k[5:])))):
                    if len(ab) >= 3:
                        break
                    f = woerter[z]['lema']
                    if z != k and lern.B.get(z, {}).get('vrsta') == vrsta and bez(f) not in vid:
                        ab.append({'form': f, 'kod': z}); vid.add(bez(f)); stat['distraktor dopunjen'] += 1
            saetze.append({'satz_id': s['satz_id'], 'kod': k, 'satz': satz, 'loesung': loes, 'ablenker': ab[:3]})
        for f in lern.F.get(k, []):
            d = red['F'].get(f['frage_id'])
            if not w:
                continue
            ruc = f['frage_id'] in RUC.get(jez, set())
            if not d or ((njemacki(jez, d[2]) or bez_pisma(jez, d[2])) and not ruc):
                los(k, 'F nema/njemački'); continue
            if korijen_u(w['lema'], d[2]) and not ruc:
                mt = maskiraj(w['lema'], d[2])                  # Claude 14. 12.: tražena riječ u opisu → ___ (kao u de opisima s prazninom)
                if mt:
                    fragen.append({'frage_id': f['frage_id'], 'text': mt}); stat['opis ___'] += 1; continue
                los(k, 'F sadrži riječ')
                fragen.append({'frage_id': f['frage_id'], 'text': d[2], 'korijen': True}); continue
            fragen.append({'frage_id': f['frage_id'], 'text': d[2]})
    return list(woerter.values()), saetze, fragen, losi, stat


def za_dopunu(jez):
    return sorted(k for k, v in obradi(jez)[3].items() if any(r[0] in 'WS' for r in v))   # F se popravlja posebno (fopisi.py)


def sastavi(jez):
    woerter, saetze, fragen, losi, stat = obradi(jez)
    for n, v in (('woerter', woerter), ('saetze', saetze), ('fragen', fragen)):
        (FIN / f'{jez}_{n}.json').write_text(json.dumps(v, ensure_ascii=False, indent=0), encoding='utf-8')
    c = Counter(r for v in losi.values() for r in v)
    print(f"{jez}: W {len(woerter)}/{len(lern.KODOVI)} - S {len(saetze)}/11602 - F {len(fragen)}/5507 (s korijenom {sum(1 for f in fragen if f.get('korijen'))}) - "
          f"za dopunu {len(losi)} {dict(c)} - {dict(stat)}")
    return len(losi)


def q(s):
    return 'null' if s is None else "'" + s.replace("'", "''") + "'"


def sql(jezici):
    out = Path('C:/B_U_26/wieweit-eu/B_App/supabase/migrations')
    glava = '-- Lernen na nove jezike iz de (Haiku/Sonnet Batch + Claudeova provjera, 14. 12. 2026). Izvor: B_App/_tmp/lernen_svi/sastavi.py – ne uređivati ručno.\n'
    for jez in jezici:
        for f in out.glob(f'20261214287000_lernen_svi_{jez}_*'):
            f.unlink()
        dij = {}
        W_ = json.loads((FIN / f'{jez}_woerter.json').read_text(encoding='utf-8'))
        dij['woerter'] = [("insert into public.lern_woerter (kod, sprache, lema, anzeige, oblik, razina, cestoca, falsch, napomena)\n"
                           "select x.kod, x.sprache, x.lema, x.anzeige, x.oblik, d.razina, d.cestoca, x.falsch, x.napomena from (values\n",
                           f"({q(w['kod'])},'{jez}',{q(w['lema'])},{q(w['anzeige'])},null::text,array[{','.join(q(x) for x in w['falsch'])}]::text[],{q(w['napomena'])})",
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
                p = out / f'20261214287000_lernen_svi_{jez}_{n}_{i:02d}.sql'
                p.write_text(glava + redovi[0][0] + ',\n'.join(r[1] for r in dio) + '\n' + redovi[0][2], encoding='utf-8')
            for r in redovi:
                if vel > 850_000:
                    pisi(); i += 1; dio, vel = [], 0
                dio.append(r); vel += len(r[1].encode('utf-8'))
            if dio:
                pisi()
        print(jez, 'SQL gotov')


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['sql']:
        sql(a[1:] or list(lern.JEZIK))
    else:
        for j in (a or lern.JEZIK):
            if any((D / 'izlaz').glob(f'{j}__*.tsv')):
                sastavi(j)
