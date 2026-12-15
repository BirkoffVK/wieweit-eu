"""SQL za upis dopune 152 (kontinentalna igra) u svih 15 skupina, edition 02.
Ulaz: final/*.json (en-GB), prijevod_spojeno.json (9 jezika, iz provjeri_prijevod.py), baza/max.json, baza/<skupina>.json.
- nove šifre: iza najveće šifre pitanja u SVIM skupinama (lokalni odgovori pojedinih skupina)
- redak samo na jeziku skupine (pravilo 12); at = de, chd = de (ß → ss), chf = fr, chi = it, us/au/cae = en (+ us pravopis)
- sudar naziva s postojećim odgovorom skupine (naziv ili alias): novi odgovor dobiva engleski naziv, a ako i on sudara, u toj skupini otpada
- sudar aliasa: alias otpada; novi aliasi postojećim en odgovorima (en-GB, us, au, cae) uz istu provjeru
Izlaz: supabase/migrations/20261214210000_dopuna152_NN.sql (≤ 900 KB) + sql_izvjestaj.json.
Pokretanje (iz B_App): py -X utf8 _tmp/dopuna_152_en/sql_upis.py"""
import json, glob, re, sys
from collections import defaultdict, Counter
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import unicodedata


def norm(s):
    """Kao spoji.norm, ali čuva ćirilicu (mk)."""
    s = (s or '').lower().replace('ß', 'ss').replace('&', ' and ')
    s = ''.join(ch for ch in unicodedata.normalize('NFKD', s) if not unicodedata.combining(ch))
    s = re.sub(r"['’`]", '', s)
    s = re.sub(r'[^\w]+', ' ', s).replace('_', ' ').strip()
    s = re.sub(r'^(the|a|an) ', '', s)
    return s

OV = Path(__file__).parent
MIG = OV.parent.parent / 'supabase' / 'migrations'
PREFIKS = '20261214210000_dopuna152'
HINWEIS = 'dopuna 152 (Gemini + Sonnet procjena) 14.12.2026'
# skupina → [(sprache retka, izvor iz prijevoda)]
SKUPINE = {
    'en-GB': [('en', 'en')], 'en-US': [('us', 'us')], 'en-AU': [('au', 'en')], 'en-CA': [('cae', 'en')],
    'de-DE': [('de', 'de')], 'de-AT': [('at', 'de')], 'de-CH': [('chd', 'chd'), ('chf', 'fr'), ('chi', 'it')],
    'hr-HR': [('hr', 'hr')], 'sr-RS': [('sr', 'sr')], 'bs-BA': [('bs', 'bs')], 'sl-SI': [('sl', 'sl')],
    'mk-MK': [('mk', 'mk')], 'sq-XK': [('sq', 'sq')], 'fr-FR': [('fr', 'fr')], 'it-IT': [('it', 'it')],
}
US = {'colour': 'color', 'flavour': 'flavor', 'grey': 'gray', 'centre': 'center', 'theatre': 'theater', 'metre': 'meter',
      'litre': 'liter', 'jewellery': 'jewelry', 'tyre': 'tire', 'aluminium': 'aluminum', 'pyjamas': 'pajamas', 'mould': 'mold',
      'programme': 'program', 'defence': 'defense', 'catalogue': 'catalog', 'harbour': 'harbor', 'neighbour': 'neighbor',
      'favourite': 'favorite', 'humour': 'humor', 'armour': 'armor', 'honour': 'honor', 'labour': 'labor', 'moustache': 'mustache',
      'plough': 'plow', 'kerb': 'curb', 'sceptre': 'scepter', 'fibre': 'fiber', 'calibre': 'caliber', 'manoeuvre': 'maneuver',
      'cosy': 'cozy', 'storey': 'story', 'axe': 'ax', 'doughnut': 'donut'}


def us_pravopis(s):
    return re.sub(r'\b(' + '|'.join(US) + r')\b', lambda m: (US[m.group(1).lower()].capitalize() if m.group(1)[0].isupper() else US[m.group(1).lower()]),
                  s, flags=re.I)


def ucitaj(p):
    d = json.loads(open(p, encoding='utf-8').read())
    return d.get('rows', d)


def main():
    pr = json.loads((OV / 'prijevod_spojeno.json').read_text(encoding='utf-8'))
    mx = {r['frage_code']: r['mx'] for r in ucitaj(OV / 'baza' / 'max.json')}
    pitanja = {}
    for f in sorted(glob.glob(str(OV / 'final' / '*.json'))):
        d = json.loads(open(f, encoding='utf-8').read())
        pitanja[d['question_code']] = d
    # nove šifre
    preimenuj, novi = {}, []
    for k, d in pitanja.items():
        n = mx[k]
        for a in sorted([a for a in d['answers'] if a['novo']], key=lambda a: a['code']):
            n += 1
            nc = f'{k}_{n:03d}'
            preimenuj[a['code']] = nc
            novi.append((k, nc, a))
    # izvori po jeziku: en (+us), de, chd, fr, it, …
    def tekst(a, izv):
        if izv in ('en', 'us'):
            v = [a['name']] + a['aliases']
            if izv == 'us':
                w = [us_pravopis(x) for x in v]
                v = w + [x for x in v if x not in w]
            return v
        if izv == 'chd':
            v = [x.replace('ß', 'ss') for x in pr[a['code']]['de']]
            return v
        return list(pr[a['code']][izv])

    retci = defaultdict(list)       # (skupina, sprache) → [(code, frage, name, aliase, pv)]
    aliasi_upd = defaultdict(list)  # (skupina, sprache) → [(code, [aliasi])]
    izv = {'skupine': {}, 'sudar_naziv_engl': Counter(), 'otpalo': Counter(), 'alias_van': Counter()}
    for zg, jezici in SKUPINE.items():
        postoj = ucitaj(OV / 'baza' / f'{zg}.json')
        for sprache, izvor in jezici:
            zauzeto = defaultdict(dict)   # frage → norm → code
            for r in postoj:
                if r['sprache'] != sprache:
                    continue
                for x in [r['name']] + (r['aliase'] or []):
                    zauzeto[r['frage_code']].setdefault(norm(x), r['code'])
            # novi aliasi postojećim (samo engleske skupine)
            if izvor in ('en', 'us'):
                post_kodovi = {r['code'] for r in postoj if r['sprache'] == sprache}
                for k, d in pitanja.items():
                    for a in d['answers']:
                        if a['novo'] or not a['novi_aliasi'] or a['code'] not in post_kodovi:
                            continue
                        dod = []
                        for x in a['novi_aliasi']:
                            x = us_pravopis(x) if izvor == 'us' else x
                            n = norm(x)
                            if not n or zauzeto[k].get(n, a['code']) != a['code']:
                                izv['alias_van'][f'{zg}/{sprache}'] += 1; continue
                            if n in zauzeto[k]:
                                continue
                            zauzeto[k][n] = a['code']; dod.append(x)
                        if dod:
                            aliasi_upd[(zg, sprache)].append((a['code'], dod))
            # novi odgovori, poznatiji prvi
            for k, nc, a in sorted(novi, key=lambda t: -t[2]['pv']):
                v = [x.strip() for x in tekst(a, izvor) if x and x.strip()]
                naziv = v[0]
                if norm(naziv) in zauzeto[k]:
                    if norm(a['name']) not in zauzeto[k]:
                        v = [a['name']] + v[1:]
                        naziv = a['name']
                        izv['sudar_naziv_engl'][f'{zg}/{sprache}'] += 1
                    else:
                        izv['otpalo'][f'{zg}/{sprache}'] += 1
                        continue
                zauzeto[k][norm(naziv)] = nc
                al = []
                for x in v[1:]:
                    n = norm(x)
                    if len(n.replace(' ', '')) < 3 or n in zauzeto[k]:
                        if zauzeto[k].get(n) != nc:
                            izv['alias_van'][f'{zg}/{sprache}'] += 1
                        continue
                    zauzeto[k][n] = nc; al.append(x)
                retci[(zg, sprache)].append((nc, k, naziv, al[:4], a['pv']))
            izv['skupine'][f'{zg}/{sprache}'] = len(retci[(zg, sprache)])

    # SQL: po (skupina, jezik) u dijelovima; prvi jezik skupine upisuje i katalog_antworten
    for f in MIG.glob(PREFIKS + '_*.sql'):
        f.unlink()
    dijelovi, nr = [], 0
    def blok(zg, sprache, red, s_odg):
        data = json.dumps([{'c': c, 'f': k, 'n': n, 'a': al, 'p': p} for c, k, n, al, p in red], ensure_ascii=False)
        data = data.replace("'", "''")
        s = f"with d as (select * from jsonb_to_recordset('{data}'::jsonb) as x(c text, f text, n text, a text[], p int))\n"
        if s_odg:
            s = (f"insert into public.katalog_antworten (edition, zielgruppe, code, frage_code, status, jackpot, neu, version, qa, aktiv, quelle_sprache)\n"
                 f"{s}select '02', '{zg}', c, f, 'Aktivno', false, 'ed02', 1, '00', true, 'en' from d on conflict do nothing;\n"
                 f"with d as (select * from jsonb_to_recordset('{data}'::jsonb) as x(c text, f text, n text, a text[], p int))\n")
        s += (f"insert into public.katalog_antworten_text (edition, zielgruppe, code, sprache, name, aliase, pv_monat, pv_quelle, pv_hinweis, version, qa)\n"
              f"select '02', '{zg}', d.c, '{sprache}', d.n, coalesce(d.a, '{{}}'), d.p, 'claude', '{HINWEIS}', 1, '00' from d\n"
              f"join public.katalog_antworten k on k.edition = '02' and k.zielgruppe = '{zg}' and k.code = d.c\n"
              f"on conflict (edition, zielgruppe, code, sprache) do nothing;\n")
        return s
    trenutno = []
    velicina = 0
    def zatvori():
        nonlocal trenutno, velicina, nr
        if not trenutno:
            return
        nr += 1
        p = MIG / f'{PREFIKS}_{nr:02d}.sql'
        p.write_text(f'-- Dopuna 152 (kontinentalna igra), dio {nr}. Generira _tmp/dopuna_152_en/sql_upis.py\nbegin;\n' + ''.join(trenutno) + 'commit;\n',
                     encoding='utf-8')
        dijelovi.append(p.name)
        trenutno, velicina = [], 0
    for zg, jezici in SKUPINE.items():
        # odgovori skupine: unija novih kodova preko svih jezika (de-CH: chd/chf/chi)
        for j, (sprache, _) in enumerate(jezici):
            red = retci[(zg, sprache)]
            for i in range(0, len(red), 2500):
                b = blok(zg, sprache, red[i:i + 2500], True)
                if velicina + len(b.encode()) > 900_000:
                    zatvori()
                trenutno.append(b); velicina += len(b.encode())
        for sprache, _ in jezici:
            upd = aliasi_upd.get((zg, sprache), [])
            for i in range(0, len(upd), 3000):
                data = json.dumps([{'c': c, 'a': al} for c, al in upd[i:i + 3000]], ensure_ascii=False).replace("'", "''")
                b = (f"update public.katalog_antworten_text t set aliase = t.aliase || x.a, geaendert = now()\n"
                     f"from jsonb_to_recordset('{data}'::jsonb) as x(c text, a text[])\n"
                     f"where t.edition = '02' and t.zielgruppe = '{zg}' and t.sprache = '{sprache}' and t.code = x.c;\n")
                if velicina + len(b.encode()) > 900_000:
                    zatvori()
                trenutno.append(b); velicina += len(b.encode())
    zatvori()
    izv['dijelovi'] = dijelovi
    izv['aliasi_postojecim'] = {f'{z}/{s}': sum(len(a) for _, a in v) for (z, s), v in aliasi_upd.items()}
    izv['preimenovano'] = len(preimenuj)
    (OV / 'sql_izvjestaj.json').write_text(json.dumps(izv, ensure_ascii=False, indent=1, default=dict), encoding='utf-8')
    (OV / 'sifre_preimenovane.json').write_text(json.dumps(preimenuj, ensure_ascii=False), encoding='utf-8')
    print(json.dumps({k: (dict(v) if isinstance(v, Counter) else v) for k, v in izv.items() if k != 'dijelovi'}, ensure_ascii=False, indent=1))
    print(len(dijelovi), 'SQL datoteka')


if __name__ == '__main__':
    main()
