# Sprint 97-02: zajednički dijelovi alata izdanja (putanje, baza, igra, Batch).
# Samo stdlib; paket `anthropic` treba tek za slanje i preuzimanje Batcha.
# Ključ API-ja: %USERPROFILE%\.anthropic_wieweit_key (nikad se ne ispisuje).
import datetime
import json
import math
import os
import re
import subprocess
import sys
import tempfile
import unicodedata
from pathlib import Path

ALAT = Path(__file__).resolve().parent
B_APP = ALAT.parent.parent
WEB = B_APP / 'web'                       # odavde se zove `npx supabase` (povezani projekt)
MIG = B_APP / 'supabase' / 'migrations'
IZDANJA = B_APP / 'content' / 'izdanja'
REGISTAR = IZDANJA / 'registar'
UPUTE = ALAT / 'upute'

MODEL = 'claude-haiku-5-5'
CIJENA = (0.05, 0.25)                     # $/M tokena ulaz / izlaz, Haiku 5.5 u Batchu (−50 %), kao dosadašnji alati
BEREICHE = ['geografie', 'natur', 'essen', 'sport', 'kultur', 'wissenschaft', 'alltag', 'offen']
PO_PODRUCJU = 21                          # O3: 20 dana + 1 rezerva po području = 168 pitanja po igri
UDIO = (5, 2, 1)                          # leicht : mittel : schwer unutar područja (= dnevni paket 5 + 2 + 1)


# ---------------------------------------------------------------- baza (samo čitanje; upis ide kroz SQL datoteke)

def upit(sql):
    """Jedan SELECT prema bazi (read-only). SQL ide kroz datoteku – bez problema s navodnicima u ljusci."""
    with tempfile.NamedTemporaryFile('w', suffix='.sql', delete=False, encoding='utf-8') as f:
        f.write(sql)
        ime = f.name
    try:
        r = subprocess.run(['npx', 'supabase', 'db', 'query', '--remote', '--read-only', '--output-format', 'json', '-f', ime],
                           capture_output=True, text=True, encoding='utf-8', shell=True, cwd=WEB)
    finally:
        os.unlink(ime)
    t = r.stdout
    if '{' not in t:
        sys.exit(f'Greška upita:\n{r.stderr[-2000:]}\n{t[-2000:]}')
    return json.loads(t[t.index('{'):]).get('rows', [])


def lit(s):
    return "'" + str(s).replace("'", "''") + "'"


# 27. 12. 2026: nacionalne igre izvan Europe – naziv zemlje i opseg za upite (opće pravilo spominje „American player“, a naziv izvora nije naziv zemlje)
NAC_IZVAN_EUROPE = {
    'US': ('the United States', 'the national game of the United States. Questions are about the USA only – things Americans everywhere in the country know (all regions, not one state or city). '
           'Local topics are welcome; a British, German or Mexican player would NOT give the same answers. Never use a question that would work just as well in any other country.'),
    'CA': ('Canada', 'the national game of Canada. Questions are about Canada only – things Canadians from coast to coast know, in English Canada AND in Québec (all provinces and territories, not one city). '
           'Local topics are welcome; an American, British or French player would NOT give the same answers. The questions are later translated into Canadian French, so no wordplay and nothing that only works in English.'),
    'AU': ('Australia', 'the national game of Australia. Questions are about Australia only – things Australians in every state and territory know (not one state or city). '
           'Local topics are welcome; a British, American or German player would NOT give the same answers. Never use a question that would work just as well in any other country.'),
    'MX': ('Mexico', 'the national game of Mexico. Questions are about Mexico only – things Mexicans in every state of the country know (not one state or city). '
           'Local topics are welcome; a Spanish, Argentine or American player would NOT give the same answers. Use the everyday Spanish of Mexico, never that of Spain. Every question starts with "Nombra".'),
    # 27. 12. 2026 (navečer): ostatak Latinske Amerike bez Brazila i Novi Zeland
    'AR': ('Argentina', 'the national game of Argentina. Questions are about Argentina only – things Argentines in every province of the country know (not one province or city). '
           'Local topics are welcome; a Spanish, Mexican or Chilean player would NOT give the same answers. Use the everyday Spanish of Argentina, never that of Spain. Every question starts with "Nombra".'),
    'CL': ('Chile', 'the national game of Chile. Questions are about Chile only – things Chileans in every region of the country know (not one region or city). '
           'Local topics are welcome; a Spanish, Argentine or Peruvian player would NOT give the same answers. Use the everyday Spanish of Chile, never that of Spain. Every question starts with "Nombra".'),
    'CO': ('Colombia', 'the national game of Colombia. Questions are about Colombia only – things Colombians in every department of the country know (not one department or city). '
           'Local topics are welcome; a Spanish, Mexican or Venezuelan player would NOT give the same answers. Use the everyday Spanish of Colombia, never that of Spain. Every question starts with "Nombra".'),
    'PE': ('Peru', 'the national game of Peru. Questions are about Peru only – things Peruvians in every region of the country know (not one region or city). '
           'Local topics are welcome; a Spanish, Chilean or Colombian player would NOT give the same answers. Use the everyday Spanish of Peru, never that of Spain. Every question starts with "Nombra".'),
    'VE': ('Venezuela', 'the national game of Venezuela. Questions are about Venezuela only – things Venezuelans in every state of the country know (not one state or city). '
           'Local topics are welcome; a Spanish, Colombian or Mexican player would NOT give the same answers. Use the everyday Spanish of Venezuela, never that of Spain. Every question starts with "Nombra".'),
    'BO': ('Bolivia', 'the national game of Bolivia. Questions are about Bolivia only – things Bolivians in every department of the country know (not one department or city). '
           'Local topics are welcome; a Spanish, Peruvian or Argentine player would NOT give the same answers. Use the everyday Spanish of Bolivia, never that of Spain. Every question starts with "Nombra".'),
    'EC': ('Ecuador', 'the national game of Ecuador. Questions are about Ecuador only – things Ecuadorians in every province of the country know (not one province or city). '
           'Local topics are welcome; a Spanish, Colombian or Peruvian player would NOT give the same answers. Use the everyday Spanish of Ecuador, never that of Spain. Every question starts with "Nombra".'),
    'PY': ('Paraguay', 'the national game of Paraguay. Questions are about Paraguay only – things Paraguayans in every department of the country know (not one department or city). '
           'Local topics are welcome; a Spanish, Argentine or Brazilian player would NOT give the same answers. Use the everyday Spanish of Paraguay, never that of Spain. Every question starts with "Nombra".'),
    'UY': ('Uruguay', 'the national game of Uruguay. Questions are about Uruguay only – things Uruguayans in every department of the country know (not one department or city). '
           'Local topics are welcome; a Spanish, Argentine or Brazilian player would NOT give the same answers. Use the everyday Spanish of Uruguay, never that of Spain. Every question starts with "Nombra".'),
    'CU': ('Cuba', 'the national game of Cuba. Questions are about Cuba only – things Cubans in every province of the country know (not one province or city). '
           'Local topics are welcome; a Spanish, Mexican or Dominican player would NOT give the same answers. Use the everyday Spanish of Cuba, never that of Spain. Every question starts with "Nombra".'),
    'CR': ('Costa Rica', 'the national game of Costa Rica. Questions are about Costa Rica only – things Costa Ricans in every province of the country know (not one province or city). '
           'Local topics are welcome; a Spanish, Mexican or Panamanian player would NOT give the same answers. Use the everyday Spanish of Costa Rica, never that of Spain. Every question starts with "Nombra".'),
    'GT': ('Guatemala', 'the national game of Guatemala. Questions are about Guatemala only – things Guatemalans in every department of the country know (not one department or city). '
           'Local topics are welcome; a Spanish, Mexican or Salvadoran player would NOT give the same answers. Use the everyday Spanish of Guatemala, never that of Spain. Every question starts with "Nombra".'),
    'HN': ('Honduras', 'the national game of Honduras. Questions are about Honduras only – things Hondurans in every department of the country know (not one department or city). '
           'Local topics are welcome; a Spanish, Mexican or Guatemalan player would NOT give the same answers. Use the everyday Spanish of Honduras, never that of Spain. Every question starts with "Nombra".'),
    'NI': ('Nicaragua', 'the national game of Nicaragua. Questions are about Nicaragua only – things Nicaraguans in every department of the country know (not one department or city). '
           'Local topics are welcome; a Spanish, Mexican or Costa Rican player would NOT give the same answers. Use the everyday Spanish of Nicaragua, never that of Spain. Every question starts with "Nombra".'),
    'PA': ('Panama', 'the national game of Panama. Questions are about Panama only – things Panamanians in every province of the country know (not one province or city). '
           'Local topics are welcome; a Spanish, Colombian or Costa Rican player would NOT give the same answers. Use the everyday Spanish of Panama, never that of Spain. Every question starts with "Nombra".'),
    'SV': ('El Salvador', 'the national game of El Salvador. Questions are about El Salvador only – things Salvadorans in every department of the country know (not one department or city). '
           'Local topics are welcome; a Spanish, Mexican or Guatemalan player would NOT give the same answers. Use the everyday Spanish of El Salvador, never that of Spain. Every question starts with "Nombra".'),
    'NZ': ('New Zealand', 'the national game of New Zealand (Aotearoa). Questions are about New Zealand only – things New Zealanders on both islands know (not one region or city). '
           'Local topics are welcome; an Australian, British or American player would NOT give the same answers. Use New Zealand English spelling and words; well-known Māori names and words are welcome as answers. Every question starts with "Name".'),
}


# Zemlje čiji izvor nosi šifru jezika susjeda (BO → pes, CR → mxs …): u upitima piše pravi naziv jezika te zemlje
NAC_JEZIK_NAZIV = {**{k: f'español ({v})' for k, v in {'BO': 'Bolivia', 'EC': 'Ecuador', 'PY': 'Paraguay', 'UY': 'Uruguay', 'CU': 'Cuba', 'CR': 'Costa Rica', 'GT': 'Guatemala',
                   'HN': 'Honduras', 'NI': 'Nicaragua', 'PA': 'Panamá', 'SV': 'El Salvador'}.items()}, 'NZ': 'New Zealand English'}


# ---------------------------------------------------------------- igra = razina + oznaka

def kljuc_igre(razina, igra):
    """ko → 'ko'; ir DACH → 'ir-DACH'; nac HR → 'nac-HR' (ime registra i mape)."""
    return 'ko' if razina == 'ko' else f'{razina}-{igra.upper().removeprefix("IR-")}'


def igra_cfg(razina, igra, izvor=None):
    """Izvor (zielgruppe), jezik, razina i opis igre iz baze."""
    razina = razina.lower()
    if razina == 'ko':
        zg, r = izvor or 'en-GB', 'ko'
        gebiet = None
    elif razina == 'ir':
        gebiet = 'IR-' + igra.upper().removeprefix('IR-')
        r = f'ir:{gebiet}'
        zg = izvor
    elif razina == 'nac':
        gebiet = igra.upper()
        r = f'nac:{gebiet}'
        zg = izvor
    else:
        sys.exit(f'Nepoznata razina {razina} (ko | ir | nac)')
    # 27. 12. 2026: regije unutar jedne države (SAD, Kanada, Australija) i igre čiji izvor još nije u bazi – content/izdanja/lokalne_igre.json
    lok = json.loads((IZDANJA / 'lokalne_igre.json').read_text(encoding='utf-8')).get(gebiet) if razina == 'ir' and (IZDANJA / 'lokalne_igre.json').exists() else None
    if lok:
        return {'razina': razina, 'igra': kljuc_igre(razina, igra), 'oznaka': igra, 'izvor': izvor or lok['izvor'], 'jezik': lok['jezik'], 'jezik_naziv': lok['jezik_naziv'],
                'dodatni': lok['dodatni'], 'razina_db': f"ir:{lok.get('liga', gebiet)}", 'aktiv': lok.get('aktiv', True), 'gebiet': gebiet, 'opis': lok['opis'], 'zemlje': lok['drzave'].split(', '), 'drzave': lok['drzave'], 'opseg': lok.get('opseg'), 'glagol': lok.get('glagol', 'Name')}
    if not zg:
        red = upit(f"select z.id, (select count(*) from public.katalog_fragen f where f.zielgruppe = z.id and f.razina = {lit(r)}) n "
                   f"from public.zielgruppen z where z.gebiet = {lit(gebiet)} order by 2 desc, z.sortierung")
        if not red:
            sys.exit(f'Nema izvora za {gebiet}')
        if len(red) > 1 and red[1]['n'] and red[0]['n'] == red[1]['n']:
            sys.exit(f'Više izvora za {gebiet} ({", ".join(x["id"] for x in red)}) – navedi --izvor')
        zg = red[0]['id']
    z = upit(f"select z.id, z.sprache, z.gebiet, z.name, coalesce(z.dodatni_jezici, '{{}}') dod, j.naziv jezik "
             f"from public.zielgruppen z left join public.jezici j on j.kod = z.sprache where z.id = {lit(zg)}")
    if not z:
        sys.exit(f'Nepoznat izvor {zg}')
    z = z[0]
    opis = 'Europe and the Americas (the whole continent game – never one country)'
    zemlje = []
    if razina == 'ir':
        # karta_laender nije dopuštena ulozi samo za čitanje – zemlje izravno iz dijelova (isto što radi ta funkcija)
        reg = upit(f"select r.naziv ->> 'en' n, (select array_agg(distinct split_part(d, '-', 1) order by split_part(d, '-', 1)) "
                   f"from unnest(r.dijelovi) d) l from public.ir_regije r where r.sifra = {lit(gebiet)}")
        if not reg or not reg[0]['n'] or not reg[0]['l']:
            sys.exit(f'IR regija {gebiet} nije pronađena u ir_regije (naziv / dijelovi)')
        opis, zemlje = reg[0]['n'], reg[0]['l']
    elif razina == 'nac':
        opis, zemlje = f'{NAC_IZVAN_EUROPE.get(gebiet, (z["name"],))[0]} ({gebiet})', [gebiet]
    return {'razina': razina, 'igra': kljuc_igre(razina, igra), 'oznaka': igra, 'izvor': z['id'], 'jezik': z['sprache'],
            'jezik_naziv': (NAC_JEZIK_NAZIV.get(gebiet) if razina == 'nac' else None) or z['jezik'] or z['sprache'], 'dodatni': list(z['dod'] or []), 'razina_db': r, 'gebiet': gebiet,
            'opis': opis, 'zemlje': zemlje, 'opseg': NAC_IZVAN_EUROPE[gebiet][1] if razina == 'nac' and gebiet in NAC_IZVAN_EUROPE else None}


def mapa(ed, c):
    d = IZDANJA / f'ed_{ed}' / c['razina'] / c['igra']
    for x in ('izvor', 'kandidati', 'pregled', 'final', 'batch', 'izlaz'):
        (d / x).mkdir(parents=True, exist_ok=True)
    return d


def citaj(p, zadano=None):
    p = Path(p)
    return json.loads(p.read_text(encoding='utf-8')) if p.exists() else zadano


def pisi(p, o):
    Path(p).parent.mkdir(parents=True, exist_ok=True)
    Path(p).write_text(json.dumps(o, ensure_ascii=False, indent=1), encoding='utf-8')


def readme(d, naslov, tekst):
    """Dopiše odjeljak u README.md radne mape (stanje, brojke, trošak)."""
    p = d / 'README.md'
    staro = p.read_text(encoding='utf-8') if p.exists() else f'# {d.parent.parent.name} / {d.parent.name} / {d.name}\n'
    p.write_text(staro.rstrip() + f'\n\n## {naslov} ({datetime.datetime.now():%d. %m. %Y %H:%M})\n{tekst.strip()}\n', encoding='utf-8')


# ---------------------------------------------------------------- normalizacija (duplikati, preklapanje)

def norm(s):
    s = (s or '').lower().replace('ß', 'ss')
    s = unicodedata.normalize('NFKD', s)
    s = ''.join(ch for ch in s if not unicodedata.combining(ch))
    s = re.sub(r"^(the|der|die|das|den|dem|des|ein|eine|il|lo|la|i|gli|le|l'|el|los|las|un|une|les|o|a|os|as|de|het)\s+", '', s)
    return re.sub(r'[^\w+#]+', ' ', s).strip()


def norm_pitanje(s):
    return re.sub(r'\s+', ' ', norm(s)).strip()


# ---------------------------------------------------------------- težina iz poznatosti

# pv_monat ↔ stupanj poznatosti 1–5 (stari stupnjevi; linearna poznatost daje pv = 400 + 1000 × %)
PV_STUPANJ = [(400, 1.0), (2000, 2.0), (8000, 3.0), (30000, 4.0), (100000, 5.0)]
PV_IZ_STUPNJA = {5: 100000, 4: 30000, 3: 8000, 2: 2000, 1: 400, 0: 400}


def stupanj(pv):
    pv = max(400, pv or 400)
    for (a, sa), (b, sb) in zip(PV_STUPANJ, PV_STUPANJ[1:]):
        if pv <= b:
            return sa + (sb - sa) * (math.log(pv) - math.log(a)) / (math.log(b) - math.log(a))
    return 5.0


def leichtigkeit(pvs):
    """Kao dosadašnji alati: round(2 × prosjek stupnja 5 najpoznatijih odgovora), 1–10."""
    top = sorted((stupanj(p) for p in pvs), reverse=True)[:5]
    return max(1, min(10, round(2 * sum(top) / max(len(top), 1))))


def lakoca(pvs):
    """Neprekidna mjera za rang unutar područja (veće = lakše): prosjek stupnja top 5 + medijan pv kao razdjelnik."""
    p = sorted((x or 400 for x in pvs), reverse=True)[:5]
    if not p:
        return (0, 0)
    return (round(sum(stupanj(x) for x in p) / len(p), 4), p[len(p) // 2])


# ---------------------------------------------------------------- Batch (Haiku; slanje samo uz --da)

def procjena(req, izlaz_po_zahtjevu=None, izlaz_omjer=None):
    zn = sum(len(json.dumps(r['params'].get('system', ''), ensure_ascii=False)) + len(r['params']['messages'][0]['content']) for r in req)
    tu = zn / 3.0
    if izlaz_po_zahtjevu is not None:
        ti = izlaz_po_zahtjevu * len(req)
    else:
        ti = tu * (izlaz_omjer or 1.0)
    return tu, ti, tu / 1e6 * CIJENA[0] + ti / 1e6 * CIJENA[1]


def kljuc():
    p = Path(os.path.expanduser('~')) / '.anthropic_wieweit_key'
    if not p.exists():
        sys.exit(f'Nema datoteke s ključem: {p}')
    return p.read_text(encoding='utf-8-sig').strip()


def batch_posalji(d, ime, req, args, tu, ti, usd, izlaz='izlaz'):
    """Zahtjevi uvijek na disk (batch/zahtjevi_<ime>.jsonl); poslano samo uz --da (Kresimirov „da“ na procjenu)."""
    for r in req:
        if not re.fullmatch(r'[a-zA-Z0-9_-]{1,64}', r['custom_id']):
            sys.exit(f'Neispravan custom_id: {r["custom_id"]}')
    print(f'Haiku ({MODEL}) {ime}: {len(req)} zahtjeva, ≈ {tu / 1e6:.3f} M ulaz + ≈ {ti / 1e6:.3f} M izlaz tokena ≈ {usd:.2f} $ (procjena; '
          'dosadašnji stvarni trošak 1,5–3 × procjene kod dugih izlaza)')
    stamp = f'{ime}_{datetime.datetime.now():%Y%m%d_%H%M}'
    with open(d / 'batch' / f'zahtjevi_{stamp}.jsonl', 'w', encoding='utf-8') as f:
        for r in req:
            f.write(json.dumps(r, ensure_ascii=False) + '\n')
    if '--da' not in args:
        print('Nije poslano (bez --da). Zahtjevi: ' + str(d / 'batch' / f'zahtjevi_{stamp}.jsonl'))
        return
    import anthropic
    b = anthropic.Anthropic(api_key=kljuc()).messages.batches.create(requests=req)
    st = citaj(d / 'batch' / 'stanje.json', [])
    st.append({'id': b.id, 'ime': stamp, 'zahtjeva': len(req), 'procjena_usd': round(usd, 3), 'izlaz': izlaz,
               'poslano': datetime.datetime.now().isoformat(timespec='seconds'), 'preuzeto': False})
    pisi(d / 'batch' / 'stanje.json', st)
    readme(d, f'Batch {ime} poslan', f'- {b.id}: {len(req)} zahtjeva, procjena {usd:.2f} $')
    print(f'Poslano: {b.id} ({b.processing_status})')


def batch_stanje(d):
    st = citaj(d / 'batch' / 'stanje.json', [])
    if not st:
        print('Nema poslanih batcheva.'); return
    import anthropic
    c = anthropic.Anthropic(api_key=kljuc())
    for s in st:
        b = c.messages.batches.retrieve(s['id'])
        rc = b.request_counts
        print(f'{s["id"]}  {s["ime"]}  {b.processing_status}  ok {rc.succeeded} · u radu {rc.processing} · greška {rc.errored}'
              + ('  (preuzeto)' if s['preuzeto'] else ''))


def batch_preuzmi(d):
    st = citaj(d / 'batch' / 'stanje.json', [])
    import anthropic
    c = anthropic.Anthropic(api_key=kljuc())
    ukupno = 0.0
    for s in st:
        if s['preuzeto']:
            ukupno += s.get('usd', 0); continue
        b = c.messages.batches.retrieve(s['id'])
        if b.processing_status != 'ended':
            print(f'{s["ime"]}: još nije gotovo ({b.processing_status})'); continue
        ul = iz = 0
        greske = []
        cilj = d / s.get('izlaz', 'izlaz')
        cilj.mkdir(parents=True, exist_ok=True)
        for r in c.messages.batches.results(s['id']):
            if r.result.type != 'succeeded':
                greske.append(f'{r.custom_id}: {r.result.type}'); continue
            m = r.result.message
            ul += m.usage.input_tokens + (m.usage.cache_read_input_tokens or 0) + (m.usage.cache_creation_input_tokens or 0)
            iz += m.usage.output_tokens
            if m.stop_reason == 'max_tokens':
                greske.append(f'{r.custom_id}: prekinuto (max_tokens)')
            (cilj / f'{r.custom_id}.txt').write_text(''.join(bl.text for bl in m.content if bl.type == 'text'), encoding='utf-8')
        usd = ul / 1e6 * CIJENA[0] + iz / 1e6 * CIJENA[1]
        ukupno += usd
        s.update({'preuzeto': True, 'ulaz_tokena': ul, 'izlaz_tokena': iz, 'usd': round(usd, 4), 'greske': greske})
        readme(d, f'Batch {s["ime"]} preuzet', f'- ulaz {ul:,} · izlaz {iz:,} tokena · **{usd:.3f} $**' + (f'\n- greške: {greske}' if greske else ''))
        print(f'{s["ime"]}: preuzeto · ulaz {ul:,} · izlaz {iz:,} · {usd:.4f} $' + (f' · greške: {greske}' if greske else ''))
    pisi(d / 'batch' / 'stanje.json', st)
    print(f'Ukupno preuzeto u ovoj mapi: {ukupno:.3f} $')


def ocisti_aliase(final):
    """Drugi naziv vrijedi samo za jedan odgovor u pitanju: nikad naziv drugog odgovora, a dijeljen ostaje kod poznatijeg (pv). Vraća broj maknutih."""
    import re as _re, unicodedata as _u
    n = lambda s: _re.sub(r'[\W_]', '', ''.join(c for c in _u.normalize('NFD', s.lower()) if not _u.combining(c)))
    maknuto = 0
    for q in final:
        im = {}
        for a in q['antworten']: im.setdefault(n(a['name']), a['nr'] if 'nr' in a else a['name'])
        vlasnik = {}
        for a in sorted(q['antworten'], key=lambda a: -(a.get('pv') or 0)):
            ja = a['nr'] if 'nr' in a else a['name']; novi = []
            for x in a['aliase']:
                k = n(x)
                if x.strip() in ('', '=') or (k and im.get(k, ja) != ja) or (k and vlasnik.setdefault(k, ja) != ja): maknuto += 1
                else: novi.append(x)
            a['aliase'] = novi
    return maknuto
