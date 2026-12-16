# Spajanje dopune IR lige: Gemini (odgovori/gemini/*, JSON po pitanju) + Claude (odgovori/claude/<šifra>.txt, „naziv|alias|…“)
# prema postojećim odgovorima (izvoz.json). Izlaz <regija>/spojeno.json:
#   {pitanje: {"novi": [[naziv, alias…]], "aliasi": {postojeća_šifra: [alias…]}}}
# - kandidat koji se po bilo kojem obliku podudara s postojećim odgovorom → njegovi novi oblici postaju aliasi tog odgovora
# - inače novi odgovor; oblik koji je već zauzet (postojeći ili raniji novi) otpada; prvi izvor ima prednost (Gemini pa Claude)
# - aliasi kraći od 3 znaka otpadaju (osim kemijskih simbola u 22.01.x)
# Pokretanje: py -X utf8 spoji_ir.py apen [--popis gemini|claude]
import json, sys, glob, re, unicodedata
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
reg = Path(__file__).parent / sys.argv[1]
popis = sys.argv[sys.argv.index('--popis') + 1] if '--popis' in sys.argv else None


CLAN = {'dach': r'^(der|die|das|den|dem|des|ein|eine)\s+'}.get(reg.name, r"^(il|lo|la|i|gli|le|l')\s*")


def norm(s):
    s = s.lower().replace('ß', 'ss')
    s = unicodedata.normalize('NFKD', s); s = ''.join(c for c in s if not unicodedata.combining(c))
    s = re.sub(CLAN, '', s); return re.sub(r'[^a-z0-9+#]+', ' ', s).strip()


def gemini():
    out = {}
    dec = json.JSONDecoder()
    for f in sorted(glob.glob(str(reg / 'odgovori/gemini/*'))):
        t = Path(f).read_text(encoding='utf-8'); i = 0
        while True:
            i = t.find('{', i)
            if i < 0: break
            try:
                o, j = dec.raw_decode(t, i)
            except ValueError:
                i += 1; continue
            if isinstance(o, dict) and 'question_code' in o and 'answers' in o:
                out.setdefault(o['question_code'], []).extend([a] if isinstance(a, str) else a for a in o['answers'])
            i = j
    return out


def claude():
    return {Path(f).stem: [l.split('|') for l in Path(f).read_text(encoding='utf-8').splitlines() if l.strip()]
            for f in sorted(glob.glob(str(reg / 'odgovori/claude/[0-9]*.txt')))}


iz = {q['question_code']: q for q in json.load(open(reg / 'izvoz.json', encoding='utf-8'))}
izvori = [('gemini', gemini()), ('claude', claude())]
rez, stat = {}, {'gemini': 0, 'claude': 0, 'aliasi': 0}
for k, q in iz.items():
    zauz = {}
    for a in q['answers']:
        for x in [a['name']] + (a.get('aliases') or []):
            zauz.setdefault(norm(x), a['code'])
    novi, aliasi = [], {}
    for ime, d in izvori:
        for kand in d.get(k, []):
            kand = [x.strip() for x in kand if x and x.strip()]
            if not kand: continue
            hit = next((zauz[norm(x)] for x in kand if norm(x) in zauz), None)
            kratko = 1 if k.startswith('22.01') else 3
            if hit is not None:
                if isinstance(hit, str):   # postojeći odgovor → novi aliasi
                    for x in kand:
                        n = norm(x)
                        if n and n not in zauz and len(n.replace(' ', '')) >= kratko:
                            zauz[n] = hit; aliasi.setdefault(hit, []).append(x); stat['aliasi'] += 1
                continue
            idx = len(novi); oblici = []
            for x in kand:
                n = norm(x)
                if not n or n in zauz or (oblici and len(n.replace(' ', '')) < kratko): continue
                zauz[n] = idx; oblici.append(x)
            if oblici:
                novi.append(oblici + [f'@{ime}']); stat[ime] += 1
    rez[k] = {'novi': novi, 'aliasi': aliasi}
    if popis:
        sel = [n for n in novi if n[-1] == '@' + popis]
        if sel: print(f"{k} [{len(sel)}] {q['question'][:70]}\n   " + ' · '.join(n[0] for n in sel))
(reg / 'spojeno.json').write_text(json.dumps(rez, ensure_ascii=False, indent=0), encoding='utf-8')
if not popis: print(stat, 'pitanja s novima:', sum(1 for v in rez.values() if v['novi']))
