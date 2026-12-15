# Lernen – jednostavni opisi riječi, CIJELI PROLAZ (Kresimir 14. 12. 2026 „Da, pokreni“, ~15–20 $): 5.507 opisa × 7 jezika, Sonnet 5.5 Batch,
# svaki jezik piše svoje (ne prijevod). Uputa iz pilota (pilot.py) + jače pravilo „bez tražene riječi“.
#   py -X utf8 cijelo.py posalji [--da] | stanje | preuzmi | provjeri | ponovi [--da] | sql
import json, os, re, sys, datetime, glob
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
D = Path(__file__).resolve().parent
MODEL = 'claude-sonnet-5-5'
CIJENA = (1.0, 5.0)
PAKET = 250
JEZICI = {'de': 'njemački', 'hr': 'hrvatski (ijekavica)', 'en': 'engleski', 'fr': 'francuski', 'it': 'talijanski',
          'sr': 'srpski (latinica, ekavica)', 'bs': 'bosanski (latinica, ijekavica)'}
RAZ = ['A1', 'A2', 'B1', 'B2', None]
OUT = Path('C:/B_U_26/wieweit-eu/B_App/supabase/migrations')
PREFIX = '20261214286000_lernen_opisi_'

UPUTA = """Pišeš opise riječi za učenike jezika – jezik: {jezik} – u igri „WieWeit? – Lernen“. Igrač čita opis i bira točnu riječ između četiri.
Učenik je početnik (A1–B1): opis mora razumjeti netko tko tek uči jezik. Opis pišeš NA TOM JEZIKU.

Pravila za opis:
1. Jednostavna gramatika: jedna kratka glavna rečenica (ciljano 5–10 riječi), prezent. Najviše dvije kratke rečenice ako je jasnije.
   Bez lanaca odnosnih rečenica, bez participskih konstrukcija, bez pasiva ako ide i bez njega.
2. Ne definicija iz rječnika (infinitiv bez subjekta, apstraktne imenice). Piši kako bi učitelj rekao djetetu
   (primjeri na njemačkom/hrvatskom: „Man trinkt es am Morgen.“ / „Pijemo ga ujutro.“ / „Das Gegenteil von groß.“ / „Imamo ga na licu, njime vidimo.“).
3. Riječi: ako je moguće samo iz POPISA (dolje), razina ista ili niža od riječi koja se uči. Gramatičke riječi (članovi, zamjenice,
   pomoćni i modalni glagoli, veznici, prijedlozi, brojevi, negacija) uvijek smiju. Ako ne ide bez jedne teže riječi, smije – ali rijetko.
4. Sve što pomaže učenju je dopušteno: konkretan primjer, suprotnost, tipična situacija, poznato ime.
5. VAŽNO: opis NE smije sadržavati traženu riječ ni ijedan njezin oblik, izvedenicu ili složenicu s istim korijenom
   (Regen → ne „Regenschirm“; večer → ne „večeramo“; Abend → ne „Abendessen“; tanken → ne „Tankstelle“). Prije izlaza provjeri svaki redak.
6. Opis mora jasno voditi na tu riječ, ne na srodnu (npr. Brötchen ≠ Brot, Zahnarzt ≠ Arzt).
7. Glagol opiši radnjom („Das macht man, wenn …“ / „To radiš kad …“). Pridjev primjerom ili suprotnošću.
8. Prirodan jezik, ne prijevod. Rečenica završava točkom (ili upitnikom).

Ulaz po retku: `kod⇥riječ⇥razina⇥vrsta⇥značenje (en)⇥stari opis (previše složen – samo za značenje)`.
Izlaz: za SVAKI kod točno jedan redak `kod⇥novi opis`. ⇥ je TAB. Bez uvoda i komentara.

POPIS riječi po razini (lema):
{popis}"""


def ucitaj(j):
    return json.load(open(D / f'{j}.json', encoding='utf-8'))


def osnova():
    de = ucitaj('de')
    return {w['k']: w['r'] for w in de['w']}, {b['k']: b for b in json.load(open(D / 'begriffe.json', encoding='utf-8'))}


def sustav(j, d, raz):
    po = {r: sorted({x['l'] for x in d['w'] if raz.get(x['k']) == r and x['l']}) for r in RAZ}
    popis = '\n'.join(f'{r or "bez razine"}: ' + ', '.join(po[r]) for r in RAZ)
    return [{'type': 'text', 'text': UPUTA.format(jezik=JEZICI[j], popis=popis), 'cache_control': {'type': 'ephemeral'}}]


def redak(k, w, raz, beg, f):
    b = beg.get(k, {})
    return f'{k}\t{w[k]["l"]}\t{raz.get(k) or "-"}\t{b.get("v", "")}\t{b.get("m", "")}\t{f.get(k, "")}'


def zahtjevi(samo=None, oznaka=''):
    raz, beg = osnova(); req = []
    for j in JEZICI:
        d = ucitaj(j); w = {x['k']: x for x in d['w']}; f = {x['k']: x['t'] for x in d['f']}
        kod = [x['k'] for x in d['f'] if x['k'] in w and (samo is None or (j, x['k']) in samo)]
        if not kod:
            continue
        sy = sustav(j, d, raz)
        for i in range(0, len(kod), PAKET):
            req.append({'custom_id': f'{oznaka}{j}__{i // PAKET + 1:03d}', 'params': {
                'model': MODEL, 'max_tokens': 32000, 'output_config': {'effort': 'medium'}, 'system': sy,
                'messages': [{'role': 'user', 'content': '\n'.join(redak(k, w, raz, beg, f) for k in kod[i:i + PAKET])}]}})
    return req


def kljuc():
    return (Path(os.path.expanduser('~')) / '.anthropic_wieweit_key').read_text(encoding='utf-8-sig').strip()


def stanje_dat():
    p = D / 'batch_stanje.json'
    return json.loads(p.read_text(encoding='utf-8')) if p.exists() else []


def procjena(req):
    ul = sum(len(r['params']['system'][0]['text']) + len(r['params']['messages'][0]['content']) for r in req) / 3
    redova = sum(r['params']['messages'][0]['content'].count('\n') + 1 for r in req)
    iz = redova * 75     # ~25 tokena opisa + razmišljanje (pilot: 7,6 k za 200)
    return ul, iz, ul / 1e6 * CIJENA[0] + iz / 1e6 * CIJENA[1]


def posalji_req(req, a, ime):
    ul, iz, usd = procjena(req)
    print(f'{MODEL}: {len(req)} zahtjeva, ≈ {ul / 1e6:.2f} M ulaz + {iz / 1e6:.2f} M izlaz ≈ {usd:.2f} $ (bez predmemorije)')
    if '--da' not in a:
        print('Nije poslano (bez --da).'); return
    import anthropic
    b = anthropic.Anthropic(api_key=kljuc()).messages.batches.create(requests=req)
    s = stanje_dat(); s.append({'id': b.id, 'ime': ime, 'zahtjeva': len(req), 'procjena_usd': round(usd, 2),
                                'poslano': datetime.datetime.now().isoformat(timespec='seconds'), 'preuzeto': False})
    (D / 'batch_stanje.json').write_text(json.dumps(s, ensure_ascii=False, indent=1), encoding='utf-8')
    print('Poslano:', b.id)


def stanje():
    import anthropic
    c = anthropic.Anthropic(api_key=kljuc())
    for s in stanje_dat():
        b = c.messages.batches.retrieve(s['id']); rc = b.request_counts
        print(s['ime'], s['id'], b.processing_status, f'ok {rc.succeeded} u radu {rc.processing} greška {rc.errored}', '(preuzeto)' if s['preuzeto'] else '')


def preuzmi():
    import anthropic
    c = anthropic.Anthropic(api_key=kljuc()); st = stanje_dat()
    (D / 'izlaz').mkdir(exist_ok=True)
    for s in st:
        if s['preuzeto']:
            continue
        b = c.messages.batches.retrieve(s['id'])
        if b.processing_status != 'ended':
            print(s['ime'], 'još nije gotovo'); continue
        ul = iz = 0; gr = []
        for r in c.messages.batches.results(s['id']):
            if r.result.type != 'succeeded':
                gr.append(f'{r.custom_id}: {r.result.type}'); continue
            m = r.result.message; u = m.usage
            ul += u.input_tokens + (u.cache_read_input_tokens or 0) * 0.1 + (u.cache_creation_input_tokens or 0) * 1.25; iz += u.output_tokens
            if m.stop_reason != 'end_turn':
                gr.append(f'{r.custom_id}: {m.stop_reason}')
            (D / 'izlaz' / f'{r.custom_id}.txt').write_text(''.join(x.text for x in m.content if x.type == 'text'), encoding='utf-8')
        usd = ul / 1e6 * CIJENA[0] + iz / 1e6 * CIJENA[1]
        s.update({'preuzeto': True, 'usd': round(usd, 3), 'greske': gr})
        print(s['ime'], f'preuzeto ≈ {usd:.2f} $', gr or '')
    (D / 'batch_stanje.json').write_text(json.dumps(st, ensure_ascii=False, indent=1), encoding='utf-8')


def korijen(l):
    l = l.lower().strip()
    for pref in ('sich ', 'se ', 'to ', 'le ', 'la ', "l'", 'il ', 'lo ', 'der ', 'die ', 'das '):
        if l.startswith(pref):
            l = l[len(pref):]
    l = l.split()[0] if l.split() else l
    return l[:max(4, len(l) - 3)] if len(l) >= 4 else None


def novi():
    """{(j, kod): opis} – kasniji izlaz (ponovi_*) gazi raniji."""
    r = {}
    for f in sorted(glob.glob(str(D / 'izlaz' / '*.txt')), key=lambda p: ('ponovi' in p, p)):
        ime = Path(f).name.replace('ponovi_', '')
        j = ime.split('__')[0]
        for red in Path(f).read_text(encoding='utf-8').splitlines():
            p = red.replace('⇥', '\t').split('\t')
            if len(p) >= 2 and p[0].strip().startswith('W-') and p[-1].strip():
                r[(j, p[0].strip())] = p[-1].strip()
    return r


def lose():
    n = novi(); out = {}
    for j in JEZICI:
        d = ucitaj(j); w = {x['k']: x['l'] for x in d['w']}
        for x in d['f']:
            k = x['k']; t = n.get((j, k))
            if not t:
                out[(j, k)] = 'nema'; continue
            kr = korijen(w.get(k) or '')
            if kr and kr in t.lower():
                out[(j, k)] = 'korijen'
            elif len(re.findall(r'\w+', t)) > 18:
                out[(j, k)] = 'dugo'
    return out


def provjeri():
    n = novi(); l = lose()
    from collections import Counter
    for j in JEZICI:
        L = [t for (jj, k), t in n.items() if jj == j]
        dul = [len(re.findall(r'\w+', t)) for t in L]
        c = Counter(v for (jj, k), v in l.items() if jj == j)
        print(f'{j}: {len(L)} opisa, prosjek {sum(dul) / max(len(dul), 1):.1f} riječi, loše {dict(c)}')
    return l


def ponovi(a):
    l = lose()
    if not l:
        print('Nema loših.'); return
    posalji_req(zahtjevi(samo=set(l), oznaka='ponovi_'), a, 'ponovi')


def sql():
    n = novi(); l = lose()
    for f in OUT.glob(PREFIX + '*'):
        f.unlink()
    for i, j in enumerate(JEZICI, 1):
        d = ucitaj(j)
        x = [{'id': f['id'], 't': n[(j, f['k'])]} for f in d['f'] if (j, f['k']) in n and l.get((j, f['k'])) != 'korijen']
        s = ('-- Lernen: jednostavni opisi riječi (Sonnet 5.5 Batch + Claudeova provjera), 14. 12. 2026. '
             'Izvor: B_App/_tmp/lernen_jednostavno/cijelo.py – ne uređivati ručno.\n'
             f"update public.lern_fragen_text t set text = x.t, qa = '00', geaendert = now()\n"
             f"  from jsonb_to_recordset($ex${json.dumps(x, ensure_ascii=False)}$ex$::jsonb) as x(id text, t text)\n"
             f"  where t.frage_id = x.id and t.sprache = '{j}';\n")
        (OUT / f'{PREFIX}{i:02d}_{j}.sql').write_text(s, encoding='utf-8')
        print(j, len(x), 'opisa u SQL-u')


if __name__ == '__main__':
    a = sys.argv[1:] or ['posalji']
    {'posalji': lambda: posalji_req(zahtjevi(), a, 'cijelo'), 'stanje': stanje, 'preuzmi': preuzmi,
     'provjeri': provjeri, 'ponovi': lambda: ponovi(a), 'sql': sql}[a[0]]()
