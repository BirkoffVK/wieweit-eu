"""Objašnjenja koja pripadaju zamijenjenom odgovoru ili su napomena pisca → pregled/objasnjenja_3.txt. py -X utf8 tools/izdanje/duel_krivo_obj.py"""
import collections, json, re, sys
from pathlib import Path
B = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(B / 'tools/izdanje')); import duel
d = B / 'content/izdanja/ed_04/duel/ko'
G = json.loads((d / 'gotovo_en-GB.json').read_text(encoding='utf-8'))
H = collections.defaultdict(list)
for m in ('izlaz', 'izlaz_popravak'):
    for f in sorted((d / m).glob('*.txt')):
        for q in duel.parsiraj(f.read_text(encoding='utf-8')):
            H[q['c']] += [(o['t'], o['e']) for o in q.get('o', [])]
for f in (d / 'izlaz_distraktori').glob('*.txt'):
    for l in f.read_text(encoding='utf-8').splitlines():
        s = l.split('\t')
        if len(s) >= 4: H[s[0]].append((re.sub(r'^\d\s*-?\s*|^-\s*', '', s[1]).strip(), ''))
n = lambda t: re.sub(r'[^a-zà-ž0-9 ]', '', t.lower()).strip()
ima = lambda t, e: len(n(t)) > 3 and re.search(r'\b' + re.escape(n(t).rstrip('s')), n(e))
META = re.compile(r'^weak\s*:|hmm|\bclue\b|\b(is|than|of) the answer\b|\bthe answer\b|choice\.$|bit tricky|what is asked|asked (for|about|describes)|does not fit|a player would|described? here', re.I)
R = {}
for q in G:
    T = [o['t'] for o in q['o']]; stari = {t for t, _ in H[q['c']]} - set(T)
    for o in q['o']:
        r = ''
        if META.search(o['e']): r = 'napomena'
        elif not ima(o['t'], o['e']):
            if any(ima(t, o['e']) and not ima(t, q['q']) and not any(ima(t, x) for x in T) for t in stari): r = 'spominje stari odgovor'
            elif any(ima(t, o['e']) and re.match(r'(the |an? )?' + re.escape(n(t).rstrip('s')), n(o['e'])) for t in T if t != o['t']): r = 'o drugom odgovoru'
            else:
                vl = [t for t, e in H[q['c']] if e and n(e) == n(o['e'])]
                if vl and n(vl[0]) != n(o['t']) and vl[0] in stari and o['t'] not in vl[:1] and len(set(vl)) > 1 and n(vl[0])[:5] != n(o['t'])[:5]: r = 'prvo stajalo uz ' + vl[0]
        if r: R[q['c'], o['t']] = (q['q'], next(x['t'] for x in q['o'] if x['r']), o['e'], r)
R['18.05.30_042', 'Pepe Reina'] = (next(q['q'] for q in G if q['c'] == '18.05.30_042'), 'Jerzy Dudek', 'Joined Liverpool only in summer 2005, after the final.', 'kriva činjenica')
(d / 'pregled/objasnjenja_3.txt').write_text('\n'.join('\t'.join((c, q, tr, t, e)) for (c, t), (q, tr, e, r) in R.items()), encoding='utf-8')
print(len(R), collections.Counter(r[3][:16] for r in R.values()).most_common(6))
for (c, t), r in list(R.items())[::max(1, len(R) // 45)]: print(c, '|', r[0][:60], '|', t, '|', r[2][:95], '|', r[3])
