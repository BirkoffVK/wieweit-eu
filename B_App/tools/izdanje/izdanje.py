# Sprint 97-02: alat novog izdanja pitanja (ed_04 i svako sljedeće) – tijek „Tijek jednog izdanja“ iz
# A_Doku/AC_Sprint/Sprint-97/97_Sprint_ed_04xx_Novo_izdanje.md. Uputa: tools/izdanje/README.md.
#
#   py -X utf8 tools/izdanje/izdanje.py <ed> <razina> <igra> <korak> [--izvor X] [--da] …
#       razina: ko | ir | nac;  igra: KO | DACH, EXYU, BRIT … (IR) | HR, DE … (nac, ISO zemlje)
#   py -X utf8 tools/izdanje/izdanje.py registar [sve | <razina> <igra>]
#   py -X utf8 tools/izdanje/izdanje.py oznake [--da] | oznake-stanje | oznake-preuzmi | oznake-spoji
#
# Baza se samo čita (upis = SQL datoteke u supabase/migrations/, izvodi Claude). Batch (Haiku) se šalje samo uz --da.
import json
import random
import re
import statistics
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from zajednicko import (ocisti_aliase, BEREICHE, CIJENA, IZDANJA, MIG, MODEL, PO_PODRUCJU, PV_IZ_STUPNJA, REGISTAR, UDIO, UPUTE,  # noqa: E402
                        batch_posalji, batch_preuzmi, batch_stanje, citaj, igra_cfg, lakoca, leichtigkeit, lit, mapa, norm,
                        norm_pitanje, pisi, procjena, readme, upit)

sys.stdout.reconfigure(encoding='utf-8')
DANAS = __import__('datetime').date.today().isoformat()
KANDIDATA_PO_PODRUCJU = 26          # ≈ 210 kandidata po igri (rezerva za pregled i matricu)
PISMO = {'uk': 'cyr', 'bg': 'cyr', 'mk': 'cyr', 'ru': 'cyr', 'el': 'grc', 'ka': 'geo', 'hy': 'arm'}
FAZE = ['kandidati', 'provjereno', 'pregledano', 'dopunjeno', 'poznatost']   # kandidati/<faza>.json – svaki korak čita zadnju


# ================================================================ zajednički upiti

def grupe(ed, izvor=None):
    """Podgrupa → (grupa, područje) iz katalog_gruppen izdanja; naziv na jeziku izvora (gruppen_namen) kad postoji."""
    r = upit(f"select g.kod, coalesce(g.bereich, o.bereich) bereich, coalesce(n.name, g.name) name from public.katalog_gruppen g "
             f"left join public.katalog_gruppen o on o.edition = g.edition and o.kod = g.ober and o.ober is null "
             f"left join public.gruppen_namen n on n.kod = g.kod and n.zielgruppe = {lit(izvor or '')} "
             f"where g.edition = {lit(ed)} and g.ober is not null order by g.kod")
    if not r:
        sys.exit(f'Izdanje {ed} nema grupa u katalog_gruppen')
    return {x['kod']: {'bereich': x['bereich'], 'name': x['name']} for x in r}


def pitanja_igre(c, top=30):
    """Sva aktivna pitanja igre (izvor + razina, SVA izdanja) s top N odgovora po pv – za registar i mrežu 2. Po izvoru (indeks)."""
    return upit(f"""
select f.code, f.edition, f.untergruppe, coalesce(f.bereich, g.bereich) bereich, f.kurzliste, f.leichtigkeit, f.freigabe,
       t.frage, t.grenzen,
       (select coalesce(jsonb_agg(jsonb_build_array(x.name, x.pv) order by x.pv desc nulls last, x.name), '[]'::jsonb)
          from (select at.name, at.pv_monat pv
                  from public.katalog_antworten a
                  join public.katalog_antworten_text at on at.edition = a.edition and at.zielgruppe = a.zielgruppe and at.code = a.code
                                                        and at.sprache = {lit(c['jezik'])}
                 where a.edition = f.edition and a.zielgruppe = f.zielgruppe and a.frage_code = f.code and a.aktiv and a.status <> 'Neaktivno'
                 order by at.pv_monat desc nulls last limit {int(top)}) x) odg,
       (select count(*) from public.katalog_antworten a where a.edition = f.edition and a.zielgruppe = f.zielgruppe
           and a.frage_code = f.code and a.aktiv and a.status <> 'Neaktivno') n_odg
  from public.katalog_fragen f
  left join public.katalog_gruppen g on g.edition = f.edition and g.kod = f.gruppe
  left join public.katalog_fragen_text t on t.edition = f.edition and t.zielgruppe = f.zielgruppe and t.code = f.code and t.sprache = {lit(c['jezik'])}
 where f.zielgruppe = {lit(c['izvor'])} and f.razina = {lit(c['razina_db'])} and f.aktiv
 order by f.code, f.edition""")


def faza(d, ime=None):
    """Zadnja postojeća faza kandidata (ili zadana)."""
    if ime:
        return citaj(d / 'kandidati' / f'{ime}.json', [])
    for f in reversed(FAZE):
        p = d / 'kandidati' / f'{f}.json'
        if p.exists():
            return citaj(p)
    sys.exit('Nema kandidata – prvo koraci pisanje / kandidati')


# ================================================================ 1 – izvoz, registar, matrica

def k_izvoz(ed, c, d, a):
    g = grupe(ed, c['izvor'])
    p = pitanja_igre(c)
    pisi(d / 'izvor' / 'pitanja.json', p)
    pisi(d / 'izvor' / 'grupe.json', g)
    # matrica: koliko područje već ima (po izdanju) i koliko treba napisati
    po = {b: {} for b in BEREICHE}
    for x in p:
        b = x['bereich'] or (g.get(x['untergruppe']) or {}).get('bereich')
        if b in po:
            po[b][x['edition']] = po[b].get(x['edition'], 0) + 1
    pod = {b: sorted(k for k, v in g.items() if v['bereich'] == b) for b in BEREICHE}
    mat = {b: {'postoji': po[b], 'podgrupa': len(pod[b]), 'u_izdanje': PO_PODRUCJU, 'kandidata': KANDIDATA_PO_PODRUCJU} for b in BEREICHE}
    pisi(d / 'izvor' / 'matrica.json', mat)
    registar_pisi(c, p)
    red = '\n'.join(f'| {b} | {", ".join(f"ed_{e} {n}" for e, n in sorted(po[b].items())) or "–"} | {len(pod[b])} | {KANDIDATA_PO_PODRUCJU} | {PO_PODRUCJU} |'
                    for b in BEREICHE)
    readme(d, 'Korak 1 – izvoz', f'Izvor **{c["izvor"]}** ({c["jezik"]}), razina `{c["razina_db"]}`, {len(p)} postojećih pitanja (sva izdanja).\n\n'
           '| Područje | Postoji | Podgrupa | Kandidata | U izdanje |\n|---|---|---|---|---|\n' + red)
    print(f'{c["igra"]}: {len(p)} postojećih pitanja → izvor/pitanja.json, matrica.json, registar')


def registar_pisi(c, p, oznake=None):
    REGISTAR.mkdir(parents=True, exist_ok=True)
    f = REGISTAR / f'{c["igra"]}.tsv'
    staro = {}
    if f.exists():
        for red in f.read_text(encoding='utf-8').splitlines()[1:]:
            s = red.split('\t')
            if len(s) >= 8 and s[7]:
                staro[(s[1], s[0])] = s[7]
    if oznake:
        staro.update(oznake)
    cist = lambda s: re.sub(r'[\t\r\n]+', ' ', s or '').strip()
    redovi = ['sifra\tizdanje\tizvor\tpodgrupa\tpodrucje\tpitanje\todgovori_top20\toznaka']
    for x in p:
        top = '; '.join(cist(o[0]) for o in (x['odg'] or [])[:20])
        redovi.append('\t'.join([x['code'], x['edition'], c['izvor'], x['untergruppe'] or '', x['bereich'] or '', cist(x['frage']), top,
                                 staro.get((x['edition'], x['code']), '')]))
    f.write_text('\n'.join(redovi) + '\n', encoding='utf-8')
    return f


def sve_igre():
    """Sve igre koje imaju pitanja: KO (en-GB) + svaka IR regija + svaka zemlja (razina iz baze)."""
    r = upit("select distinct razina from public.katalog_fragen where razina is not null and aktiv order by 1")
    out = []
    for x in r:
        rz = x['razina']
        if rz == 'ko':
            out.append(('ko', 'KO'))
        elif rz.startswith('ir:'):
            out.append(('ir', rz[3:].removeprefix('IR-')))
        elif rz.startswith('nac:'):
            out.append(('nac', rz[4:]))
    return out


def k_registar(args):
    """Registar tema iz baze: content/izdanja/registar/<igra>.tsv (oznake tema ostaju)."""
    igre = sve_igre() if not args or args[0] == 'sve' else [(args[0], args[1])]
    n = 0
    for rz, ig in igre:
        c = igra_cfg(rz, ig, opt(args, '--izvor') if len(igre) == 1 else None)
        p = pitanja_igre(c, top=20)
        f = registar_pisi(c, p)
        n += len(p)
        print(f'{c["igra"]:12} {c["izvor"]:12} {len(p):5} pitanja → {f.name}')
    print(f'Ukupno {n} pitanja u {len(igre)} igara.')


# ================================================================ 97-03 – oznake tema registra (Haiku Batch)

OZNAKE_SUSTAV = """You label quiz questions with a short TOPIC so that questions can be compared across languages and editions.
For each question (any language) write one topic label of 2–5 English words that names WHAT the answers are,
e.g. "rivers of the country", "TV quiz hosts", "kitchen utensils", "Italian pasta shapes".
Same topic → same label (use the same words for questions that ask for the same kind of thing). No country name unless the topic is bound to it.
Output: one line per question, exactly «code<TAB>label», same order, nothing else."""


def oznake_zahtjevi():
    req = []
    for f in sorted(REGISTAR.glob('*.tsv')):
        redovi = [r.split('\t') for r in f.read_text(encoding='utf-8').splitlines()[1:] if r.strip()]
        bez = [s for s in redovi if len(s) < 8 or not s[7]]
        for i in range(0, len(bez), 120):
            dio = bez[i:i + 120]
            txt = '\n'.join(f'{s[1]}|{s[0]}\t{s[5]}\t{"; ".join(s[6].split("; ")[:8])}' for s in dio)
            req.append({'custom_id': re.sub(r'[^a-zA-Z0-9_-]', '_', f'{f.stem}__{i // 120 + 1:02d}')[:64],
                        'params': {'model': MODEL, 'max_tokens': 30 * len(dio) + 400, 'thinking': {'type': 'disabled'},
                                   'system': OZNAKE_SUSTAV, 'messages': [{'role': 'user', 'content': txt}]}})
    return req


def k_oznake(args):
    d = REGISTAR
    (d / 'batch').mkdir(parents=True, exist_ok=True)
    req = oznake_zahtjevi()
    if not req:
        print('Sve oznake postoje (ili registar prazan – prvo `registar sve`).'); return
    n = sum(r['params']['messages'][0]['content'].count('\n') + 1 for r in req)
    tu, ti, usd = procjena(req, izlaz_po_zahtjevu=None, izlaz_omjer=None)
    ti = 22 * n
    usd = tu / 1e6 * CIJENA[0] + ti / 1e6 * CIJENA[1]
    print(f'{n} pitanja bez oznake u {len(list(d.glob("*.tsv")))} igara')
    batch_posalji(d, 'oznake', req, args, tu, ti, usd)


def k_oznake_spoji():
    d = REGISTAR
    # redoslijed pitanja po zahtjevu (Haiku ponekad izostavi „izdanje|šifra“ i napiše samo „03<TAB>oznaka“ – tada po redoslijedu)
    poredak = {}
    for zf in sorted((d / 'batch').glob('zahtjevi_oznake_*.jsonl')):
        for red in zf.read_text(encoding='utf-8').splitlines():
            r = json.loads(red)
            poredak[r['custom_id']] = [tuple(x.split('\t')[0].split('|', 1)) for x in r['params']['messages'][0]['content'].splitlines()]
    ozn, po_redu = {}, 0
    for f in (d / 'izlaz').glob('*.txt'):
        igra = f.stem.split('__')[0]
        redovi = [r.strip().split('\t') for r in f.read_text(encoding='utf-8').splitlines() if '\t' in r]
        bez_sifre = [s for s in redovi if '|' not in s[0]]
        if bez_sifre and len(redovi) == len(poredak.get(f.stem, [])):
            for (ed, kod), s in zip(poredak[f.stem], redovi):
                ozn.setdefault(igra, {})[(ed, kod)] = s[-1].strip()[:80]
            po_redu += len(redovi)
            continue
        for s in redovi:
            if len(s) >= 2 and '|' in s[0]:
                ed, kod = s[0].split('|', 1)
                ozn.setdefault(igra, {})[(ed.strip(), kod.strip())] = s[1].strip()[:80]
    if po_redu:
        print(f'{po_redu} oznaka upareno po redoslijedu (izlaz bez šifre)')
    n = fali = 0
    for f in sorted(d.glob('*.tsv')):
        redovi = f.read_text(encoding='utf-8').splitlines()
        o = ozn.get(re.sub(r'[^a-zA-Z0-9_-]', '_', f.stem), {})
        out = [redovi[0]]
        for r in redovi[1:]:
            s = r.split('\t')
            while len(s) < 8:
                s.append('')
            if not s[7] and (s[1], s[0]) in o:
                s[7] = o[(s[1], s[0])]; n += 1
            fali += not s[7]
            out.append('\t'.join(s))
        f.write_text('\n'.join(out) + '\n', encoding='utf-8')
    print(f'Upisano {n} oznaka; bez oznake još {fali}.')


# ================================================================ 2 – teme iz banke (97-04)

BANKA = IZDANJA / 'banka'
CILJ_TEZINE = {'L': 16, 'M': 6, 'S': 4}           # od 26 kandidata po području; manjak S/M nadoknađuje L/M (S je ionako procjena)


def k_teme(ed, c, d, a):
    """banka/banka_<razina>.tsv → izvor/teme.json {podgrupa: ["tema – granice", …]}, KANDIDATA_PO_PODRUCJU po području.
    Teme drugih izdanja (banka/iskoristeno.tsv) se preskaču; isto izdanje smije istu temu za više IR / nac igara (predložak)."""
    g = citaj(d / 'izvor' / 'grupe.json') or sys.exit('Prvo korak izvoz')
    p = citaj(d / 'izvor' / 'pitanja.json', [])
    redovi = [r.split('\t') for r in (BANKA / f'banka_{c["razina"]}.tsv').read_text(encoding='utf-8').splitlines()[1:] if r.strip()]
    isk_f = BANKA / 'iskoristeno.tsv'
    isk = [r.split('\t') for r in isk_f.read_text(encoding='utf-8').splitlines()[1:]] if isk_f.exists() else []
    zauzeto = {(r[0], r[1]) for r in isk if len(r) >= 3 and r[2] != ed}
    # dopuna (--pod dopuna + izvor/manjak.json {područje: broj tema}): samo područja s manjkom, bez tema koje je igra već dobila u ovom izdanju
    manjak = citaj(d / 'izvor' / 'manjak.json') if d.name.startswith('dopuna') else None
    if manjak is not None:
        zauzeto |= {(r[0], r[1]) for r in isk if len(r) >= 4 and r[2] == ed and r[3] == c['igra']}
    else:
        isk = [r for r in isk if not (len(r) >= 4 and r[2] == ed and r[3] == c['igra'])]
    zamjena = {'ir': ('{REGION}', c['opis']), 'nac': ('{COUNTRY}', c['opis'].split(' (')[0])}.get(c['razina'])
    rng = random.Random(f'{ed}-{c["igra"]}')
    teme, novo, zbroj = {}, [], {}
    for b in BEREICHE:
        sl = [r for r in redovi if r[0] == b and (c['razina'], r[2]) not in zauzeto and r[1] in g]
        rng.shuffle(sl)
        broj = {k: sum(1 for x in p if x['untergruppe'] == k) for k in g if g[k]['bereich'] == b}
        uzeto, cilj = [], dict(CILJ_TEZINE)
        koliko = int(opt(a, '--kandidata', KANDIDATA_PO_PODRUCJU)) if manjak is None else manjak.get(b, 0)   # 18. 12.: nac --kandidata 40 (sigurnih 20 dana)
        # krug po podgrupama (najmanje postojećih prvo), unutar podgrupe tema najpotrebnije težine
        while len(uzeto) < koliko and sl:
            pomak = False
            for k in sorted(broj, key=lambda k: (sum(1 for r in uzeto if r[1] == k), broj[k])):
                kand = [r for r in sl if r[1] == k]
                if not kand:
                    continue
                kand.sort(key=lambda r: -cilj.get(r[4], 0))
                r = kand[0]; sl.remove(r); uzeto.append(r); cilj[r[4]] = cilj.get(r[4], 0) - 1; pomak = True
                break
            if not pomak:
                break
        for r in uzeto:
            t = r[2].replace(*zamjena) if zamjena else r[2]
            gr = r[3].replace(*zamjena) if zamjena else r[3]
            teme.setdefault(r[1], []).append(f'{t} – {gr}' if gr else t)
            novo.append([c['razina'], r[2], ed, c['igra']])
        zbroj[b] = (len(uzeto), {k: sum(1 for r in uzeto if r[4] == k) for k in 'LMS'})
    pisi(d / 'izvor' / 'teme.json', teme)
    isk_f.write_text('razina\ttema\tizdanje\tigra\n' + ''.join('\t'.join(r) + '\n' for r in isk + novo), encoding='utf-8')
    red = '\n'.join(f'| {b} | {n} | {t["L"]} / {t["M"]} / {t["S"]} |' for b, (n, t) in zbroj.items())
    readme(d, 'Korak 2 – teme iz banke', f'{sum(n for n, _ in zbroj.values())} tema (`izvor/teme.json`, zapis u `banka/iskoristeno.tsv`).\n\n'
           '| Područje | Tema | L / M / S |\n|---|---|---|\n' + red)
    for b, (n, t) in zbroj.items():
        print(f'{b:13} {n:3}  L {t["L"]} M {t["M"]} S {t["S"]}')


# ================================================================ 3 – pisanje (Haiku Batch)

def opseg(c):
    if c['razina'] == 'ko':
        return ('the WHOLE continent game "Europe and the Americas": questions must work for players from every European and American country '
                'in every language – never about one country, region or language. Answers come from all of Europe and both Americas.')
    if c.get('opseg'):
        return c['opseg']
    if c.get('drzave'):
        return (f'the regional league "{c["opis"]}" (states/provinces: {c["drzave"]}). Questions are valid for the WHOLE region – never only one state or city. '
                'Regional answers come from several states of the region.')
    if c['razina'] == 'ir':
        return (f'the Interrail league "{c["opis"]}" (countries: {", ".join(c["zemlje"])}). Questions are valid for the WHOLE region – never '
                'only one country – and not bound to one language. Answers come from several countries of the region.')
    return (f'the national game of {c["opis"]}. Questions are about THIS country only – things everybody in {c["opis"]} knows. Narrow, local '
            'topics are welcome; a German, French or American player would NOT give the same answers.')


def k_pisanje(ed, c, d, a):
    u = (UPUTE / 'pisanje.md').read_text(encoding='utf-8')
    sustav = u.replace('{OPSEG}', opseg(c)).replace('{JEZIK}', c['jezik_naziv'])
    g = citaj(d / 'izvor' / 'grupe.json') or sys.exit('Prvo korak izvoz')
    p = citaj(d / 'izvor' / 'pitanja.json', [])
    teme = citaj(d / 'izvor' / 'teme.json', {})          # korak 2 (banka tema, A / B / VAN): {podgrupa: [tema, …]}
    reg = {}
    f = REGISTAR / f'{c["igra"]}.tsv'
    if f.exists():
        for s in (r.split('\t') for r in f.read_text(encoding='utf-8').splitlines()[1:]):
            if len(s) >= 8 and s[7]:
                reg.setdefault(s[3], set()).add(s[7])
    samo = set(opt(a, '--podgrupe', '').split(',')) - {''}
    req = []
    for b in BEREICHE:
        pod = sorted(k for k, v in g.items() if v['bereich'] == b)
        if not pod:
            continue
        osnova, ostatak = divmod(KANDIDATA_PO_PODRUCJU, len(pod))
        # podgrupe s manje postojećih pitanja dobivaju ostatak
        red = sorted(pod, key=lambda k: sum(1 for x in p if x['untergruppe'] == k))
        iz_banke = any(teme.get(k) for k in pod)          # korak 2: područje s temama iz banke piše točno te teme
        if d.name.startswith('dopuna') and not iz_banke:            # dopuna: samo područja s manjkom
            continue
        for i, k in enumerate(red):
            n = len(teme.get(k, [])) if iz_banke else osnova + (1 if i < ostatak else 0)
            if n == 0 or (samo and k not in samo):
                continue
            postoji = sorted({x['frage'] for x in p if x['untergruppe'] == k and x['frage']})
            txt = (f'Subgroup {k}: {g[k]["name"]} (area: {b})\nWrite exactly {n} new question(s).\n\n'
                   'Questions that ALREADY EXIST in this game (do not repeat them, not even reworded):\n'
                   + ('\n'.join(f'- {q}' for q in postoji) if postoji else '- (none)')
                   + ('\n\nTopics already used (do not repeat): ' + '; '.join(sorted(reg[k])) if reg.get(k) else '')
                   + ('\n\nWrite exactly ONE question for EACH of these topics (topic – limits), in this order:\n'
                      + '\n'.join(f'- {t}' for t in teme[k]) if teme.get(k) else ''))
            req.append({'custom_id': f'p__{k.replace(".", "_")}',
                        'params': {'model': MODEL, 'max_tokens': 64000, 'output_config': {'effort': 'high'}, 'system': sustav,
                                   'messages': [{'role': 'user', 'content': txt}]}})
    tu, ti, usd = procjena(req, izlaz_po_zahtjevu=None)
    ti = sum(int(re.search(r'exactly (\d+)', r['params']['messages'][0]['content']).group(1)) for r in req) * 2500  # ≈ 2.500 izlaznih tokena po pitanju (liste bez granice)
    usd = tu / 1e6 * CIJENA[0] + ti / 1e6 * CIJENA[1]
    batch_posalji(d, f'pisanje_{c["igra"]}', req, a, tu, ti, usd)


def k_kandidati(ed, c, d, a):
    """Izlaz pisanja → kandidati/kandidati.json (format kao _tmp/ir_regije: Q-redak + odgovori s poznatošću 1–5 i J)."""
    out = []
    for f in sorted((d / 'izlaz').glob('p__*.txt')):
        pod = f.stem[3:].replace('_', '.')
        q = None
        for red in f.read_text(encoding='utf-8').splitlines():
            if not red.strip() or red.startswith('```'):
                continue
            s = red.split('\t')
            if s[0] == 'Q':
                q = {'id': f'{"D" + d.name[6:] if d.name.startswith("dopuna") else "K"}{pod.replace(".", "")}_{sum(1 for x in out if x["untergruppe"] == pod) + 1:02d}', 'untergruppe': pod,
                     'frage': s[2].strip() if len(s) > 2 else '', 'grenzen': s[3].strip() if len(s) > 3 else '', 'antworten': []}
                out.append(q)
            elif q is not None and s[0].strip():
                try:
                    b = int((s[2] if len(s) > 2 else '').strip() or 0)
                except ValueError:
                    b = 0
                ime = s[0].strip()[:200]
                q['antworten'].append({'name': ime, 'aliase': [x.strip() for x in (s[1] if len(s) > 1 else '').split(';') if x.strip() and x.strip() != ime],
                                       'b': max(0, min(5, b)), 'j': len(s) > 3 and s[3].strip().upper() == 'J'})
    pisi(d / 'kandidati' / 'kandidati.json', out)
    readme(d, 'Korak 3 – kandidati', f'{len(out)} kandidata, {sum(len(x["antworten"]) for x in out)} odgovora.')
    print(f'{len(out)} kandidata → kandidati/kandidati.json')


# ================================================================ 4 – strojna provjera (mreža 2)

def pismo_ok(tekst, jez):
    slova = [ch for ch in tekst if ch.isalpha()]
    if not slova:
        return True
    trazi = PISMO.get(jez, 'lat')
    def pis(ch):
        o = ord(ch)
        if 0x0400 <= o <= 0x04FF: return 'cyr'
        if 0x0370 <= o <= 0x03FF or 0x1F00 <= o <= 0x1FFF: return 'grc'
        if 0x10A0 <= o <= 0x10FF: return 'geo'
        if 0x0530 <= o <= 0x058F: return 'arm'
        return 'lat' if o < 0x0250 or 0x1E00 <= o <= 0x1EFF else 'ost'
    return sum(1 for ch in slova if pis(ch) == trazi) / len(slova) >= 0.8


def preklapanje(a, b):
    a, b = set(a), set(b)
    return len(a & b) / max(1, min(len(a), len(b))) if a and b else 0.0


def j2(ant):
    """Točno 2 rakete: zadržava označene, inače poznate (stupanj ≤ 3) koje nisu najočitije."""
    j = [x for x in ant if x.get('j')][:2]
    for x in sorted((x for x in ant if not x.get('j')), key=lambda x: -x.get('b', 0) if x.get('b', 0) <= 3 else -1):
        if len(j) >= 2:
            break
        j.append(x)
    for x in ant:
        x['j'] = any(x is y for y in j)
    return ant


def k_provjera(ed, c, d, a):
    kand = faza(d, 'kandidati')
    post = citaj(d / 'izvor' / 'pitanja.json', [])
    tekst_post = {norm_pitanje(x['frage']): x['code'] for x in post if x['frage']}
    liste_post = [(x['code'], [norm(o[0]) for o in (x['odg'] or [])[:30]]) for x in post]
    ok, sumnja, van = [], [], []
    vid_kand = []
    for q in kand:
        razlog = []
        # format, dupli odgovori, pismo
        vid, ant = set(), []
        for x in q['antworten']:
            k = norm(x['name'])
            if k and k not in vid:
                vid.add(k); ant.append(x)
        q['antworten'] = j2(ant)
        if not q['frage'] or not q['antworten']:
            razlog.append('prazno')
        if len(q['antworten']) < 10 and c['razina'] != 'nac':
            razlog.append(f'malo odgovora ({len(q["antworten"])})')
        if not pismo_ok(q['frage'] + ' ' + ' '.join(x['name'] for x in q['antworten'][:20]), c['jezik']):
            razlog.append('pismo / jezik')
        # mreža 2: tekst i preklapanje odgovora prema igri i prema ranijim kandidatima
        top = [norm(x['name']) for x in sorted(q['antworten'], key=lambda x: -x.get('b', 0))[:30]]
        n = norm_pitanje(q['frage'])
        if n in tekst_post:
            razlog.append(f'isti tekst kao {tekst_post[n]}')
        naj = max(((preklapanje(top, l), kod) for kod, l in liste_post), default=(0, ''))
        najk = max(((preklapanje(top, l), kid) for kid, l in vid_kand), default=(0, ''))
        if naj[0] >= 0.5:
            razlog.append(f'isto pitanje kao {naj[1]} (preklapanje {naj[0]:.2f})')
        if najk[0] >= 0.5:
            razlog.append(f'isto kao kandidat {najk[1]} ({najk[0]:.2f})')
        q['provjera'] = {'preklapanje': round(naj[0], 2), 'sa': naj[1], 'kandidat': round(najk[0], 2), 'sa_kandidatom': najk[1]}
        if razlog and not (razlog == [f'malo odgovora ({len(q["antworten"])})'] and len(q['antworten']) >= 5):
            q['izbaceno'] = '; '.join(razlog); van.append(q); continue
        vid_kand.append((q['id'], top))
        if max(naj[0], najk[0]) >= 0.3 or razlog:
            q['sumnjivo'] = '; '.join(razlog) or f'preklapanje {max(naj[0], najk[0]):.2f}'
            sumnja.append(q)
        ok.append(q)
    pisi(d / 'kandidati' / 'provjereno.json', ok)
    pisi(d / 'pregled' / 'izbaceno_strojno.json', van)
    (d / 'pregled' / 'sumnjivo.tsv').write_text(
        'id\tpitanje\tzasto\tsa\n' + '\n'.join(f'{q["id"]}\t{q["frage"]}\t{q["sumnjivo"]}\t{q["provjera"]["sa"] or q["provjera"]["sa_kandidatom"]}'
                                              for q in sumnja) + '\n', encoding='utf-8')
    readme(d, 'Korak 4 – strojna provjera', f'{len(kand)} kandidata → **{len(ok)} dalje** ({len(sumnja)} sumnjivih u pregled), {len(van)} izbačeno '
           '(`pregled/izbaceno_strojno.json`).')
    print(f'{len(ok)} dalje ({len(sumnja)} sumnjivo), {len(van)} izbačeno')


# ================================================================ 5, 6 – pregled i dugi rep (Sonnet agenti iz pretplate)

def k_pregled_paketi(ed, c, d, a):
    """Paketi za Sonnet agente: pregled/ulaz_NN.md (≈ 20 pitanja); agent piše pregled/izlaz_NN.json alatom Write."""
    kand = faza(d, 'provjereno')
    u = (UPUTE / 'pregled.md').read_text(encoding='utf-8').replace('{OPSEG}', opseg(c)).replace('{JEZIK}', c['jezik_naziv'])
    for f in (d / 'pregled').glob('ulaz_*.md'):
        f.unlink()
    for i in range(0, len(kand), 20):
        dio = kand[i:i + 20]
        t = u.replace('{IZLAZ}', str(d / 'pregled' / f'izlaz_{i // 20 + 1:02d}.json')) + '\n\n## Pitanja\n\n' + '\n\n'.join(
            f'### {q["id"]} – {q["frage"]}\nGranice: {q["grenzen"]}\n' + (f'Sumnjivo: {q["sumnjivo"]}\n' if q.get('sumnjivo') else '')
            + 'Odgovori: ' + '; '.join(f'{x["name"]}{" 🚀" if x["j"] else ""}' for x in q['antworten']) for q in dio)
        (d / 'pregled' / f'ulaz_{i // 20 + 1:02d}.md').write_text(t, encoding='utf-8')
    print(f'{(len(kand) + 19) // 20} paketa → pregled/ulaz_NN.md')


def k_pregled_spoji(ed, c, d, a):
    """pregled/izlaz_NN.json: {"izbaci": {id: razlog}, "odgovori_van": {id: [naziv…]}, "rakete": {id: [naziv, naziv]}} → pregledano.json"""
    kand = faza(d, 'provjereno')
    izb, van_o, rak, tekst, gran = {}, {}, {}, {}, {}
    for f in sorted((d / 'pregled').glob('izlaz_*.json')):
        o = citaj(f, {})
        izb.update(o.get('izbaci', {})); van_o.update(o.get('odgovori_van', {})); rak.update(o.get('rakete', {})); tekst.update(o.get('pitanje', {})); gran.update(o.get('granice', {}))
    out = []
    for q in kand:
        if q['id'] in izb:
            continue
        q['frage'], q['grenzen'] = tekst.get(q['id'], q['frage']), gran.get(q['id'], q['grenzen'])      # 27. 12.: pregled smije skratiti pitanje / granice
        maknuti = {norm(x) for x in van_o.get(q['id'], [])}
        q['antworten'] = [x for x in q['antworten'] if norm(x['name']) not in maknuti]
        if q['id'] in rak:
            r = {norm(x) for x in rak[q['id']]}
            for x in q['antworten']:
                x['j'] = norm(x['name']) in r
        q['antworten'] = j2(q['antworten'])
        out.append(q)
    pisi(d / 'kandidati' / 'pregledano.json', out)
    readme(d, 'Korak 5 – pregled', f'{len(kand)} → **{len(out)}** (izbačeno {len(izb)}; odgovora maknuto {sum(len(v) for v in van_o.values())}).')
    print(f'{len(out)} nakon pregleda (izbačeno {len(izb)})')


def k_dugi_rep_paketi(ed, c, d, a):
    """Paketi za dugi rep (Sonnet agenti): dugi_rep/ulaz_NN.md; agent piše dugi_rep/izlaz/<id>.txt – redak „naziv|alias|alias|stupanj“."""
    kand = faza(d, 'pregledano')
    dr = d / 'dugi_rep'
    (dr / 'izlaz').mkdir(parents=True, exist_ok=True)
    u = (UPUTE / 'dugi_rep.md').read_text(encoding='utf-8').replace('{OPSEG}', opseg(c)).replace('{JEZIK}', c['jezik_naziv'])
    for i in range(0, len(kand), 20):
        dio = kand[i:i + 20]
        t = u.replace('{IZLAZ}', str(dr / 'izlaz')) + '\n\n## Pitanja\n\n' + '\n\n'.join(
            f'### {q["id"]} – {q["frage"]}\nGranice: {q["grenzen"]}\nPostojeći odgovori ({len(q["antworten"])}): '
            + '; '.join(x['name'] for x in q['antworten']) for q in dio)
        (dr / f'ulaz_{i // 20 + 1:02d}.md').write_text(t, encoding='utf-8')
    print(f'{(len(kand) + 19) // 20} paketa → dugi_rep/ulaz_NN.md')


def k_dugi_rep_spoji(ed, c, d, a):
    kand = faza(d, 'pregledano')
    dr = d / 'dugi_rep' / 'izlaz'
    novo = 0
    for q in kand:
        f = dr / f'{q["id"]}.txt'
        if not f.exists():
            continue
        zauz = {norm(y) for x in q['antworten'] for y in [x['name']] + x['aliase']}
        for red in f.read_text(encoding='utf-8').splitlines():
            s = [y.strip() for y in red.split('|')]
            if not s or not s[0] or s[0].startswith('#'):
                continue
            b = int(s[-1]) if len(s) > 1 and re.fullmatch(r'[0-5]', s[-1]) else 1
            oblici = [y for y in (s[:-1] if len(s) > 1 and re.fullmatch(r'[0-5]', s[-1]) else s) if y]
            if b == 0 or not oblici:
                continue          # stupanj 0 = agent sam označio „već postoji / sumnjivo“
            if any(norm(y) in zauz for y in oblici):
                continue          # aliasi postojećim odgovorima se NE dodaju automatski (krivo podudaranje)
            for y in oblici:
                zauz.add(norm(y))
            q['antworten'].append({'name': oblici[0][:200], 'aliase': oblici[1:], 'b': b, 'j': False, 'dugi_rep': True})
            novo += 1
    pisi(d / 'kandidati' / 'dopunjeno.json', kand)
    readme(d, 'Korak 6 – dugi rep', f'{novo} novih odgovora; ukupno {sum(len(q["antworten"]) for q in kand)}.')
    print(f'{novo} novih odgovora → kandidati/dopunjeno.json')


# ================================================================ 7 – poznatost (KO, IR linearno; Haiku Batch, 3 prolaza)

POZNATOST = """You know everyday knowledge and popular culture of the players very well: {PODRUCJE}.
For a quiz: for the given question, 100 adults freely write down every answer that comes to mind (a few minutes).
For EACH answer in the list, estimate what percentage of these 100 people would write exactly that answer.
- Scale 0 to 100. Obvious, very well-known answers: 50–95. Known to many: 10–50. Known to few: 1–10. Only for experts or very rare: below 1, in steps of 0.1. Never negative.
- Rate each answer on its own (the sum does NOT have to be 100). Think of ordinary people, not experts. A correct but unknown answer gets a low value.
The answers are in {JEZIK}.
Format: one line per answer, exactly «number<TAB>percentage», in the same order, no other text. Use a dot as decimal separator."""


def k_poznatost(ed, c, d, a):
    kand = faza(d, 'dopunjeno')
    pod = {'ko': 'all of Europe and both Americas', 'ir': f'the region {c["opis"]} ({", ".join(c["zemlje"])})',
           'nac': c['opis']}[c['razina']]
    sus = POZNATOST.replace('{PODRUCJE}', pod).replace('{JEZIK}', c['jezik_naziv'])
    req = []
    for q in kand:
        for k in range(0, len(q['antworten']), 250):
            dio = q['antworten'][k:k + 250]
            txt = f'Question: {q["frage"]}\nLimits: {q["grenzen"]}\n\n' + '\n'.join(f'{i + 1}\t{x["name"]}' for i, x in enumerate(dio))
            for pr in range(3):
                req.append({'custom_id': f'z__{q["id"]}__{k // 250}__{pr}',
                            'params': {'model': MODEL, 'max_tokens': 8 * len(dio) + 300, 'thinking': {'type': 'disabled'}, 'system': sus,
                                       'messages': [{'role': 'user', 'content': txt}]}})
    tu, ti, usd = procjena(req)
    ti = sum(r['params']['max_tokens'] - 300 for r in req) * 0.8
    usd = tu / 1e6 * CIJENA[0] + ti / 1e6 * CIJENA[1]
    batch_posalji(d, f'poznatost_{c["igra"]}', req, a, tu, ti, usd, izlaz='izlaz_poznatost')


def k_poznatost_spoji(ed, c, d, a):
    kand = faza(d, 'dopunjeno')
    rupe = 0
    for q in kand:
        for k in range(0, len(q['antworten']), 250):
            dio = q['antworten'][k:k + 250]
            vr = [[] for _ in dio]
            for pr in range(3):
                f = d / 'izlaz_poznatost' / f'z__{q["id"]}__{k // 250}__{pr}.txt'
                if not f.exists():
                    continue
                for red in f.read_text(encoding='utf-8').splitlines():
                    m = re.match(r'\s*(\d+)\b.*?[\s|:;]([\d]+(?:[.,]\d+)?)\s*%?\s*$', red)
                    if m and 0 < int(m.group(1)) <= len(dio):
                        vr[int(m.group(1)) - 1].append(min(100.0, float(m.group(2).replace(',', '.'))))
            for x, v in zip(dio, vr):
                if v:
                    x['pv'] = round(400 + 1000 * statistics.median(v))
                else:
                    rupe += 1
    pisi(d / 'kandidati' / 'poznatost.json', kand)
    readme(d, 'Korak 7 – poznatost', f'pv = 400 + 1000 × medijan %; rupa (bez procjene, pv iz stupnja 1–5): {rupe}.')
    print(f'poznatost upisana; rupa {rupe} → kandidati/poznatost.json')


# ================================================================ 8 – odabir po matrici

def sifre(ed, c, d, q):
    """Šifre ed_04+: KO GG.PP.30–69 (slobodno u SVIM izvorima), IR nastavak bloka regije, nac GG.PP.<ISO><NN>. Nikad stara šifra."""
    pods = sorted({x['untergruppe'] for x in q})
    if not pods:
        return
    r = upit("select f.untergruppe, f.code, f.zielgruppe, f.razina from public.katalog_fragen f where f.untergruppe in ("
             + ', '.join(lit(p) for p in pods) + ')')
    if c['razina'] == 'ir':                            # 27. 12.: i šifre drugih IR regija koje su odabrane, a još nisu u bazi (zato odabir ide redom, regija po regija)
        isto = {}                                      # isto pitanje (isti jezik, ista podgrupa) = ista šifra i u drugoj regiji
        u_bazi = {x['code'] for x in r}
        for f in sorted(d.parent.glob('ir-*/final/*.json')):
            if f.parent.parent == d or f.name == 'rezerva.json':
                continue
            for x in citaj(f):
                isto.setdefault((x['untergruppe'], f.stem, x['frage'].strip().casefold()), x['code'])
                if x['untergruppe'] in pods and x['code'] not in u_bazi:
                    u_bazi.add(x['code']); r.append({'untergruppe': x['untergruppe'], 'code': x['code'], 'zielgruppe': f.parent.parent.name, 'razina': 'ir'})
    sve = {}
    for x in r:
        sve.setdefault(x['untergruppe'], []).append(x)
    zauz = {x['code'] for x in r}
    uzete = set()
    for p in pods:
        moji = [x for x in q if x['untergruppe'] == p]
        if c['razina'] == 'ko':
            br = [int(x['code'].split('.')[2]) for x in sve.get(p, []) if re.fullmatch(r'\d+', x['code'].split('.')[2])
                  and 30 <= int(x['code'].split('.')[2]) <= 69]
            n = max(br, default=29) + 1
            for x in moji:
                while f'{p}.{n:02d}' in zauz:
                    n += 1
                if n > 69:
                    sys.exit(f'KO blok 30–69 pun u {p}')
                x['code'] = f'{p}.{n:02d}'; zauz.add(x['code']); n += 1
        elif c['razina'] == 'ir':
            vlastiti = [int(x['code'].split('.')[2]) for x in sve.get(p, []) if x['zielgruppe'] == c['izvor'] and x['code'].split('.')[2].isdigit()]
            svi = [int(x['code'].split('.')[2]) for x in sve.get(p, []) if x['code'].split('.')[2].isdigit()]
            n = max(vlastiti, default=max(svi + [69])) + 1
            for x in [x for x in moji if x['id'][0] == 'S' and x.get('code')]:   # 28. 12.: zajedničko IR pitanje (S…) zadržava šifru iz europskih regija
                if any(y['code'] == x['code'] and y['zielgruppe'] == c['izvor'] for y in sve.get(p, [])):
                    sys.exit(f"Šifra {x['code']} već postoji u {c['izvor']}")
                moji.remove(x); uzete.add(x['code'])
            for x in list(moji):
                k = isto.get((p, c['jezik'], x['frage'].strip().casefold()))
                if k and k not in uzete:
                    x['code'] = k; uzete.add(k); moji.remove(x)
            for x in moji:
                if f'{p}.{n}' in zauz:
                    n = max(int(k.split('.')[2]) for k in zauz if k.startswith(p + '.') and k.split('.')[2].isdigit()) + 1
                x['code'] = f'{p}.{n}'; zauz.add(x['code']); n += 1
        else:
            iso = c['gebiet']
            br = [int(m.group(1)) for x in sve.get(p, []) for m in [re.fullmatch(iso + r'(\d+)', x['code'].split('.')[2])] if m]
            n = max(br, default=0) + 1
            for x in moji:
                while f'{p}.{iso}{n:02d}' in zauz:
                    n += 1
                x['code'] = f'{p}.{iso}{n:02d}'; zauz.add(x['code']); n += 1


def tezina_podrucja(uzeto):
    """Rang lakoće unutar područja 5 : 2 : 1 → [(pitanje, težina)]."""
    n = len(uzeto)
    n_s = round(n * UDIO[2] / sum(UDIO)) if n >= 8 else max(0, n // 8)
    n_m = round(n * UDIO[1] / sum(UDIO))
    return [(q, 'leicht' if i < n - n_m - n_s else 'mittel' if i < n - n_s else 'schwer')
            for i, q in enumerate(sorted(uzeto, key=lambda q: q['_lak'], reverse=True))]


def duge_prvo(kand):
    """Odabir (22. 12.): po području najprije duge liste (ravnomjerno po podgrupama), kratke (≤ 12) redom u područje s najvećim manjkom.
    Generator dnevno pušta najviše jednu kratku listu, pa ih se drži malo. Proba veličine i broj kratkih, uzima najviše dana (najmanje u 50 izvlačenja)."""
    def krug(pool, n, vec):
        cnt = {}
        for q in vec:
            cnt[q['untergruppe']] = cnt.get(q['untergruppe'], 0) + 1
        pool, out = sorted(pool, key=lambda q: -len(q['antworten'])), []
        while pool and len(out) < n:
            i = min(range(len(pool)), key=lambda i: cnt.get(pool[i]['untergruppe'], 0))
            q = pool.pop(i); out.append(q); cnt[q['untergruppe']] = cnt.get(q['untergruppe'], 0) + 1
        return out
    naj = None
    for po in (21, 22, 24, 27):
        for ku in (12, 16, 20, 24):
            uz = {b: krug([q for q in kand if q['bereich'] == b and not q['kurzliste']], po, []) for b in BEREICHE}
            kr = {b: [q for q in kand if q['bereich'] == b and q['kurzliste']] for b in BEREICHE}
            for _ in range(ku):
                m = [b for b in BEREICHE if kr[b] and len(uz[b]) < po]
                if not m:
                    break
                b = min(m, key=lambda b: len(uz[b]))
                q = krug(kr[b], 1, uz[b])[0]; kr[b] = [x for x in kr[b] if x is not q]; uz[b].append(q)
            lag = [{'bereich': b, 'schwierigkeit': t, 'untergruppe': q['untergruppe'], 'kurzliste': q['kurzliste']}
                   for b in BEREICHE for q, t in tezina_podrucja(uz[b])]
            kljuc = (simuliraj(lag, puta=50, najmanje=True), -po, -ku)
            if naj is None or kljuc > naj[0]:
                naj = (kljuc, uz, po)
    return naj[1], naj[2]


def k_odabir(ed, c, d, a):
    po = int(opt(a, '--po-podrucju', PO_PODRUCJU))      # 18. 12.: smije više od 21 po području (sigurnih 20 dana)
    kand = [q for q in faza(d) if q['id'] not in citaj(d / 'kandidati' / 'van_rucno.json', {})]   # 27. 12.: ručno izbačena pitanja
    g = citaj(d / 'izvor' / 'grupe.json') or grupe(ed)
    for q in kand:
        for x in q['antworten']:
            x.setdefault('pv', PV_IZ_STUPNJA.get(x.get('b', 1), 400))
        q['bereich'] = g.get(q['untergruppe'], {}).get('bereich')
        pvs = [x['pv'] for x in q['antworten']]
        q['leichtigkeit'] = leichtigkeit(pvs)
        q['_lak'] = lakoca(pvs)
        q['kurzliste'] = len(q['antworten']) <= 12
    izabrano, rezerva, manjak = [], [], {}
    kurz_ukupno = 0
    L, M, S = UDIO
    zadano = None
    if '--duge-prvo' in a:                              # 22. 12.: duge liste prve, kratke samo u područja s manjkom; proba više veličina
        zadano, po = duge_prvo([q for q in kand if len(q['antworten']) >= 5])   # manje od 5 odgovora nije za igru → rezerva
    for b in BEREICHE:
        pool = [q for q in kand if q['bereich'] == b]
        po_pod = {}
        for q in sorted(pool, key=lambda q: -len(q['antworten'])):
            po_pod.setdefault(q['untergruppe'], []).append(q)
        red = sorted(po_pod, key=lambda k: -len(po_pod[k]))
        uzeto, kurz = [], 0
        krug = 0
        while len(uzeto) < po and any(len(po_pod[k]) > krug for k in red):
            for k in red:
                if len(uzeto) >= po:
                    break
                if len(po_pod[k]) > krug:
                    q = po_pod[k][krug]
                    if q['kurzliste'] and (kurz >= 3 or kurz_ukupno >= 20):
                        continue
                    kurz += q['kurzliste']; kurz_ukupno += q['kurzliste']
                    uzeto.append(q)
            krug += 1
        if zadano is not None:
            uzeto = zadano[b]
            kurz_ukupno = sum(q['kurzliste'] for v in zadano.values() for q in v)
        if len(uzeto) < po:
            manjak[b] = po - len(uzeto)
        # težina: rang lakoće unutar područja, 5 : 2 : 1 (21 → 13 / 5 / 3)
        n = len(uzeto)
        n_s = round(n * S / sum(UDIO)) if n >= 8 else max(0, n // 8)
        n_m = round(n * M / sum(UDIO))
        n_l = n - n_m - n_s
        for i, q in enumerate(sorted(uzeto, key=lambda q: q['_lak'], reverse=True)):
            q['schwierigkeit'] = 'leicht' if i < n_l else 'mittel' if i < n_l + n_m else 'schwer'
        izabrano += uzeto
        rezerva += [q for q in pool if q not in uzeto]
    sifre(ed, c, d, izabrano)
    for q in izabrano + rezerva:
        q.pop('_lak', None)
        q['antworten'] = j2(q['antworten'])
    final = [{'code': q['code'], 'id': q['id'], 'gruppe': q['code'][:2], 'untergruppe': q['untergruppe'], 'bereich': q['bereich'],
              'schwierigkeit': q['schwierigkeit'], 'leichtigkeit': q['leichtigkeit'], 'kurzliste': q['kurzliste'],
              'frage': q['frage'], 'grenzen': q['grenzen'],
              'antworten': [{'nr': f'{i + 1:03d}', 'name': x['name'], 'aliase': x['aliase'], 'pv': x['pv'], 'j': x['j']}
                            for i, x in enumerate(sorted(q['antworten'], key=lambda x: -x['pv']))]}
             for q in sorted(izabrano, key=lambda q: q['code'])]
    ocisti_aliase(final)
    pisi(d / 'final' / f'{c["jezik"]}.json', final)
    pisi(d / 'final' / 'rezerva.json', rezerva)
    tab = '\n'.join(f'| {b} | ' + ' | '.join(str(sum(1 for q in final if q['bereich'] == b and q['schwierigkeit'] == s))
                                             for s in ('leicht', 'mittel', 'schwer'))
                    + f' | {sum(1 for q in final if q["bereich"] == b)} | {manjak.get(b, 0) or "–"} |' for b in BEREICHE)
    dani = simuliraj(final)
    najmanje = simuliraj(final, puta=50, najmanje=True)
    readme(d, 'Korak 8 – odabir po matrici', f'{len(final)} pitanja u izdanje, {len(rezerva)} u rezervu (`final/rezerva.json`), kratkih lista {kurz_ukupno}.\n\n'
           '| Područje | L | M | S | Ukupno | Fali |\n|---|---|---|---|---|---|\n' + tab
           + f'\n\nSimulacija generatora paketa (medijan 15 izvlačenja): **{dani} dana** bez ponavljanja (najmanje u 50 izvlačenja: {najmanje}).'
           + (f'\n\n**Manjak (O4, javiti Kresimiru):** {manjak}' if manjak else ''))
    print(f'{len(final)} u izdanje, {len(rezerva)} rezerva, simulacija {dani} dana (min {najmanje})' + (f', MANJAK {manjak}' if manjak else ''))


def simuliraj(final, puta=15, najmanje=False):
    """Python preslika pakete_erzeugen_jezik (8 područja, 1 S + 2 M + 5 L, jedna podgrupa dnevno, najviše jedna kratka lista)."""
    rez = []
    for s in range(puta):
        rnd = random.Random(s)
        pool = [{'b': q['bereich'], 's': q['schwierigkeit'], 'p': q['untergruppe'], 'k': q['kurzliste'], 'u': False} for q in final]
        dana = 0
        while True:
            ok = False
            for _ in range(40):
                sl = {}
                for x in pool:
                    if not x['u']:
                        t = sl.setdefault(x['b'], [0, 0, 0, 0]); t[3] += 1
                        t[{'leicht': 0, 'mittel': 1, 'schwer': 2}[x['s']]] += 1
                kand_s = [(v[2] / v[3] * (0.8 + 0.4 * rnd.random()), b) for b, v in sl.items() if v[2] > 0]
                if not kand_s:
                    break
                schwer = max(kand_s)[1]
                mit = sorted(((sl.get(b, [0, 0, 0, 0])[0] == 0, sl.get(b, [0, 0, 0, 1])[1] / max(sl.get(b, [0, 0, 0, 1])[3], 1) * (0.8 + 0.4 * rnd.random()), b)
                              for b in BEREICHE if b != schwer and sl.get(b, [0, 0, 0, 0])[1] > 0), reverse=True)[:2]
                if len(mit) < 2:
                    continue
                mittel = [m[2] for m in mit]
                paket, pods, kurz, ok = [], set(), False, True
                for b in BEREICHE:
                    st = 'schwer' if b == schwer else 'mittel' if b in mittel else 'leicht'
                    mog = [x for x in pool if not x['u'] and x['b'] == b and x['s'] == st and x['p'] not in pods and not (kurz and x['k'])]
                    if not mog:
                        ok = False; break
                    mog.sort(key=lambda x: (x['k'], rnd.random()))
                    x = mog[0]; paket.append(x); pods.add(x['p']); kurz = kurz or x['k']
                if ok:
                    break
            if not ok:
                break
            for x in paket:
                x['u'] = True
            dana += 1
        rez.append(dana)
    return min(rez) if najmanje else int(statistics.median(rez))


def k_simulacija(ed, c, d, a):
    f = d / 'final' / f'{c["jezik"]}.json'
    print(f'{simuliraj(citaj(f) or sys.exit("Nema final – prvo odabir"))} dana (medijan 15 izvlačenja)')


# ================================================================ 9 – prijevod (Haiku Batch, razmišljanje uključeno)

PRIJEVOD = """You translate quiz questions and answer lists from {IZVOR} into {CILJ} – for players of the game "{IGRA}".
Game: the player types one answer. Rules:
1. Translate question and limits naturally and briefly; every question starts with "{GLAGOL}".
2. Each answer: the name a speaker of this language really uses (places, brands, dishes: usual form in this language; otherwise the original).
   Aliases = other usual spellings in this language. No aliases in other languages. Write {CILJ} only – never leave the source language.
3. Add nothing, leave nothing out, keep the order. Every number exactly once.
Output (only this, tab between fields):
Q\t<code>\t<question>\t<limits>
<number>\t<name>\t<alias1; alias2>
"""


def glagol(izvor, jezik):
    r = upit(f"select split_part(t.frage, ' ', 1) g, count(*) n from public.katalog_fragen_text t where t.zielgruppe = {lit(izvor)} "
             f"and t.sprache = {lit(jezik)} and t.frage is not null group by 1 order by 2 desc limit 1")
    return r[0]['g'] if r else ''


def ciljevi(c, a):
    """Jezici prijevoda: --jez a,b (zadano: dodatni jezici izvora); za KO --izvori de-DE,fr-FR … (jezik izvora)."""
    if opt(a, '--izvori'):
        r = upit("select id, sprache from public.zielgruppen where id in (" + ', '.join(lit(x) for x in opt(a, '--izvori').split(',')) + ')')
        return [(x['sprache'], x['id']) for x in r]
    jez = opt(a, '--jez')
    return [(j, c['izvor']) for j in (jez.split(',') if jez else c['dodatni'])]


def k_prijevod(ed, c, d, a):
    final = citaj(d / 'final' / f'{c["jezik"]}.json') or sys.exit('Prvo odabir')
    nazivi = {x['kod']: x['naziv'] for x in upit('select kod, naziv from public.jezici')}
    req = []
    for j, izv in ciljevi(c, a):
        if j == c['jezik']:
            continue
        g = glagol(izv, j)
        sus = (PRIJEVOD.replace('{IZVOR}', c['jezik_naziv']).replace('{CILJ}', nazivi.get(j, j)).replace('{IGRA}', c['opis'])
               .replace('{GLAGOL}', g or '(the usual imperative of this language)'))
        for i in range(0, len(final), 6):
            dio = final[i:i + 6]
            txt = '\n\n'.join(f'Q\t{x["code"]}\t{x["frage"]}\t{x["grenzen"]}\n' +
                              '\n'.join(f'{y["nr"]}\t{y["name"]}\t{"; ".join(y["aliase"])}' for y in x['antworten']) for x in dio)
            req.append({'custom_id': f't__{j}__{i // 6 + 1:03d}',
                        'params': {'model': MODEL, 'max_tokens': 32000, 'output_config': {'effort': 'low'}, 'system': sus,
                                   'messages': [{'role': 'user', 'content': txt}]}})
    if not req:
        print('Nema jezika za prijevod.'); return
    tu, ti, usd = procjena(req, izlaz_omjer=1.6)    # razmišljanje troši izlaz (iskustvo APEN / V4)
    batch_posalji(d, f'prijevod_{c["igra"]}', req, a, tu, ti, usd, izlaz='izlaz_prijevod')


def k_prijevod_dopuna(ed, c, d, a):
    """Nakon prijevod-spoji: što je izostalo (prekid na max_tokens) – jedno pitanje po zahtjevu, samo odgovori bez prijevoda.
    Uputa jezika iz prvog slanja (batch/zahtjevi_prijevod_*); izlaz t__<j>__d<NNN>, prijevod-spoji ga nadopunjuje."""
    final = citaj(d / 'final' / f'{c["jezik"]}.json') or sys.exit('Prvo odabir')
    sustav = {}
    for zf in sorted((d / 'batch').glob(f'zahtjevi_prijevod_{c["igra"]}_*.jsonl')):
        for red in zf.read_text(encoding='utf-8').splitlines():
            r = json.loads(red); j = r['custom_id'].split('__')[1]
            if r['custom_id'].split('__')[2].isdigit():
                sustav.setdefault(j, r['params']['system'])
    req = []
    for j in sorted(sustav):
        gotovo = {x['code']: x for x in citaj(d / 'final' / f'{j}.json', [])}
        n = 0
        for x in final:
            g = gotovo.get(x['code'])
            imaju = {y['nr'] for y in g['antworten']} if g else set()
            fali = [y for y in x['antworten'] if y['nr'] not in imaju]
            if not fali:
                continue
            for i in range(0, len(fali), 120):
                n += 1
                txt = f'Q\t{x["code"]}\t{x["frage"]}\t{x["grenzen"]}\n' + '\n'.join(
                    f'{y["nr"]}\t{y["name"]}\t{"; ".join(y["aliase"])}' for y in fali[i:i + 120])
                req.append({'custom_id': f't__{j}__d{n:03d}',
                            'params': {'model': MODEL, 'max_tokens': 32000, 'output_config': {'effort': 'low'}, 'system': sustav[j],
                                       'messages': [{'role': 'user', 'content': txt}]}})
    if not req:
        print('Ništa ne nedostaje.'); return
    tu, ti, usd = procjena(req, izlaz_omjer=1.6)
    batch_posalji(d, f'prijevod_dopuna_{c["igra"]}', req, a, tu, ti, usd, izlaz='izlaz_prijevod')


def k_prijevod_spoji(ed, c, d, a):
    final = citaj(d / 'final' / f'{c["jezik"]}.json') or sys.exit('Prvo odabir')
    jezici = sorted({f.stem.split('__')[1] for f in (d / 'izlaz_prijevod').glob('t__*.txt')})
    for j in jezici:
        tr, q = {}, None
        for f in sorted((d / 'izlaz_prijevod').glob(f't__{j}__*.txt')):
            for red in f.read_text(encoding='utf-8').splitlines():
                s = red.split('\t')
                if s[0] == 'Q' and len(s) >= 3:
                    q = s[1].strip()   # dopuna (t__<j>__d…) nastavlja odgovore istog pitanja, ne briše ih
                    tr[q] = {'frage': s[2].strip(), 'grenzen': s[3].strip() if len(s) > 3 else '', 'a': tr.get(q, {}).get('a', {})}
                elif q and re.fullmatch(r'\d{3}', s[0].strip()) and len(s) >= 2 and s[1].strip():
                    tr[q]['a'][s[0].strip()] = {'name': s[1].strip()[:200], 'aliase': [x.strip() for x in (s[2] if len(s) > 2 else '').split(';') if x.strip()]}
        out, fq, fa, isto, krivo = [], [], 0, 0, []
        for x in final:
            t = tr.get(x['code'])
            if not t:
                fq.append(x['code']); continue
            ant = []
            for y in x['antworten']:
                ty = t['a'].get(y['nr'])
                if not ty:
                    fa += 1; continue
                isto += ty['name'] == y['name']
                ant.append(dict(y, name=ty['name'], aliase=[z for z in ty['aliase'] if z != ty['name']]))   # pv isti kao u izvoru
            if not pismo_ok(t['frage'], j):
                krivo.append(x['code'])
            out.append(dict(x, frage=t['frage'], grenzen=t['grenzen'], antworten=ant))
        ocisti_aliase(out)
        pisi(d / 'final' / f'{j}.json', out)
        n = sum(len(x['antworten']) for x in final)
        red = (f'{j}: {len(out)} / {len(final)} pitanja · bez prijevoda {len(fq)} {fq[:5]} · odgovora bez prijevoda {fa} · '
               f'„prijevod = izvor“ {isto / max(n, 1):.0%} · pismo krivo {len(krivo)} {krivo[:5]}')
        readme(d, f'Korak 10 – prijevod {j}', red)
        print(red)


# ================================================================ 11 – SQL (≤ 1 MB po datoteci; izvodi Claude)

def k_sql(ed, c, d, a):
    """SQL za izvor igre (osnovni jezik + prevedeni final/<j>.json); --izvori za KO (svaki izvor svojim jezikom). Bez odobrenja."""
    osn = citaj(d / 'final' / f'{c["jezik"]}.json') or sys.exit('Prvo odabir')
    izvori = [(c['izvor'], c['jezik'], [c['jezik']] + [j for j in c['dodatni'] if (d / 'final' / f'{j}.json').exists()])]
    if opt(a, '--izvori'):
        r = upit("select id, sprache, coalesce(dodatni_jezici, '{}') dod from public.zielgruppen where id in ("
                 + ', '.join(lit(x) for x in opt(a, '--izvori').split(',')) + ')')
        izvori = [(x['id'], x['sprache'], [j for j in [x['sprache']] + list(x['dod']) if (d / 'final' / f'{j}.json').exists()]) for x in r]
    geltung = {'ko': 'welt', 'ir': c['razina_db'], 'nac': f'laender:{c["gebiet"]}'}[c['razina']]
    stamp = opt(a, '--vrijeme') or __import__('datetime').datetime.now().strftime('%Y%m%d%H%M%S')
    pref = f'{stamp}_ed{ed}_{c["igra"].lower().replace("-", "_")}'
    lit_j = lambda o: '$j$' + json.dumps(o, ensure_ascii=False) + '$j$'
    datoteke = []
    for zg, jez_osn, jezici in izvori:
        if jez_osn not in jezici:
            print(f'{zg}: nema final/{jez_osn}.json – preskačem'); continue
        L = {j: {x['code']: x for x in citaj(d / 'final' / f'{j}.json')} for j in jezici}
        fr, ft, an, at = [], [], [], []
        for x in osn:
            if x['code'] not in L[jez_osn]:
                continue
            fr.append({'zielgruppe': zg, 'edition': ed, 'code': x['code'], 'gruppe': x['gruppe'], 'untergruppe': x['untergruppe'],
                       'razina': c['razina_db'], 'typ': 'offen', 'komplett': False, 'kurzliste': x['kurzliste'], 'leichtigkeit': x['leichtigkeit'],
                       'aktiv': c.get('aktiv', True), 'freigabe': False, 'status': 'bereit', 'status_katalog': 'Spremno', 'qa': '00', 'version': 1,
                       'antworten_art': 'universal', 'geltung': geltung, 'quelle': f'izdanje ed_{ed} {DANAS} ({c["igra"]}, 97)',
                       'quelle_sprache': c['jezik'], 'stand': DANAS, 'meta': {'schwierigkeit': x['schwierigkeit'], 'izdanje_id': x['id']}})
            for y in x['antworten']:
                an.append({'zielgruppe': zg, 'edition': ed, 'code': f'{x["code"]}_{y["nr"]}', 'frage_code': x['code'], 'status': 'Aktivno',
                           'aktiv': True, 'jackpot': y['j'], 'qa': '00', 'version': 1, 'quelle_sprache': c['jezik']})
            for j in jezici:
                t = L[j].get(x['code'])
                if not t:
                    continue
                ft.append({'zielgruppe': zg, 'edition': ed, 'code': x['code'], 'sprache': j, 'frage': t['frage'], 'grenzen': t['grenzen'] or None,
                           'qa': '00', 'version': 1})
                tn = {y['nr']: y for y in t['antworten']}
                for y in x['antworten']:
                    ty = tn.get(y['nr'])
                    if ty:
                        at.append({'zielgruppe': zg, 'edition': ed, 'code': f'{x["code"]}_{y["nr"]}', 'sprache': j, 'name': ty['name'],
                                   'aliase': ty['aliase'], 'pv_monat': y['pv'], 'pv_quelle': 'schaetzung',
                                   'pv_hinweis': f'izdanje ed_{ed}, poznatost {DANAS}', 'qa': '00', 'version': 1})
        for tab, rows in [('katalog_fragen', fr), ('katalog_fragen_text', ft), ('katalog_antworten', an), ('katalog_antworten_text', at)]:
            dio, vel = [], 0
            def zapisi(dio):
                st = list(dio[0].keys())
                s = (f'-- 97 ed_{ed} {c["igra"]} → {zg}: {tab} ({len(dio)} redaka), bez odobrenja (freigabe = false)\n'
                     f'insert into public.{tab} ({", ".join(st)})\nselect {", ".join(st)} from jsonb_populate_recordset(null::public.{tab}, {lit_j(dio)}::jsonb)\n'
                     'on conflict do nothing;\n')
                f = MIG / f'{pref}_{len(datoteke) + 1:03d}_{zg.lower().replace("-", "")}_{tab.removeprefix("katalog_")}.sql'
                f.write_text(s, encoding='utf-8'); datoteke.append(f)
            for row in rows:
                v = len(json.dumps(row, ensure_ascii=False).encode()) + 2
                if dio and vel + v > 900_000:
                    zapisi(dio); dio, vel = [], 0
                dio.append(row); vel += v
            if dio:
                zapisi(dio)
    kraj = MIG / f'{pref}_{len(datoteke) + 1:03d}_stufen.sql'
    kraj.write_text(f'-- 97 ed_{ed} {c["igra"]}: težina (meta.schwierigkeit) u katalog_stufen, po izvoru i izdanju (98-02)\n'
                    + ''.join(f"select public.katalog_stufen_aktualisieren({lit(zg)}, {lit(ed)});\n" for zg, _, _ in izvori), encoding='utf-8')
    datoteke.append(kraj)
    readme(d, 'Korak 11 – SQL', f'{len(datoteke)} datoteka `{pref}_*.sql` u supabase/migrations/ (izvesti redom, zatim `Done/`; nakon velikog upisa '
           '`VACUUM (ANALYZE)` po tablici, nikad FULL).')
    print(f'{len(datoteke)} SQL datoteka → {pref}_*.sql')


def k_provjera_baze(ed, c, d, a):
    """Nakon upisa: isti broj pitanja / odgovora na svim jezicima, isti pv, težina u katalog_stufen."""
    r = upit(f"""select t.sprache, count(distinct t.code) pitanja,
       (select count(*) from public.katalog_antworten_text x where x.zielgruppe = {lit(c['izvor'])} and x.edition = {lit(ed)} and x.sprache = t.sprache) odgovora,
       (select count(distinct x.pv_monat) from public.katalog_antworten_text x where x.zielgruppe = {lit(c['izvor'])} and x.edition = {lit(ed)} and x.sprache = t.sprache) pv
  from public.katalog_fragen_text t where t.zielgruppe = {lit(c['izvor'])} and t.edition = {lit(ed)} group by t.sprache order by 1""")
    s = upit(f"select s.stufe, count(*) n from public.katalog_fragen f join public.katalog_stufen s on s.kat_id = f.kat_id "
             f"where f.zielgruppe = {lit(c['izvor'])} and f.edition = {lit(ed)} group by 1")
    for x in r:
        print(f'{x["sprache"]}: {x["pitanja"]} pitanja, {x["odgovora"]} odgovora, {x["pv"]} različitih pv')
    print('težina:', {x['stufe']: x['n'] for x in s})


# ================================================================ CLI

def opt(a, ime, zadano=None):
    return a[a.index(ime) + 1] if ime in a and a.index(ime) + 1 < len(a) else zadano


KORACI = {
    'izvoz': k_izvoz, 'teme': k_teme, 'pisanje': k_pisanje, 'kandidati': k_kandidati, 'provjera': k_provjera,
    'pregled-paketi': k_pregled_paketi, 'pregled-spoji': k_pregled_spoji,
    'dugi-rep-paketi': k_dugi_rep_paketi, 'dugi-rep-spoji': k_dugi_rep_spoji,
    'poznatost': k_poznatost, 'poznatost-spoji': k_poznatost_spoji,
    'odabir': k_odabir, 'simulacija': k_simulacija,
    'prijevod': k_prijevod, 'prijevod-dopuna': k_prijevod_dopuna, 'prijevod-spoji': k_prijevod_spoji,
    'sql': k_sql, 'provjera-baze': k_provjera_baze,
    'stanje': lambda ed, c, d, a: batch_stanje(d), 'preuzmi': lambda ed, c, d, a: batch_preuzmi(d),
}

if __name__ == '__main__':
    a = sys.argv[1:]
    if not a or a[0] in ('-h', '--help', 'pomoc'):
        print(open(__file__, encoding='utf-8').read().split('import json')[0]); sys.exit()
    if a[0] == 'registar':
        k_registar(a[1:]); sys.exit()
    if a[0] == 'oznake':
        k_oznake(a); sys.exit()
    if a[0] == 'oznake-stanje':
        batch_stanje(REGISTAR); sys.exit()
    if a[0] == 'oznake-preuzmi':
        batch_preuzmi(REGISTAR); sys.exit()
    if a[0] == 'oznake-spoji':
        k_oznake_spoji(); sys.exit()
    if len(a) < 4 or a[3] not in KORACI:
        sys.exit('Upotreba: izdanje.py <ed> <ko|ir|nac> <igra> <korak>  – koraci: ' + ', '.join(KORACI))
    ed, razina, igra, korak = a[0].removeprefix('ed_'), a[1], a[2], a[3]
    cfg = igra_cfg(razina, igra, opt(a, '--izvor'))
    d = mapa(ed, cfg)
    if opt(a, '--pod'):                                    # npr. --pod dopuna: zasebna radna mapa unutar igre (dopuna manjka po području)
        d = d / opt(a, '--pod')
        for x in ('izvor', 'kandidati', 'pregled', 'final', 'batch', 'izlaz'):
            (d / x).mkdir(parents=True, exist_ok=True)
    KORACI[korak](ed, cfg, d, a)
