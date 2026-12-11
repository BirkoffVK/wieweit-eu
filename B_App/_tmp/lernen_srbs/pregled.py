# Spaja izlaze Haikua (batch + agenti) u konačne podatke sr/bs i radi automatske ispravke.
#   py -X utf8 pregled.py            → final/<jez>_{woerter,saetze,fragen}.json + provjera/<jez>_pregled.tsv
# Ručni ispravci: ispravci.tsv (vrsta  id  polje  vrijednost) – primjenjuju se zadnji.
import importlib.util, json, re, collections
from pathlib import Path

D = Path(__file__).parent
s = importlib.util.spec_from_file_location('l', D / 'lern.py'); L = importlib.util.module_from_spec(s); s.loader.exec_module(L)

VRSTE = {'prilog', 'predlog', 'prijedlog', 'imenica', 'glagol', 'pridjev', 'pridev', 'veznik', 'zamjenica', 'zamenica', 'broj', 'čestica', 'uzvik', 'izraz', 'fraza'}
OBLICI = {'m', 'z', 's', 'svrs', 'nesvrs', 'dvovidni'}
KOMENTAR = re.compile(r"(I can|I'm |I am |I won|I will|Note[: ]|Below is|\(Output|\*\(|This is a|Given the).*$", re.S)
CIR = dict(zip('абвгдђежзијклмнопрстћуфхцчшАБВГДЂЕЖЗИЈКЛМНОПРСТЋУФХЦЧШ', 'abvgdđežzijklmnoprstćufhcčšABVGDĐEŽZIJKLMNOPRSTĆUFHCČŠ'))
CIR.update({'і': 'i', 'І': 'I', 'ї': 'i', 'љ': 'lj', 'њ': 'nj', 'џ': 'dž', 'Љ': 'Lj', 'Њ': 'Nj', 'Џ': 'Dž'})
JAT = json.loads((D / 'jat_sr.json').read_text(encoding='utf-8'))
RIJEC = re.compile(r'[A-Za-zČĆĐŠŽčćđšž]+')


def lat(t):
    return ''.join(CIR.get(c, c) for c in t) if t else t


def jat(t):
    def z(m):
        w = m.group(0); r = JAT.get(w.lower())
        if not r:
            return w
        return r.capitalize() if w[0].isupper() else r
    return RIJEC.sub(z, t) if t else t


STEM_SR = json.loads((D / 'jat_sr_stem.json').read_text(encoding='utf-8'))


def stem(t, parovi):
    for a, b in parovi:
        def z(m, b=b):
            w = m.group(0)
            return b.capitalize() if w[0].isupper() else b
        t = re.sub(r'(?<![A-Za-zČĆĐŠŽčćđšž])' + re.escape(a), z, t, flags=re.I)
    return t


HRZ = json.loads((D / 'hr_zamjene.json').read_text(encoding='utf-8'))


def hrz(t, parovi):
    for a, b in parovi:
        def z(m, b=b):
            w = m.group(0)
            return b.capitalize() if w[0].isupper() else b
        t = re.sub(r'(?<![A-Za-zČĆĐŠŽčćđšž])' + a, z, t, flags=re.I)
    return t


def popravi(t, jez):
    if not t:
        return t
    t = lat(t)
    if jez == 'sr':
        t = stem(jat(t), STEM_SR)
    return hrz(t, HRZ[jez] + HRZ['zajedno'])


HR_SRC_S = {r['satz_id']: r for rows in L.S.values() for r in rows}
HR_SRC_F = {r['frage_id']: r for rows in L.F.values() for r in rows}


def cist(t):
    return KOMENTAR.sub('', (t or '')).strip()


def krivi(anzeige, lema, ponuda):
    """3 različita kriva zapisa, nijedan jednak točnom; dopuni pravilima ako fali."""
    tocno = {anzeige.lower(), lema.lower()}
    out = []
    for x in ponuda:
        x = x.strip()
        if x and len(x) >= max(2, len(anzeige) // 2) and x.lower() not in tocno and x not in out:
            out.append(x)
    rijec = anzeige
    zamj = [('č', 'ć'), ('ć', 'č'), ('đ', 'dj'), ('ž', 'z'), ('š', 's'), ('lj', 'l'), ('nj', 'n'), ('ije', 'je'), ('je', 'e'), ('e', 'ie')]
    kand = [rijec.replace(a, b, 1) for a, b in zamj if a in rijec]
    for i in range(len(rijec) - 1, 0, -1):                       # udvoji suglasnik
        if rijec[i].isalpha() and rijec[i] not in 'aeiou':
            kand.append(rijec[:i] + rijec[i] + rijec[i:]); break
    if len(rijec) > 3:
        kand.append(rijec[:1] + rijec[2] + rijec[1] + rijec[3:])  # zamjena susjednih slova
        kand.append(rijec[:-1])                                    # bez zadnjeg slova
    zvuk = {'p': 'b', 'b': 'p', 't': 'd', 'd': 't', 'k': 'g', 'g': 'k', 's': 'z', 'z': 's', 'f': 'v', 'v': 'f'}
    kand += [rijec + rijec[-1], rijec[0] + rijec]
    for i, ch in enumerate(rijec):
        if ch in zvuk:
            kand.append(rijec[:i] + zvuk[ch] + rijec[i + 1:])
    for x in kand:
        if len(out) >= 3:
            break
        if x.lower() not in tocno and x not in out:
            out.append(x)
    return out[:3]


def obradi(jez):
    red = L.citaj_izlaz(jez)
    nal = []
    def n(i, vrsta, txt):
        nal.append(f'{i}\t{vrsta}\t{txt}')

    woerter, wmap = [], {}
    for k in L.KODOVI:
        hr = L.W[k]
        d = [cist(lat(x)) for x in red['W'][k]]
        if len(d) > 3 and (d[2].lower() in VRSTE or d[2].lower() == L.B[k]['vrsta']) and d[2].lower() != hr['anzeige'].lower():
            d = d[:2] + d[3:]                      # Haiku je umetnuo vrstu riječi kao polje
        anzeige, lema = popravi(d[2], jez), popravi(d[3] if len(d) > 3 and d[3] else d[2], jez)
        rest = d[4:]
        oblik = next((x for x in rest[:2] if x in OBLICI), None)
        i_f = next((i for i, x in enumerate(rest) if '|' in x), None)
        if i_f is not None:
            ponuda = lat(rest[i_f]).split('|')
            nap = rest[i_f + 1] if len(rest) > i_f + 1 else ''
        else:                                    # krivi zapisi razdvojeni TAB-om (bez oblika ili s njim)
            r2 = [x for x in rest if x not in OBLICI]
            ponuda = [x for x in r2[:3] if x]
            nap = r2[3] if len(r2) > 3 else ''
        if oblik is None and hr['oblik'] is not None:
            oblik = hr['oblik']
        f = krivi(anzeige, lema, ponuda)
        if f != [x.strip() for x in ponuda][:3]:
            n(k, 'W krivi ispravljeno', f"{'|'.join(ponuda)} → {'|'.join(f)}")
        if not hr['napomena']:
            nap = ''
        elif not nap:
            n(k, 'W napomena fali', hr['napomena'])
        nap = popravi(nap, jez)
        w = {'kod': k, 'lema': lema, 'anzeige': anzeige, 'oblik': oblik, 'razina': hr['razina'], 'cestoca': hr['cestoca'],
             'falsch': f, 'napomena': nap or None}
        woerter.append(w); wmap[k] = w

    saetze = []
    for k in L.KODOVI:
        for src in L.S.get(k, []):
            sid = src['satz_id']
            d = [cist(lat(x)) for x in red['S'][sid]]
            satz = popravi(d[2], jez)
            gaps = re.findall(r'\{([^}]*)\}', satz)
            if len(gaps) != 1:
                n(sid, 'S praznina', satz)
            loes = gaps[0].strip() if gaps else ''
            ab = []
            for x in (d[3] if len(d) > 3 else '').split('|'):
                if ':' in x:
                    kk, form = x.split(':', 1)
                    kk, form = kk.strip(), popravi(form.strip(), jez)
                    if form and form.lower() != loes.lower() and kk in L.B:
                        ab.append({'form': form, 'kod': kk})
            if len(ab) != 3:                                           # zamjena iz izvora (osnovni oblik u ciljnom jeziku)
                n(sid, 'S distraktori', d[3] if len(d) > 3 else '')
                ab = ab[:3]
                for a in src['ablenker']:
                    if len(ab) >= 3:
                        break
                    if a['kod'] in wmap and all(a['kod'] != b['kod'] for b in ab):
                        ab.append({'form': wmap[a['kod']]['anzeige'], 'kod': a['kod']})
            saetze.append({'satz_id': sid, 'kod': k, 'satz': satz, 'loesung': loes, 'ablenker': ab})

    fragen = []
    for k in L.KODOVI:
        for src in L.F.get(k, []):
            fid = src['frage_id']
            t = popravi(cist(red['F'][fid][2]), jez)
            if not t:
                n(fid, 'F prazno', red['F'][fid][2][:80])
            fragen.append({'frage_id': fid, 'text': t})

    # ručni ispravci
    isp = D / 'ispravci.tsv'
    if isp.exists():
        idx = {('W', w['kod']): w for w in woerter} | {('S', x['satz_id']): x for x in saetze} | {('F', x['frage_id']): x for x in fragen}
        for l in isp.read_text(encoding='utf-8').splitlines():
            p = l.split('\t')
            if len(p) < 5 or p[0] != jez:
                continue
            o = idx.get((p[1], p[2]))
            if o is None:
                n(p[2], 'ISPRAVAK nepoznat', l); continue
            v = p[4]
            if p[3] == 'abl':
                st, nv = v.split('=>')
                hit = [a for a in o['ablenker'] if a['form'] == st]
                if not hit:
                    n(p[2], 'ISPRAVAK abl nije nađen', l)
                for a in hit:
                    a['form'] = nv
                continue
            if p[3] == 'falsch':
                v = v.split('|')
            o[p[3]] = v
            if p[3] == 'satz':
                g = re.findall(r'\{([^}]*)\}', v)
                if g:
                    o['loesung'] = g[0].strip()

    (D / 'final').mkdir(exist_ok=True)
    for ime, data in (('woerter', woerter), ('saetze', saetze), ('fragen', fragen)):
        (D / 'final' / f'{jez}_{ime}.json').write_text(json.dumps(data, ensure_ascii=False, indent=0), encoding='utf-8')
    (D / 'provjera' / f'{jez}_pregled.tsv').write_text('\n'.join(nal) + '\n', encoding='utf-8')
    print(jez, 'W', len(woerter), 'S', len(saetze), 'F', len(fragen), dict(collections.Counter(x.split('\t')[1] for x in nal)))


if __name__ == '__main__':
    for j in ('sr', 'bs'):
        obradi(j)
