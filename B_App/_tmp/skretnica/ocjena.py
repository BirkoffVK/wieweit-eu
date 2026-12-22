# Sprint 99-03: Haiku Batch ocjena izvornika (GB3, GB, DE, HR) za Skretnicu – odaje li pitanje odgovor i koji su distraktori uvjerljivi sami za sebe.
#   py -X utf8 ocjena.py posalji [--da] | stanje | preuzmi | spoji   (spoji → ocjena/<IZVOR>.json {id: [grund, [uvjerljivi nr]]} + fali.json; posalji --fali)
import json, sys
from pathlib import Path
D = Path(__file__).resolve().parent
sys.path.insert(0, str(D.parent.parent / 'tools' / 'izdanje'))
import zajednicko as z  # noqa: E402
sys.stdout.reconfigure(encoding='utf-8')
P, IZV = 60, ['GB3', 'GB', 'DE', 'HR']
JEZ = {'GB3': 'English', 'GB': 'English', 'DE': 'German', 'HR': 'Croatian'}
UP = '''You rate quiz questions ({JEZIK}) for a true/false game. The player sees the question with ONLY ONE answer and says "true" or "false".
For each question decide two things:
1. GIVEAWAY: does the question itself reveal the correct answer (a word or word stem of the answer is in the question, or the question is
   simply the definition of the word: "liquid dropped into the eye" → eye drops)? A country in a question about its capital is NOT a giveaway.
   Questions marked (!) share a word stem with the answer – look closely, but decide yourself.
2. For every WRONG answer: shown alone, is it believable – could an average player really hesitate? Same kind of thing and a real alternative
   = believable (Napoleon exiled in 1814 to: Corsica). Silly, a different kind of thing or obviously impossible = not (washing powder: flour).
   Judge like a player, not like an expert; when in doubt it is believable.
Output one line per question, nothing else: number<TAB>G or -<TAB>numbers of the believable wrong answers, comma-separated (0 if none).
Example: 17	-	1,3'''


def izv(n):
    return z.citaj(D / 'izvor' / f'{n}.json')


def posalji(a):
    fali = set(z.citaj(D / 'ocjena' / 'fali.json', [])) if '--fali' in a else None
    req = []
    for n in IZV:
        Q, od = izv(n), {x['id'] for x in z.citaj(D / 'izvor' / f'{n}.odaje.json')}
        for i in range(0, len(Q), P):
            red = [(k, q) for k, q in enumerate(Q[i:i + P], i + 1) if not fali or q['id'] in fali]
            if red:
                t = '\n\n'.join(f"{k}. {'(!) ' if q['id'] in od else ''}{q['frage']}\n" + '\n'.join(f"  {o['nr']}{' * correct' if o['r'] else ''} {o['t']}" for o in q['opt'])
                                for k, q in red)
                req.append({'custom_id': f"{n}__{i // P + 1:04d}{'f' if fali else ''}", 'params': {'model': z.MODEL, 'max_tokens': 16000, 'output_config': {'effort': 'low'},
                            'system': UP.replace('{JEZIK}', JEZ[n]), 'messages': [{'role': 'user', 'content': t}]}})
    tu, _, _ = z.procjena(req)
    ti = len(req) * 2800
    z.batch_posalji(D, 'ocjena', req, a, tu, ti, tu / 1e6 * .05 + ti / 1e6 * .25)


def spoji():
    fali = []
    for n in IZV:
        Q, r, od = izv(n), {}, {x['id'] for x in z.citaj(D / 'izvor' / f'{n}.odaje.json')}
        for f in sorted((D / 'izlaz').glob(f'{n}__*.txt')):
            for l in f.read_text(encoding='utf-8').splitlines():
                s = [x.strip() for x in l.split('\t')]
                if len(s) >= 3 and s[0].rstrip('.').isdigit() and s[1] in ('G', '-') and 0 < int(s[0].rstrip('.')) <= len(Q):
                    q = Q[int(s[0].rstrip('.')) - 1]
                    kriv = {o['nr'] for o in q['opt'] if not o['r']}
                    u = sorted({int(x) for x in s[2].replace(' ', '').split(',') if x.isdigit()} & kriv)
                    r[q['id']] = ['odaje' if s[1] == 'G' and q['id'] in od else   # Haiku i skripta; sama definicija nije odavanje
                                   'ok' if u else 'bez_distraktora', u]
        fali += [q['id'] for q in Q if q['id'] not in r]
        z.pisi(D / 'ocjena' / f'{n}.json', r)
        v = list(r.values())
        print(n, len(Q), 'ocijenjeno', len(r), {k: sum(x[0] == k for x in v) for k in ('ok', 'odaje', 'bez_distraktora')},
              'uvjerljivih po pitanju', {k: sum(len(x[1]) == k for x in v) for k in range(4)})
    z.pisi(D / 'ocjena' / 'fali.json', fali); print('fali', len(fali))


def sql():
    """ocjena/ → migrations/: izvornici (po 4.000 pitanja), prijenos po ciljnoj skupini (redom ovisnosti), osvježenje po jeziku."""
    for f in z.MIG.glob('202612221101*_99_04_*.sql'):
        f.unlink()
    n = 0

    def dat(ime, t):
        nonlocal n
        n += 1
        (z.MIG / f'20261222110100_99_04_{n:03d}_{ime}.sql').write_text(f'-- Sprint 99-04: {ime} (B_App/_tmp/skretnica/ocjena.py)\n{t}\n', encoding='utf-8')
    for iz in IZV:
        R = list(z.citaj(D / 'ocjena' / f'{iz}.json').items())
        for i in range(0, len(R), 4000):
            v = ',\n'.join(f"('{k}','{g}','{{{','.join(map(str, u))}}}')" for k, (g, u) in R[i:i + 4000])
            dat(f'ocjena_{iz}', "drop table if exists pg_temp.w;\ncreate temp table w (id text primary key, g text, u smallint[]);\ninsert into w values\n" + v + ";\n"
                "update public.duell_fragen f set weiche_grund = w.g from w where f.id = w.id;\n"
                "update public.duell_optionen o set weiche = (o.nr = any (w.u)) from w where o.frage_id = w.id and not o.richtig;")
    for r in z.upit("select edition e, cilj_zg c, max(red) r from public.weiche_prijenos group by 1, 2 order by 3, 1, 2"):
        dat(f"prijenos_{r['e']}_{r['c']}", f"select public.weiche_prenesi('{r['e']}', '{r['c']}');")
    for r in z.upit("select distinct sprache j from public.zielgruppen g where exists (select 1 from public.duell_fragen f where f.zielgruppe = g.id) order by 1"):
        dat(f"osvjezi_{r['j']}", f"select public.weiche_fragen_auffrischen('{r['j']}');")
    print(n, 'datoteka, najveća', max(f.stat().st_size for f in z.MIG.glob('20261222110100_99_04_*.sql')))


if __name__ == '__main__':
    (D / 'batch').mkdir(exist_ok=True); a = sys.argv[1:]
    {'posalji': lambda: posalji(a), 'stanje': lambda: z.batch_stanje(D), 'preuzmi': lambda: z.batch_preuzmi(D), 'spoji': spoji, 'sql': sql}[a[0]]()
