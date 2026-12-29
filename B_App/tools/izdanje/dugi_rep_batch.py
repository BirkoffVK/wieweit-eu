# Dugi rep nacionalnih lista preko Haiku Batcha: tri nezavisna prolaza po pitanju (različit kut), spajanje, zatim čišćenje (content/izdanja/ed_04/nac/batch_cisti.py).
#   py -X utf8 tools/izdanje/dugi_rep_batch.py 04 posalji US CA AU MX [--da]
#   Interrail: … 03 posalji US-NE ANDI --ir --pod dopuna [--da]
#   py -X utf8 tools/izdanje/dugi_rep_batch.py 04 preuzmi US CA AU MX      → dugi_rep/izlaz/<id>.txt, zatim `izdanje.py … dugi-rep-spoji`
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent)); sys.stdout.reconfigure(encoding='utf-8')
from zajednicko import MODEL, batch_posalji, batch_preuzmi, citaj, igra_cfg, mapa, norm, procjena  # noqa: E402
from izdanje import opseg  # noqa: E402
KUT = {'a': 'Go through the topic systematically: every region, period, type and sub-kind in turn.',
       'b': 'Think of what ordinary people of different ages, jobs and regions would shout out – also everyday, funny and old-fashioned answers.',
       'c': 'Think of the answers most players would miss: correct, real, but rarely mentioned.'}
KUT2 = {'d': 'Go letter by letter from A to L: for each letter write every missing correct answer that starts with it.',
        'e': 'Go letter by letter from M to Z: for each letter write every missing correct answer that starts with it.',
        'f': 'First split the topic silently into 10-20 sub-kinds, regions or periods, then write the missing answers for each of them. Output only the answer lines.'}   # --krug 2: povrh rezultata prvog kruga
S = """You extend the answer lists of the quiz "WieWeit?" – for {OPSEG}
The player types one answer; a rarer CORRECT answer earns more kilometres. A wrong or invented answer on the list harms the game.
You get one question, its limits and the answers already on the list. Write further answers in {JEZIK} that are missing.
{KUT}
- Only real things you are sure about, inside the limits. If unsure, leave it out. People, places and titles must really belong to the category.
- The name is the short form a player types: no state, country, year or explanation after a comma or in brackets.
- No answer that is already on the list, also not under another name, in the plural or with an extra adjective.
- Short usual names as people say them, never sentences. No fixed number: go on while you surely know one more, then stop. An empty answer is fine.
Output only lines, nothing else: name|alias|alias|familiarity   (familiarity 1-5, always last: 5 = everybody says it, 1 = rare; aliases are optional and mean exactly the same thing)"""


IR = '--ir' in sys.argv; POD = sys.argv[sys.argv.index('--pod') + 1] if '--pod' in sys.argv else ''     # 28. 12. 2026: --ir US-NE …, --pod dopuna
RAZ = 'ir' if IR else 'nac'


def posalji(ed, z, args):
    c = igra_cfg(RAZ, z); d = mapa(ed, c) / POD; req = []
    k2 = '--krug' in args and args[args.index('--krug') + 1] == '2'
    for q in citaj(d / 'kandidati' / 'pregledano.json'):
        if '--samo' in args and not q['id'].startswith(args[args.index('--samo') + 1]): continue      # npr. --samo D = samo dopuna
        t = f"Question: {q['frage']}\nLimits: {q['grenzen']}\nAlready on the list: " + '; '.join(x['name'] for x in q['antworten'])
        f = d / 'dugi_rep' / 'izlaz' / f"{q['id']}.txt"
        if k2 and f.exists(): t += '; ' + '; '.join(r.split('|')[0] for r in f.read_text(encoding='utf-8').splitlines() if r)
        for k, v in (KUT2 if k2 else KUT).items():
            req.append({'custom_id': f"r{k}__{q['id']}", 'params': {'model': MODEL, 'max_tokens': 24000, 'output_config': {'effort': 'high' if k2 else 'medium'},
                        'system': S.replace('{OPSEG}', opseg(c)).replace('{JEZIK}', c['jezik_naziv']).replace('{KUT}', v), 'messages': [{'role': 'user', 'content': t}]}})
    tu, ti, usd = procjena(req, izlaz_po_zahtjevu=6000 if k2 else 1000); batch_posalji(d, f"dugi_rep{'2' if k2 else ''}_{RAZ}-{z}", req, args, tu, ti, usd, izlaz='dugi_rep/batch_izlaz'); return usd


def preuzmi(ed, z):
    d = mapa(ed, igra_cfg(RAZ, z)) / POD; batch_preuzmi(d); (d / 'dugi_rep' / 'izlaz').mkdir(parents=True, exist_ok=True); sve = vise = 0
    for q in citaj(d / 'kandidati' / 'pregledano.json'):
        N = {}
        for k in {**KUT, **KUT2}:
            f = d / 'dugi_rep' / 'batch_izlaz' / f"r{k}__{q['id']}.txt"
            for r in (f.read_text(encoding='utf-8').splitlines() if f.exists() else []):
                s = [x.strip() for x in r.strip().lstrip('-* ').split('|')]
                if len(s) < 2 or not s[0] or not re.fullmatch(r'[1-5]', s[-1]) or len(s[0]) > 60: continue
                if ', ' in s[0] and norm(s[0].split(', ')[0]) in {norm(y) for y in s[1:-1]}: s = [s[0].split(', ')[0]] + [y for y in s[1:-1] if norm(y) != norm(s[0].split(', ')[0])] + [s[0], s[-1]]      # „Broward County, Florida“ → kratki oblik naprijed
                x = N.setdefault(norm(s[0]), {'ime': s[0], 'al': [], 'b': [], 'k': set()}); x['al'] += [y for y in s[1:-1] if y and y not in x['al'] and y != x['ime']]; x['b'].append(int(s[-1])); x['k'].add(k)
        red = sorted(N.values(), key=lambda x: (-len(x['k']), -sum(x['b']) / len(x['b'])))
        (d / 'dugi_rep' / 'izlaz' / f"{q['id']}.txt").write_text('\n'.join('|'.join([x['ime']] + x['al'][:3] + [str(round(sum(x['b']) / len(x['b'])))]) for x in red) + '\n', encoding='utf-8')
        sve += len(red); vise += sum(len(x['k']) > 1 for x in red)
    print(z, 'novih', sve, 'u više prolaza', vise)


ed, akc = sys.argv[1:3]; Z = [x for x in sys.argv[3:] if x.isupper() and (IR and len(x) > 1 or len(x) == 2)]
if akc == 'posalji': print('ukupno procjena $', round(sum(posalji(ed, z, sys.argv) for z in Z), 2))
else: [preuzmi(ed, z) for z in Z]
