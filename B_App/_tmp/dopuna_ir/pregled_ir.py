# Strogi pregled Gemini kandidata IR lige (Haiku Batch, 3 prolaza s razmišljanjem effort low, većina glasova).
# Iznimka dogovorena s Kresimirom 15. 12. 2026 za DACH (95.317 kandidata, procjena ≈ 1,25 $, granica 1,60 $).
# Ulaz: <regija>/spojeno.json (samo novi s oznakom @gemini) + izvoz.json (tekst pitanja i napomena).
#   py -X utf8 pregled_ir.py posalji dach [--da] [--rupe]
#   py -X utf8 pregled_ir.py stanje dach
#   py -X utf8 pregled_ir.py preuzmi dach
#   py -X utf8 pregled_ir.py spoji dach      – pregled/rezultat.json {pitanje: {"ok": [...], "x": [...], "nejasno": [...]}} + sazetak.txt
import json, sys, datetime, re
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
OV = Path(__file__).parent
MODEL, CIJENA = 'claude-haiku-5-5', (0.05, 0.25)
PROLAZA, KOMAD = 3, 250
REG = {'dach': 'Deutschland, Österreich, Schweiz und Liechtenstein (DACH)'}
cmd, reg = sys.argv[1], sys.argv[2]
podrucje = REG[reg]
R = OV / reg
D = R / 'pregled'
D.mkdir(parents=True, exist_ok=True)

SUSTAV = f"""Du prüfst Antworten für ein Quiz in {podrucje}. Spieler tippen frei Antworten zu einer Frage; jede korrekte Antwort zählt.
Die Liste unten wurde von einer KI erzeugt und enthält viele Fehler. Prüfe JEDE Antwort streng:
ok = existiert wirklich (realer Ort, reale Person, Marke, Sache, realer Begriff) UND passt genau zur Frage und zu „Was gilt“.
x  = erfunden oder zweifelhaft (z. B. zusammengesetzte Kunstnamen wie „Ortsname-Höhen“, „…-Inseln“, die es nicht gibt),
     passt nicht zur Frage (falsche Kategorie, z. B. Stadt statt Berg, Firma ohne Bezug zur Frage), verletzt eine Bedingung
     der Frage (Region, Zeitraum, Art), oder ist nur eine Beschreibung bzw. eine Kombination statt eines echten Namens.
Regeln:
- Seltene, aber echte und passende Antworten sind ok – eine lange Liste ist erwünscht.
- Wenn die Frage eine Region nennt (DACH, Nord-/Ostsee …), muss die Antwort dort liegen. Ohne Regionsangabe gelten Begriffe aus Europa und Amerika.
- Im Zweifel x.
Format: eine Zeile pro Antwort, genau «Nummer<TAB>ok» oder «Nummer<TAB>x», in derselben Reihenfolge, ohne weiteren Text."""


def kljuc():
    return (Path.home() / '.anthropic_wieweit_key').read_text(encoding='utf-8-sig').strip()


def kandidati():
    sp = json.loads((R / 'spojeno.json').read_text(encoding='utf-8'))
    iz = {q['question_code']: q for q in json.loads((R / 'izvoz.json').read_text(encoding='utf-8'))}
    out = []
    for k, v in sp.items():
        n = [x[:-1] for x in v['novi'] if x[-1] == '@gemini']
        if n: out.append((k, iz[k], n))
    return out


def zahtjevi():
    req = []
    for k, q, n in kandidati():
        for s in range(0, len(n), KOMAD):
            dio = n[s:s + KOMAD]
            lst = '\n'.join(f'{i + 1}\t{a[0]}' + (f' (auch: {", ".join(a[1:])})' if len(a) > 1 else '') for i, a in enumerate(dio))
            txt = f'Frage: {q["question"]}\nWas gilt: {q.get("note") or "-"}\n\nAntworten:\n{lst}'
            for pr in range(PROLAZA):
                req.append({'custom_id': f'{k.replace(".", "_")}__{s // KOMAD}__{pr}', 'params': {
                    'model': MODEL, 'max_tokens': 32000, 'output_config': {'effort': 'low'}, 'system': SUSTAV,
                    'messages': [{'role': 'user', 'content': txt}]}})
    return req


def stanje_dat():
    p = D / 'stanje.json'
    return json.loads(p.read_text(encoding='utf-8')) if p.exists() else []


def posalji(da):
    req = zahtjevi()
    if '--rupe' in sys.argv:
        req = [r for r in req if not (D / 'izlaz' / f"{r['custom_id']}.txt").exists()
               or (D / 'izlaz' / f"{r['custom_id']}.txt").stat().st_size == 0]
    zn = sum(len(r['params']['system']) + len(r['params']['messages'][0]['content']) for r in req)
    tu = zn / 3.2
    stavki = sum(r['params']['messages'][0]['content'].count('\n') - 3 for r in req)
    ti = stavki * 15
    usd = tu / 1e6 * CIJENA[0] + ti / 1e6 * CIJENA[1]
    print(f'{MODEL}: {len(req)} zahtjeva, ≈ {tu / 1e6:.2f} M ulaz + {ti / 1e6:.2f} M izlaz tokena ≈ {usd:.3f} $ (procjena)')
    if not da:
        print('Nije poslano (bez --da).'); return
    import anthropic
    b = anthropic.Anthropic(api_key=kljuc()).messages.batches.create(requests=req)
    st = stanje_dat()
    st.append({'id': b.id, 'zahtjeva': len(req), 'procjena_usd': round(usd, 3),
               'poslano': datetime.datetime.now().isoformat(timespec='seconds'), 'preuzeto': False})
    (D / 'stanje.json').write_text(json.dumps(st, indent=1), encoding='utf-8')
    print('Poslano:', b.id, b.processing_status)


def stanje():
    import anthropic
    c = anthropic.Anthropic(api_key=kljuc())
    for s in stanje_dat():
        b = c.messages.batches.retrieve(s['id']); rc = b.request_counts
        print(s['id'], b.processing_status, f'ok {rc.succeeded} · u radu {rc.processing} · greška {rc.errored} · isteklo {rc.expired}')


def preuzmi():
    import anthropic
    c = anthropic.Anthropic(api_key=kljuc())
    st = stanje_dat()
    (D / 'izlaz').mkdir(exist_ok=True)
    for s in st:
        if s['preuzeto']: continue
        b = c.messages.batches.retrieve(s['id'])
        if b.processing_status != 'ended':
            print('još nije gotovo:', b.processing_status); continue
        ul = iz = 0; gr = []
        for r in c.messages.batches.results(s['id']):
            if r.result.type != 'succeeded':
                gr.append(f'{r.custom_id}: {r.result.type}'); continue
            m = r.result.message
            ul += m.usage.input_tokens; iz += m.usage.output_tokens
            if m.stop_reason == 'max_tokens': gr.append(f'{r.custom_id}: max_tokens')
            (D / 'izlaz' / f'{r.custom_id}.txt').write_text(''.join(bl.text for bl in m.content if bl.type == 'text'), encoding='utf-8')
        usd = ul / 1e6 * CIJENA[0] + iz / 1e6 * CIJENA[1]
        s.update(preuzeto=True, ulaz=ul, izlaz=iz, usd=round(usd, 4), greske=gr)
        print(f'preuzeto · ulaz {ul:,} · izlaz {iz:,} · {usd:.3f} $', gr[:10])
    (D / 'stanje.json').write_text(json.dumps(st, indent=1), encoding='utf-8')


def spoji():
    rez, uk = {}, {'ok': 0, 'x': 0, 'nejasno': 0}
    lin = []
    for k, q, n in kandidati():
        r = {'ok': [], 'x': [], 'nejasno': []}
        for s in range(0, len(n), KOMAD):
            dio = n[s:s + KOMAD]
            glas = [dict() for _ in dio]
            for pr in range(PROLAZA):
                f = D / 'izlaz' / f'{k.replace(".", "_")}__{s // KOMAD}__{pr}.txt'
                if not f.exists(): continue
                for l in f.read_text(encoding='utf-8').splitlines():
                    m = re.match(r'\s*(\d+)\b.*?\b(ok|x)\s*$', l.strip(), re.I)
                    if m and 1 <= int(m[1]) <= len(dio):
                        glas[int(m[1]) - 1][pr] = m[2].lower()
            for a, g in zip(dio, glas):
                v = list(g.values())
                if v.count('ok') >= 2: r['ok'].append(a)
                elif v.count('x') >= 2: r['x'].append(a)
                else: r['nejasno'].append(a + [f'#{"".join(x[0] for x in v)}'])
        rez[k] = r
        for t in uk: uk[t] += len(r[t])
        lin.append(f"{k}\tok {len(r['ok'])}\tx {len(r['x'])}\t? {len(r['nejasno'])}\t{q['question'][:80]}")
    (D / 'rezultat.json').write_text(json.dumps(rez, ensure_ascii=False, indent=0), encoding='utf-8')
    (D / 'sazetak.txt').write_text('\n'.join(lin), encoding='utf-8')
    print(uk)


{'posalji': lambda: posalji('--da' in sys.argv), 'stanje': stanje, 'preuzmi': preuzmi, 'spoji': spoji}[cmd]()
