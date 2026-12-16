# Linearna procjena poznatosti odgovora IR lige (Haiku Batch, 3 prolaza, medijan). Dogovor Kresimir 15. 12. 2026 (opcija B: svi odgovori lige).
# Haiku za svaki odgovor procjenjuje: koliko od 100 odraslih u regiji bi dalo taj odgovor (0–100, ispod 1 u koracima 0,1).
# pv_monat = round(400 + 1000 × postotak)  → 0 % = 400 … 100 % = 100.400 (linearno; stari stupnjevi 1–5 ≈ 0 / 1,6 / 7,6 / 30 / 100 %).
#   py -X utf8 poznatost.py izvoz apen          – iz baze: <regija>/poznatost/ulaz.json (pitanja + aktivni odgovori, jezik izvora)
#   py -X utf8 poznatost.py posalji apen [--da]  – procjena troška; s --da šalje batch
#   py -X utf8 poznatost.py stanje apen
#   py -X utf8 poznatost.py preuzmi apen         – izlaz/<custom_id>.txt + stvarni trošak
#   py -X utf8 poznatost.py spoji apen           – rezultat.json (medijan) + pregled.txt (rupe, odstupanja, vrh/dno)
#   py -X utf8 poznatost.py sql apen             – supabase/migrations/…_ir_<regija>_poznatost_NN.sql (it + chi)
import json, sys, subprocess, datetime, statistics, re
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
OV = Path(__file__).parent
WEB = OV.parent.parent / 'web'
MIG = OV.parent.parent / 'supabase' / 'migrations'
MODEL, CIJENA = 'claude-haiku-5-5', (0.05, 0.25)
PROLAZA, KOMAD = 3, 250
REG = {'apen': ('it-APEN', 'it', ['it', 'chi'], 'Italia, San Marino, Città del Vaticano, Malta e Canton Ticino'),
       'dach': ('de-DACH', 'de', ['de', 'at', 'chd'], 'Deutschland, Österreich, der Schweiz und Liechtenstein'),
       'exyu': ('hr-EXYU', 'hr', ['hr'], 'Hrvatskoj, Srbiji, Bosni i Hercegovini, Sloveniji, Crnoj Gori, Sjevernoj Makedoniji i na Kosovu')}   # sr/bs/sl/mk/sq: pv s hr u prijevod_ir.py sql   # chf/chi: pv s de u prijevod_ir.py sql
cmd, reg = sys.argv[1], sys.argv[2]
zg, jez, jezici, podrucje = REG[reg]
D = OV / reg / 'poznatost'
D.mkdir(parents=True, exist_ok=True)


def upit(sql):
    r = subprocess.run(['npx', 'supabase', 'db', 'query', '--remote', '--read-only', '--output-format', 'json', sql],
                       capture_output=True, text=True, encoding='utf-8', shell=True, cwd=WEB)
    t = r.stdout
    return json.loads(t[t.index('{'):])['rows']


def kljuc():
    return (Path.home() / '.anthropic_wieweit_key').read_text(encoding='utf-8-sig').strip()


def izvoz():
    pit = upit("select t.code, t.frage, t.grenzen from katalog_fragen_text t join katalog_fragen f on f.zielgruppe=t.zielgruppe "
               f"and f.edition=t.edition and f.code=t.code where t.zielgruppe='{zg}' and t.edition='02' and t.sprache='{jez}' "
               f"and f.razina like 'ir:%' order by t.code")
    odg = upit("select a.frage_code f, a.code c, t.name n, t.pv_monat pv from katalog_antworten a join katalog_antworten_text t "
               f"on t.zielgruppe=a.zielgruppe and t.edition=a.edition and t.code=a.code and t.sprache='{jez}' "
               f"where a.zielgruppe='{zg}' and a.edition='02' and a.aktiv order by a.code")
    po = {}
    for o in odg:
        po.setdefault(o['f'], []).append({'c': o['c'], 'n': o['n'], 'pv': o['pv']})
    out = [{'code': p['code'], 'frage': p['frage'], 'grenzen': p['grenzen'], 'odg': po.get(p['code'], [])} for p in pit]
    (D / 'ulaz.json').write_text(json.dumps(out, ensure_ascii=False), encoding='utf-8')
    print(len(out), 'pitanja,', sum(len(p['odg']) for p in out), 'odgovora')


SUSTAV = f"""Sei un esperto di cultura popolare e conoscenze comuni in {podrucje}.
Per un quiz: alla domanda indicata, 100 adulti della regione scrivono liberamente tutte le risposte che vengono loro in mente (qualche minuto di tempo).
Per OGNI risposta della lista stima la percentuale di queste 100 persone che la scriverebbe.
- Scala da 0 a 100. Risposte ovvie e famosissime: 50–95. Note a molti: 10–50. Note a pochi: 1–10. Da esperti o rarissime: sotto 1, in passi di 0,1 (0,1 – 0,9). Mai negativo.
- Valuta ogni risposta da sola (più persone possono scrivere più risposte; la somma NON deve essere 100).
- Pensa alla gente comune, non agli esperti. Una risposta corretta ma sconosciuta riceve un valore basso, non viene esclusa.
Formato: una riga per risposta, esattamente «numero<TAB>percentuale», nello stesso ordine, senza altro testo. Usa il punto come separatore decimale."""
SUSTAV_DE = f"""Du kennst Alltagswissen und Populärkultur in {podrucje} sehr gut.
Für ein Quiz: Zur angegebenen Frage schreiben 100 Erwachsene aus der Region frei alle Antworten auf, die ihnen einfallen (einige Minuten Zeit).
Schätze für JEDE Antwort der Liste, wie viel Prozent dieser 100 Personen sie aufschreiben würden.
- Skala 0 bis 100. Naheliegende, sehr bekannte Antworten: 50–95. Vielen bekannt: 10–50. Wenigen bekannt: 1–10. Nur für Fachleute oder sehr selten: unter 1, in Schritten von 0,1 (0,1 – 0,9). Nie negativ.
- Bewerte jede Antwort für sich (eine Person kann mehrere Antworten schreiben; die Summe muss NICHT 100 sein).
- Denke an normale Leute, nicht an Fachleute. Eine richtige, aber unbekannte Antwort bekommt einen niedrigen Wert und wird nicht ausgeschlossen.
Format: eine Zeile pro Antwort, genau «Nummer<TAB>Prozent», in derselben Reihenfolge, ohne weiteren Text. Punkt als Dezimaltrennzeichen."""
SUSTAV_HR = f"""Odlično poznaješ svakodnevno znanje i popularnu kulturu u {podrucje}.
Za kviz: na zadano pitanje 100 odraslih iz regije slobodno napiše sve odgovore koji im padnu na pamet (nekoliko minuta).
Za SVAKI odgovor s popisa procijeni koliki bi postotak tih 100 ljudi napisao baš njega.
- Ljestvica 0 do 100. Očiti, vrlo poznati odgovori: 50–95. Poznati mnogima: 10–50. Poznati malobrojnima: 1–10. Samo za stručnjake ili vrlo rijetko: ispod 1, u koracima od 0,1 (0,1 – 0,9). Nikad negativno.
- Svaki odgovor procijeni zasebno (jedna osoba može napisati više odgovora; zbroj NE mora biti 100).
- Misli na obične ljude iz cijele regije (svih sedam zemalja), ne na stručnjake. Točan, ali nepoznat odgovor dobiva nisku vrijednost i ne izbacuje se.
Oblik: jedan redak po odgovoru, točno «broj<TAB>postotak», istim redom, bez drugog teksta. Točka kao decimalni znak."""




def zahtjevi():
    req = []
    for p in json.loads((D / 'ulaz.json').read_text(encoding='utf-8')):
        o = p['odg']
        for k in range(0, len(o), KOMAD):
            dio = o[k:k + KOMAD]
            lst = '\n'.join(f'{i + 1}\t{a["n"]}' for i, a in enumerate(dio))
            if jez == 'hr':
                dio_txt = f' (dio {k // KOMAD + 1}: cijeli popis ima {len(o)} odgovora)' if len(o) > KOMAD else ''
                txt = f'Pitanje: {p["frage"]}\nŠto vrijedi: {p["grenzen"]}\n\nOdgovori{dio_txt}:\n{lst}'
            elif jez == 'de':
                dio_txt = f' (Teil {k // KOMAD + 1}: die ganze Liste hat {len(o)} Antworten)' if len(o) > KOMAD else ''
                txt = f'Frage: {p["frage"]}\nWas gilt: {p["grenzen"]}\n\nAntworten{dio_txt}:\n{lst}'
            else:
                dio_txt = f' (parte {k // KOMAD + 1}: la lista completa ha {len(o)} risposte)' if len(o) > KOMAD else ''
                txt = f'Domanda: {p["frage"]}\nCosa vale: {p["grenzen"]}\n\nRisposte{dio_txt}:\n{lst}'
            for pr in range(PROLAZA):
                req.append({'custom_id': f'{p["code"].replace(".", "_")}__{k // KOMAD}__{pr}', 'params': {
                    'model': MODEL, 'max_tokens': 8 * len(dio) + 300, 'thinking': {'type': 'disabled'}, 'system': {'de': SUSTAV_DE, 'hr': SUSTAV_HR}.get(jez, SUSTAV),
                    'messages': [{'role': 'user', 'content': txt}]}})
    return req


def stanje_dat():
    p = D / 'stanje.json'
    return json.loads(p.read_text(encoding='utf-8')) if p.exists() else []


def posalji(da):
    req = zahtjevi()
    if '--rupe' in sys.argv:   # samo prazni ili prekinuti izlazi
        los = {g.split(':')[0] for s in stanje_dat() for g in s.get('greske', [])}
        req = [r for r in req if r['custom_id'] in los or not (D / 'izlaz' / f"{r['custom_id']}.txt").exists()
               or (D / 'izlaz' / f"{r['custom_id']}.txt").stat().st_size == 0]
    zn = sum(len(r['params']['system']) + len(r['params']['messages'][0]['content']) for r in req)
    tu = zn / 3.2
    ti = sum(r['params']['max_tokens'] - 300 for r in req) * 0.8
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
    rez, pregled, rupe = {}, [], []
    for p in json.loads((D / 'ulaz.json').read_text(encoding='utf-8')):
        o = p['odg']
        for k in range(0, len(o), KOMAD):
            dio = o[k:k + KOMAD]
            vr = [[] for _ in dio]
            for pr in range(PROLAZA):
                f = D / 'izlaz' / f'{p["code"].replace(".", "_")}__{k // KOMAD}__{pr}.txt'
                if not f.exists(): continue
                redovi = f.read_text(encoding='utf-8').splitlines()
                pogodaka = 0
                for l in redovi:
                    m = re.match(r'\s*(\d+)\b.*?[\s|:;]([\d]+(?:[.,]\d+)?)\s*%?\s*$', l)
                    if not m: continue
                    i = int(m.group(1)) - 1
                    if 0 <= i < len(dio):
                        vr[i].append(min(100.0, float(m.group(2).replace(',', '.')))); pogodaka += 1
                if pogodaka == 0:   # Haiku napisao «postotak<TAB>naziv» ili samo «postotak» bez broja (EXYU 15. 12.)
                    obrnuto = [re.match(r'\s*(\d+(?:[.,]\d+)?)\s*%?\s*(?:\t(.*))?$', l) for l in redovi]
                    obrnuto = [m for m in obrnuto if m]
                    po_imenu = {a['n'].strip().lower(): i for i, a in enumerate(dio)}
                    s_imenom = [m for m in obrnuto if m.group(2) and m.group(2).strip().lower() in po_imenu]
                    if obrnuto and len(s_imenom) >= len(obrnuto) / 2:
                        for m in s_imenom: vr[po_imenu[m.group(2).strip().lower()]].append(min(100.0, float(m.group(1).replace(',', '.'))))
                    elif len(obrnuto) == len(dio):
                        for i, m in enumerate(obrnuto): vr[i].append(min(100.0, float(m.group(1).replace(',', '.'))))
            for a, v in zip(dio, vr):
                if not v:
                    rupe.append(f'{p["code"]} {a["n"]}'); continue
                med = statistics.median(v)
                rez[a['c']] = {'p': med, 'v': v, 'n': a['n'], 'f': p['code'], 'staro': a['pv']}
                if len(v) > 1 and max(v) - min(v) >= 25:
                    pregled.append(f'ODSTUPANJE {p["code"]} {a["n"]}: {v}')
    (D / 'rezultat.json').write_text(json.dumps(rez, ensure_ascii=False), encoding='utf-8')
    sv = sorted(rez.values(), key=lambda r: -r['p'])
    t = [f'odgovora s procjenom {len(rez)} · rupe {len(rupe)} · velika odstupanja {len(pregled)}', '', '# RUPE'] + rupe
    t += ['', '# ODSTUPANJA'] + pregled + ['', '# VRH 150'] + [f'{r["p"]:5.1f} {r["f"]} {r["n"]}' for r in sv[:150]]
    raspon = [(0, .5), (.5, 1), (1, 5), (5, 20), (20, 50), (50, 101)]
    t += ['', '# RASPODJELA'] + [f'{a}–{b}: {sum(a <= r["p"] < b for r in sv)}' for a, b in raspon]
    (D / 'pregled.txt').write_text('\n'.join(t), encoding='utf-8')
    print(t[0]); print('\n'.join(t[-6:]))


def sql():
    rez = json.loads((D / 'rezultat.json').read_text(encoding='utf-8'))
    pr = (D / 'ispravci.json')
    isp = json.loads(pr.read_text(encoding='utf-8')) if pr.exists() else {}
    sv = {c: r['p'] for c, r in rez.items()}; sv.update(isp)
    red = [{'c': c, 'pv': round(400 + 1000 * p)} for c, p in sv.items()]
    pref = f'20261215140000_ir_{reg}_poznatost'
    for f in MIG.glob(pref + '_*.sql'): f.unlink()
    for i in range(0, len(red), 6000):
        data = json.dumps(red[i:i + 6000])
        s = ''.join(f"update public.katalog_antworten_text t set pv_monat = x.pv, pv_quelle = 'schaetzung', "
                    f"pv_hinweis = 'Haiku linearna procjena 0–100 %, medijan {PROLAZA}, 2026-12-15', geaendert = now()\n"
                    f"from jsonb_to_recordset('{data}'::jsonb) as x(c text, pv int)\n"
                    f"where t.edition = '02' and t.zielgruppe = '{zg}' and t.sprache = '{j}' and t.code = x.c;\n" for j in jezici)
        p = MIG / f'{pref}_{i // 6000 + 1:02d}.sql'
        p.write_text(f'-- IR {zg}: linearna poznatost (Haiku, medijan {PROLAZA}). Generira _tmp/dopuna_ir/poznatost.py\nbegin;\n{s}commit;\n',
                     encoding='utf-8')
        print(p.name, p.stat().st_size // 1024, 'KB')


{'izvoz': izvoz, 'posalji': lambda: posalji('--da' in sys.argv), 'stanje': stanje, 'preuzmi': preuzmi, 'spoji': spoji, 'sql': sql}[cmd]()
