# final/ → SQL za upis chf/chi (Duel, Vožnja, kolodvori karte CH) u supabase/migrations/ (svaka datoteka < 900 KB).
#   py sql_bauen_ch.py
# Duel: duell_texte (pitanje = šifra, odgovor = šifra-nr), qa 'neu' kao ostale varijante; 48 „?“ → aktiv = false u CH (sva tri jezika).
# Vožnja: katalog_fragen_text / katalog_antworten_text (zielgruppe de-CH, edition iz katalog_fragen), qa '00', pv prepisan iz chd retka.
# Kolodvori: netz_texte (karta CH), qa 'ki', name = naziv na jeziku (null = izvorni).
import json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')

D = Path(__file__).resolve().parent
OUT = Path('C:/B_U_26/wieweit-eu/B_App/supabase/migrations')
PREFIX = '20261211600000_schweiz_chf_chi_'
MAX = 900_000
JEZICI = ('chf', 'chi')


def ucitaj(p):
    s = p.read_text(encoding='utf-8')
    return json.loads(s[s.index('{'):])['rows']


def veliko(prijevod, izvor):
    """Veliko početno slovo kad je izvor velikim, a prijevod malim (ne: iPhone, eBay)."""
    if prijevod and izvor and izvor[0].isupper() and prijevod[0].islower() and not (len(prijevod) > 1 and prijevod[1].isupper()):
        return prijevod[0].upper() + prijevod[1:]
    return prijevod


def J(x):
    s = json.dumps(x, ensure_ascii=False)
    assert '$ch$' not in s
    return s


# ---------- Duel ----------
izvor = {r['id']: r for r in ucitaj(D / 'izvor' / 'duel.json')}
izbaci = {l.strip() for l in (D / 'final' / 'duel_izbaciti_sva_tri.tsv').read_text(encoding='utf-8').splitlines() if l.strip() and not l.startswith('#')}
duel_redovi = []                                   # {code, sprache, text, erklaerung}
for j in JEZICI:
    cur = None
    n_q = 0
    for l in (D / 'final' / f'duel_{j}.tsv').read_text(encoding='utf-8').splitlines():
        f = l.split('\t')
        if f[0] == 'Q':
            cur = f[1]
            if cur in izbaci:
                cur = None; continue
            duel_redovi.append({'code': cur, 'sprache': j, 'text': f[3].strip(), 'erklaerung': None}); n_q += 1
        elif cur:
            nr = int(f[0])
            src = next(o for o in izvor[cur]['opt'] if o['nr'] == nr)
            duel_redovi.append({'code': f'{cur}-{nr}', 'sprache': j, 'text': veliko(f[2].strip(), src['t']),
                                'erklaerung': (f[3].strip() if len(f) > 3 else '') or None})
    print(f'duel {j}: {n_q} pitanja')
assert all(r['text'] for r in duel_redovi)

# ---------- Vožnja ----------
vz = {r['code']: r for r in ucitaj(D / 'izvor' / 'voznja.json')}
vf, va, dvoj = [], [], []
for j in JEZICI:
    cur = None
    imena = {}
    for l in (D / 'final' / f'voznja_{j}.tsv').read_text(encoding='utf-8').splitlines():
        f = l.split('\t')
        if f[0] == 'Q':
            cur = f[1]; imena = {}
            vf.append({'code': cur, 'sprache': j, 'frage': f[2].strip(), 'grenzen': (f[3].strip() if len(f) > 3 else '') or None,
                       'frage_quelle': vz[cur]['frage']})
        elif f[0] == 'A':
            name = f[2].strip()
            al = [a.strip() for a in (f[3] if len(f) > 3 else '').split('|') if a.strip() and not a.strip().startswith('?')]
            seen, al2 = {name.lower()}, []
            for a in al:
                if a.lower() not in seen:
                    seen.add(a.lower()); al2.append(a)
            if name.lower() in imena:      # isti naziv kao raniji odgovor istog pitanja → ovaj ostaje samo na chd
                dvoj.append(f'{j}\t{cur}\t{name}\t{imena[name.lower()]}\t{f[1]}')
                continue
            imena[name.lower()] = f[1]
            va.append({'code': f[1], 'sprache': j, 'name': name, 'aliase': al2[:5], 'frage': cur})
# alias koji je naziv ili alias drugog odgovora istog pitanja → izbaci (bez dvoznačnosti)
for j in JEZICI:
    po_pitanju = {}
    for a in va:
        if a['sprache'] == j:
            po_pitanju.setdefault(a['frage'], []).append(a)
    for lst in po_pitanju.values():
        brojac = {}
        for a in lst:
            for k in {a['name'].lower(), *[x.lower() for x in a['aliase']]}:
                brojac[k] = brojac.get(k, 0) + 1
        for a in lst:
            a['aliase'] = [x for x in a['aliase'] if brojac[x.lower()] == 1]
for a in va:
    del a['frage']
print(f'voznja: {len(vf)} pitanja, {len(va)} odgovora; isti naziv dvaput u pitanju (preskočeno, ostaje chd): {len(dvoj)}')
(D / 'final' / 'voznja_isti_naziv.tsv').write_text('jezik\tpitanje\tnaziv\tprvi (upisan)\tdrugi (samo chd)\n' + '\n'.join(dvoj) + '\n', encoding='utf-8')

# ---------- Kolodvori ----------
nk = []
for j in JEZICI:
    for l in (D / 'final' / f'kolodvori_{j}.tsv').read_text(encoding='utf-8').splitlines()[1:]:
        ort, naziv, tekst = l.split('\t')
        nk.append({'ort': ort, 'sprache': j, 'name': naziv.strip() or None, 'text': tekst.strip()})
print(f'kolodvori: {len(nk)}')

# ---------- SQL ----------
for f in OUT.glob(PREFIX + '*'):
    f.unlink()
datoteke = []


def pisi(ime, sql):
    b = sql.encode('utf-8')
    assert len(b) < MAX + 50_000, (ime, len(b))
    p = OUT / f'{PREFIX}{ime}.sql'
    p.write_text(sql, encoding='utf-8'); datoteke.append((p.name, len(b)))


def dijelovi(redovi):
    dio, vel = [], 0
    for r in redovi:
        g = len(J(r).encode('utf-8')) + 1
        if vel + g > MAX and dio:
            yield dio; dio, vel = [], 0
        dio.append(r); vel += g
    if dio:
        yield dio


GLAVA = '-- Švicarska chf/chi (prijevod Haiku Batch + Claude pregled, 11. 12. 2026). Izvor: B_App/_tmp/schweiz_prijevod/sql_bauen_ch.py – ne uređivati ručno.\n'
dd = list(dijelovi(duel_redovi))
for i, d in enumerate(dd, 1):
    pisi(f'duel_{i:02d}', GLAVA + f'-- Duel tekstovi {i}/{len(dd)} ({len(d)} redaka)\n'
         f"insert into public.duell_texte as t (code, sprache, text, erklaerung)\n"
         f"select x.code, x.sprache, x.text, x.erklaerung from jsonb_to_recordset($ch${J(d)}$ch$::jsonb) as x(code text, sprache text, text text, erklaerung text)\n"
         f" where exists (select 1 from public.duell_texte s where s.code = x.code and s.sprache = 'chd')\n"
         f"on conflict (code, sprache) do update set text = excluded.text, erklaerung = excluded.erklaerung, version = t.version + 1, geaendert = now()\n"
         f" where t.text is distinct from excluded.text or t.erklaerung is distinct from excluded.erklaerung;\n")

pisi('duel_zz_izbaci', GLAVA + f'-- {len(izbaci)} pitanja koja se ne mogu vjerno prevesti („?“ chf/chi) – isključena u CH za sva tri jezika\n'
     f"update public.duell_fragen f set aktiv = false, pruefung = coalesce(f.pruefung, '{{}}'::jsonb) || jsonb_build_object('schweiz', "
     f"jsonb_build_object('odluka', 'izbaci', 'kategorija', 'prijevod', 'razlog', 'ne može se vjerno prevesti na chf/chi'))\n"
     f" where f.id in (select jsonb_array_elements_text($ch${J(sorted(izbaci))}$ch$::jsonb));\n")

pisi('voznja_01', GLAVA + f'-- Vožnja: {len(vf)} tekstova pitanja\n'
     f"insert into public.katalog_fragen_text as t (edition, zielgruppe, code, sprache, frage, grenzen, frage_quelle, qa)\n"
     f"select k.edition, k.zielgruppe, x.code, x.sprache, x.frage, x.grenzen, x.frage_quelle, '00'\n"
     f"  from jsonb_to_recordset($ch${J(vf)}$ch$::jsonb) as x(code text, sprache text, frage text, grenzen text, frage_quelle text)\n"
     f"  join public.katalog_fragen k on k.zielgruppe = 'de-CH' and k.code = x.code\n"
     f"on conflict (edition, zielgruppe, code, sprache) do update set frage = excluded.frage, grenzen = excluded.grenzen,\n"
     f"  frage_quelle = excluded.frage_quelle, version = t.version + 1, geaendert = now();\n")
da = list(dijelovi(va))
for i, d in enumerate(da, 2):
    pisi(f'voznja_{i:02d}', GLAVA + f'-- Vožnja odgovori {i - 1}/{len(da)} ({len(d)} redaka); pv prepisan iz chd retka\n'
         f"insert into public.katalog_antworten_text as t (edition, zielgruppe, code, sprache, name, aliase, pv_monat, pv_quelle, pv_hinweis, pv_zeitraum, pv_excel, qa)\n"
         f"select s.edition, s.zielgruppe, x.code, x.sprache, x.name, x.aliase, s.pv_monat, s.pv_quelle, s.pv_hinweis, s.pv_zeitraum, s.pv_excel, '00'\n"
         f"  from jsonb_to_recordset($ch${J(d)}$ch$::jsonb) as x(code text, sprache text, name text, aliase text[])\n"
         f"  join public.katalog_antworten_text s on s.zielgruppe = 'de-CH' and s.code = x.code and s.sprache = 'chd'\n"
         f"on conflict (edition, zielgruppe, code, sprache) do update set name = excluded.name, aliase = excluded.aliase,\n"
         f"  pv_monat = excluded.pv_monat, pv_quelle = excluded.pv_quelle, version = t.version + 1, geaendert = now();\n")

pisi('kolodvori', GLAVA + f'-- Tekstovi {len(nk)} kolodvora karte CH\n'
     f"insert into public.netz_texte as t (karta, ort, sprache, name, text, qa)\n"
     f"select 'CH', x.ort, x.sprache, x.name, x.text, 'ki' from jsonb_to_recordset($ch${J(nk)}$ch$::jsonb) as x(ort text, sprache text, name text, text text)\n"
     f"on conflict (karta, ort, sprache) do update set name = excluded.name, text = excluded.text, qa = excluded.qa, geaendert = now();\n")

for n, b in datoteke:
    print(f'{n}  {b / 1024:.0f} KB')
