# 17. 12. 2026 (Kresimir): postojeći opisi kolodvora → luksemburški (lb). Ništa novo: prijevod postojećeg teksta (izvor de, bez de → en).
# Isti tekst = jedan prijevod, upis za svaki (karta, ort) bez lb retka. Pozdrav (gruss) ostaje izvoran.
#   py -X utf8 lb.py izvoz | posalji [--da] | stanje | preuzmi | sql
import json, sys, subprocess, datetime, re
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
OV = Path(__file__).parent
WEB = OV.parent.parent / 'web'
MIG = OV.parent.parent / 'supabase' / 'migrations'
MODEL, CIJENA = 'claude-haiku-5-5', (0.05, 0.25)
KOMAD = 40
(OV / 'izlaz').mkdir(exist_ok=True)


def upit(sql):
    f = OV / '_q.sql'; f.write_text(sql, encoding='utf-8')
    r = subprocess.run(['npx', 'supabase', 'db', 'query', '--remote', '--read-only', '--output-format', 'json', '-f', str(f).replace(chr(92), '/')],
                       capture_output=True, text=True, encoding='utf-8', shell=True, cwd=WEB)
    t = r.stdout
    return json.loads(t[t.index('{'):])['rows']


def kljuc():
    return (Path.home() / '.anthropic_wieweit_key').read_text(encoding='utf-8-sig').strip()


def izvoz():
    red = upit("""select d.karta, d.ort, coalesce(s.sprache, '') izv, coalesce(s.text, '') t, coalesce(s.gruss, '') g, coalesce(s.name, '') n
      from (select karta, ort from netz_texte group by 1, 2 having bool_and(sprache <> 'lb')) d
      left join lateral (select x.sprache, x.text, x.gruss, x.name from netz_texte x where x.karta = d.karta and x.ort = d.ort
        and x.sprache in ('de', 'en') and coalesce(x.text, '') <> '' order by (x.sprache = 'de') desc limit 1) s on true""")
    teksti, mjesta, bez = {}, [], 0
    for r in red:
        if not r['t']: bez += 1; continue
        k = (r['izv'], r['t'])
        if k not in teksti: teksti[k] = {'i': len(teksti) + 1, 'izv': r['izv'], 'naziv': r['n'] or r['ort'], 'text': r['t']}
        mjesta.append({'karta': r['karta'], 'ort': r['ort'], 'i': teksti[k]['i'], 'gruss': r['g']})
    (OV / 'ulaz.json').write_text(json.dumps({'teksti': list(teksti.values()), 'mjesta': mjesta}, ensure_ascii=False), encoding='utf-8')
    print(len(red), 'mjesta bez lb ·', len(mjesta), 's tekstom ·', bez, 'bez izvornog teksta ·', len(teksti), 'različitih tekstova')


SUSTAV = """You translate short station descriptions of a European train quiz game into Luxembourgish (Lëtzebuergesch, current official spelling).
The texts already exist in German (de) or English (en); translate them faithfully: same content, sentence by sentence, nothing added, nothing left out.
Natural, short, like a tourist sentence. Place, people, dish and event names: the usual Luxembourgish form if one exists (Lëtzebuerg, Esch-Uelzecht,
Bréissel, Paräis, Wien), otherwise the original name. Never leave German or English words except names. No line breaks or tabs inside a translation.
Input: one line per text, «ID<TAB>source language<TAB>station<TAB>text». Output (only this): one line per ID, «ID<TAB>Luxembourgish translation»,
every ID exactly once, same order."""


def posalji():
    d = json.loads((OV / 'ulaz.json').read_text(encoding='utf-8'))['teksti']
    gotovo = ima() if '--fali' in sys.argv else {}
    d = [x for x in d if x['i'] not in gotovo]
    req = []
    for k in range(0, len(d), KOMAD):
        dio = d[k:k + KOMAD]
        txt = '\n'.join(f"{x['i']}\t{x['izv']}\t{x['naziv']}\t{x['text'].replace(chr(9), ' ').replace(chr(10), ' ')}" for x in dio)
        cid = f"lb__{'f' + datetime.datetime.now().strftime('%H%M%S') if '--fali' in sys.argv else ''}{k // KOMAD + 1:03d}"
        req.append({'custom_id': cid, 'params': {'model': MODEL, 'max_tokens': 32000, 'output_config': {'effort': 'low'},
                    'system': SUSTAV, 'messages': [{'role': 'user', 'content': txt}]}})
    zn = sum(len(r['params']['system']) + len(r['params']['messages'][0]['content']) for r in req)
    tu = zn / 3.2; ti = sum(len(x['text']) for x in d) / 3.0 * 2.2
    usd = tu / 1e6 * CIJENA[0] + ti / 1e6 * CIJENA[1]
    print(f'{MODEL}: {len(req)} zahtjeva, {len(d)} tekstova, ≈ {tu / 1e6:.2f} M ulaz + {ti / 1e6:.2f} M izlaz ≈ {usd:.3f} $')
    if '--da' not in sys.argv:
        print('Nije poslano (bez --da).'); return
    import anthropic
    b = anthropic.Anthropic(api_key=kljuc()).messages.batches.create(requests=req)
    st = stanje_dat(); st.append({'id': b.id, 'zahtjeva': len(req), 'procjena_usd': round(usd, 3), 'poslano': datetime.datetime.now().isoformat(timespec='seconds'), 'preuzeto': False})
    (OV / 'stanje.json').write_text(json.dumps(st, indent=1), encoding='utf-8')
    print('Poslano:', b.id)


def stanje_dat():
    p = OV / 'stanje.json'
    return json.loads(p.read_text(encoding='utf-8')) if p.exists() else []


def stanje():
    import anthropic
    c = anthropic.Anthropic(api_key=kljuc())
    for s in stanje_dat():
        b = c.messages.batches.retrieve(s['id'])
        rc = b.request_counts
        print(s['id'], b.processing_status, f'ok {rc.succeeded} · u radu {rc.processing} · greška {rc.errored} · isteklo {rc.expired}')


def preuzmi():
    import anthropic
    c = anthropic.Anthropic(api_key=kljuc())
    st = stanje_dat()
    for s in st:
        if s['preuzeto']: continue
        b = c.messages.batches.retrieve(s['id'])
        if b.processing_status != 'ended': print(s['id'], 'još radi'); continue
        ul = iz = 0; gr = []
        for r in c.messages.batches.results(s['id']):
            if r.result.type != 'succeeded': gr.append(f'{r.custom_id}: {r.result.type}'); continue
            m = r.result.message
            ul += m.usage.input_tokens; iz += m.usage.output_tokens
            if m.stop_reason == 'max_tokens': gr.append(f'{r.custom_id}: max_tokens')
            (OV / 'izlaz' / f'{r.custom_id}.txt').write_text(''.join(x.text for x in m.content if x.type == 'text'), encoding='utf-8')
        usd = ul / 1e6 * CIJENA[0] + iz / 1e6 * CIJENA[1]
        s.update(preuzeto=True, ulaz=ul, izlaz=iz, usd=round(usd, 4), greske=gr)
        print(f'preuzeto · ulaz {ul:,} · izlaz {iz:,} · {usd:.3f} $', gr)
    (OV / 'stanje.json').write_text(json.dumps(st, indent=1), encoding='utf-8')


def ima():
    out = {}
    for f in sorted((OV / 'izlaz').glob('lb__*.txt')):
        for red in f.read_text(encoding='utf-8').splitlines():
            s = red.split('\t')
            if len(s) >= 2 and re.fullmatch(r'\d+', s[0].strip()) and s[-1].strip():
                out[int(s[0].strip())] = s[-1].strip()   # i oblik «ID, kolodvor, tekst»; zadnje pojavljivanje pobjeđuje
    isp = OV / 'ispravci.tsv'
    if isp.exists():
        for red in isp.read_text(encoding='utf-8').splitlines():
            s = red.split('\t')
            if len(s) >= 2: out[int(s[0])] = s[1].strip()
    return out


def provjera():
    d = json.loads((OV / 'ulaz.json').read_text(encoding='utf-8'))['teksti']
    tr = ima()
    fali = [x['i'] for x in d if x['i'] not in tr]
    isto = [x['i'] for x in d if tr.get(x['i'], '').strip() == x['text'].strip()]
    kratko = [x['i'] for x in d if x['i'] in tr and len(tr[x['i']]) < 0.5 * len(x['text'])]
    de = [x['i'] for x in d if x['i'] in tr and re.search(r'\b(und|die|das|ist|wird|sich|nicht|eine|einen|auch|the|and|is|of)\b', tr[x['i']])]
    print('tekstova', len(d), '· prevedeno', len(tr), '· fali', len(fali), '· isto kao izvor', len(isto), '· prekratko', len(kratko), '· de/en riječi', len(de))
    for n, l in (('fali', fali), ('isto', isto), ('kratko', kratko), ('de_en', de)):
        if l: print(n, l[:40])


def sql():
    d = json.loads((OV / 'ulaz.json').read_text(encoding='utf-8'))
    tr = ima()
    rows = [{'k': m['karta'], 'o': m['ort'], 'g': m['gruss'], 't': tr[m['i']]} for m in d['mjesta'] if m['i'] in tr]
    for f in MIG.glob('20261217130000_kolodvori_lb_*.sql'): f.unlink()
    for n, i in enumerate(range(0, len(rows), 1500), 1):
        data = json.dumps(rows[i:i + 1500], ensure_ascii=False).replace("'", "''")
        p = MIG / f'20261217130000_kolodvori_lb_{n:02d}.sql'
        p.write_text("-- Opisi kolodvora na luksemburški (prijevod postojećih tekstova, Haiku Batch + provjera Claude). Generira _tmp/kolodvori_lb/lb.py\nbegin;\n"
                     "insert into public.netz_texte (karta, ort, sprache, gruss, text, qa)\n"
                     f"select x.k, x.o, 'lb', x.g, x.t, 'ki' from jsonb_to_recordset('{data}'::jsonb) as x(k text, o text, g text, t text)\n"
                     "on conflict (karta, ort, sprache) do nothing;\ncommit;\n", encoding='utf-8')
        print(p.name, p.stat().st_size // 1024, 'KB')
    print('redaka', len(rows))


{'izvoz': izvoz, 'posalji': posalji, 'stanje': stanje, 'preuzmi': preuzmi, 'provjera': provjera, 'sql': sql}[sys.argv[1]]()
