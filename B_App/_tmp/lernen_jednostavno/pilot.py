# Lernen – jednostavni opisi riječi, PILOT 100 riječi de + hr (Kresimir 14. 12. 2026: „4. može“; Claude bira Sonnet).
# Opis = tekst pitanja u lern_fragen_text („koja je ovo riječ?“). Cilj: jednostavna gramatika, riječi iz popisa 5.000 iste ili niže razine.
#   py -X utf8 pilot.py posalji [--da] | stanje | preuzmi | mjeri
import json, os, re, sys, random, datetime
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
D = Path(__file__).resolve().parent
MODEL = 'claude-sonnet-5-5'
CIJENA = (1.0, 5.0)          # Sonnet 5.5 Batch
JEZICI = {'de': 'njemački', 'hr': 'hrvatski'}
RAZ = ['A1', 'A2', 'B1', 'B2', None]

UPUTA = """Pišeš opise riječi za učenike jezika ({jezik}) u igri „WieWeit? – Lernen“. Igrač čita opis i bira točnu riječ između četiri.
Učenik je početnik (A1–B1): opis mora razumjeti netko tko tek uči jezik.

Pravila za opis:
1. Jednostavna gramatika: jedna kratka glavna rečenica (ciljano 5–10 riječi), prezent. Najviše dvije kratke rečenice ako je jasnije.
   Bez lanaca odnosnih rečenica, bez participskih konstrukcija, bez pasiva ako ide i bez njega.
2. Ne definicija iz rječnika (infinitiv bez subjekta, apstraktne imenice). Piši kako bi učitelj rekao djetetu:
   „Man trinkt es am Morgen.“ / „Pijemo ga ujutro.“ / „Das Gegenteil von groß.“ / „Imamo ga na licu, njime vidimo.“
3. Riječi: ako je moguće samo iz POPISA (dolje), razina ista ili niža od riječi koja se uči. Gramatičke riječi (članovi, zamjenice,
   pomoćni i modalni glagoli, veznici, prijedlozi, brojevi, ne/nicht) uvijek smiju. Ako ne ide bez jedne teže riječi, smije – ali rijetko.
4. Sve što pomaže učenju je dopušteno: konkretan primjer, suprotnost („Gegenteil von …“, „suprotno od …“), tipična situacija, poznato ime.
5. Opis NE smije sadržavati traženu riječ ni njezin korijen (ni složenicu s njom).
6. Opis mora jasno voditi na tu riječ, ne na srodnu (npr. Brötchen ≠ Brot, Zahnarzt ≠ Arzt).
7. Glagol opiši radnjom: „Das macht man, wenn …“ / „To radiš kad …“. Pridjev primjerom ili suprotnošću.
8. Prirodan {jezik}, ne prijevod. Interpunkcija: rečenica završava točkom.

Ulaz po retku: `kod⇥riječ⇥razina⇥vrsta⇥značenje (en)⇥stari opis (previše složen – samo za značenje)`.
Izlaz: za SVAKI kod točno jedan redak `kod⇥novi opis`. ⇥ je TAB. Bez uvoda i komentara.

POPIS riječi po razini (lema):
{popis}"""


def ucitaj(j):
    return json.load(open(D / f'{j}.json', encoding='utf-8'))


def izbor():
    p = D / 'pilot_kodovi.json'
    if p.exists():
        return json.loads(p.read_text(encoding='utf-8'))
    de = ucitaj('de'); raz = {w['k']: w['r'] for w in de['w']}
    beg = {b['k']: b for b in json.load(open(D / 'begriffe.json', encoding='utf-8'))}
    s_opisom = {f['k'] for f in de['f']}
    random.seed(14)
    kod = []
    for r, n in (('A1', 35), ('A2', 30), ('B1', 25), ('B2', 5), (None, 5)):
        L = sorted(k for k in s_opisom if raz.get(k) == r and k in beg)
        kod += random.sample(L, n)
    obavezno = []  # primjeri iz razgovora (de lema)
    lem = {w['l']: w['k'] for w in de['w']}
    for l in ['Wind', 'Meerschweinchen', 'aufstehen', 'feiern', 'Traube', 'echt', 'Zahnarzt', 'Brötchen', 'Polizist', 'toliko']:
        if l in lem and lem[l] not in kod:
            obavezno.append(lem[l])
    kod = obavezno + kod[:100 - len(obavezno)]
    p.write_text(json.dumps(kod, ensure_ascii=False), encoding='utf-8')
    return kod


def zahtjevi():
    kod = izbor()
    beg = {b['k']: b for b in json.load(open(D / 'begriffe.json', encoding='utf-8'))}
    req = []
    for j, ime in JEZICI.items():
        d = ucitaj(j)
        w = {x['k']: x for x in d['w']}; f = {x['k']: x['t'] for x in d['f']}
        po = {r: sorted({x['l'] for x in d['w'] if x['r'] == r and x['l']}) for r in RAZ}
        popis = '\n'.join(f'{r or "bez razine"}: ' + ', '.join(po[r]) for r in RAZ)
        redovi = [f'{k}\t{w[k]["l"]}\t{w[k]["r"] or "-"}\t{beg[k]["v"]}\t{beg[k]["m"]}\t{f.get(k, "")}' for k in kod if k in w]
        req.append({'custom_id': f'pilot_{j}', 'params': {
            'model': MODEL, 'max_tokens': 32000, 'output_config': {'effort': 'medium'},
            'system': [{'type': 'text', 'text': UPUTA.format(jezik=ime, popis=popis), 'cache_control': {'type': 'ephemeral'}}],
            'messages': [{'role': 'user', 'content': '\n'.join(redovi)}]}})
    return req


def kljuc():
    return (Path(os.path.expanduser('~')) / '.anthropic_wieweit_key').read_text(encoding='utf-8-sig').strip()


def st():
    p = D / 'pilot_batch.json'
    return json.loads(p.read_text(encoding='utf-8')) if p.exists() else {}


def posalji(a):
    req = zahtjevi()
    zn = sum(len(r['params']['system'][0]['text']) + len(r['params']['messages'][0]['content']) for r in req)
    tu, ti = zn / 3, 2 * 100 * 30 * 4
    usd = tu / 1e6 * CIJENA[0] + ti / 1e6 * CIJENA[1]
    print(f'{MODEL}: {len(req)} zahtjeva × 100 riječi, ≈ {tu/1e3:.0f} k ulaz + {ti/1e3:.0f} k izlaz tokena ≈ {usd:.2f} $')
    if '--da' not in a:
        return
    import anthropic
    b = anthropic.Anthropic(api_key=kljuc()).messages.batches.create(requests=req)
    (D / 'pilot_batch.json').write_text(json.dumps({'id': b.id, 'poslano': datetime.datetime.now().isoformat(timespec='seconds')}), encoding='utf-8')
    print('Poslano:', b.id)


def preuzmi():
    import anthropic
    c = anthropic.Anthropic(api_key=kljuc()); s = st()
    b = c.messages.batches.retrieve(s['id'])
    if b.processing_status != 'ended':
        print('još nije gotovo:', b.processing_status, b.request_counts); return
    ul = iz = 0
    for r in c.messages.batches.results(s['id']):
        if r.result.type != 'succeeded':
            print(r.custom_id, r.result.type); continue
        m = r.result.message; u = m.usage
        ul += u.input_tokens + (u.cache_read_input_tokens or 0) + (u.cache_creation_input_tokens or 0); iz += u.output_tokens
        (D / f'{r.custom_id}.txt').write_text(''.join(x.text for x in m.content if x.type == 'text'), encoding='utf-8')
        print(r.custom_id, m.stop_reason)
    print(f'ulaz {ul:,} izlaz {iz:,} ≈ {ul/1e6*CIJENA[0] + iz/1e6*CIJENA[1]:.3f} $')


def mjeri():
    kod = izbor()
    for j in JEZICI:
        d = ucitaj(j); w = {x['k']: x for x in d['w']}; f = {x['k']: x['t'] for x in d['f']}
        rang = {r: i for i, r in enumerate(RAZ)}
        lex = {}
        for x in d['w']:
            for t in re.findall(r'\w+', (x['l'] or '').lower()):
                lex.setdefault(t[:5], rang[x['r']])
        novo = {}
        for red in (D / f'pilot_{j}.txt').read_text(encoding='utf-8').splitlines():
            if '\t' in red:
                p = red.split("\t"); novo[p[0].strip()] = p[-1].strip()
        izvan_s = izvan_n = n_s = n_n = 0; dul_s = dul_n = 0
        out = []
        for k in kod:
            if k not in w: continue
            s, n = f.get(k, ''), novo.get(k, '')
            ts, tn = re.findall(r'[^\W\d_]+', s.lower()), re.findall(r'[^\W\d_]+', n.lower())
            iz_s = [t for t in ts if len(t) > 3 and t[:5] not in lex]; iz_n = [t for t in tn if len(t) > 3 and t[:5] not in lex]
            izvan_s += len(iz_s); izvan_n += len(iz_n); n_s += len(ts); n_n += len(tn); dul_s += len(ts); dul_n += len(tn)
            out.append(f'{w[k]["l"]} ({w[k]["r"] or "-"})\n  staro: {s}\n  novo:  {n}' + (f'   [izvan: {", ".join(iz_n)}]' if iz_n else ''))
        (D / f'pilot_{j}_usporedba.txt').write_text('\n'.join(out), encoding='utf-8')
        print(f'{j}: {len(novo)} novih; prosjek riječi {dul_s/len(out):.1f} → {dul_n/len(out):.1f}; '
              f'izvan popisa (riječi >3 slova) {izvan_s/n_s:.0%} → {izvan_n/max(n_n,1):.0%}')


if __name__ == '__main__':
    a = sys.argv[1:] or ['posalji']
    {'posalji': lambda: posalji(a), 'preuzmi': preuzmi, 'mjeri': mjeri}[a[0]]()
