#!/usr/bin/env python3
"""Alat za pisanje Duell-pitanja u malim serijama uz provjeru.
  python3 batch_tool.py next  <PAKET> [N]   -> idućih N (zadano 20) neodgovorenih pojmova + kandidati za krive odgovore
  python3 batch_tool.py add   <PAKET> <datoteka.json>  -> validira seriju i dodaje u odgovori_hydrogen/GG/odgovor_<PAKET>.json
  python3 batch_tool.py status <PAKET>
PAKET npr. duell_de_10_06_08. Redak serije: [begriff_code, typ, schwierigkeit, frage, erklaerung_richtig, [[falsch,erkl]x3], wiki_slug]"""
import sys, os, json, re, importlib.util
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
spec = importlib.util.spec_from_file_location('s2', os.path.join(BASE, '2_sastavi_i_provjeri_excel.py'))
s2 = importlib.util.module_from_spec(spec); spec.loader.exec_module(s2)

def paths(paket):
    g = paket.split('_')[2]
    pk = os.path.join(BASE, 'ulazni_paketi', g, f'paket_{paket}.json')
    if not os.path.exists(pk): pk = os.path.join(BASE, 'ulazni_paketi', g, 'done', f'paket_{paket}.json')
    an = os.path.join(BASE, 'odgovori_hydrogen', g, f'odgovor_{paket}.json')
    return pk, an

def load(paket):
    pk, an = paths(paket)
    p = json.load(open(pk, encoding='utf-8'))
    rows = json.load(open(an, encoding='utf-8')) if os.path.exists(an) else []
    return p, rows, an

def cmd_next(paket, n=20):
    p, rows, _ = load(paket)
    done = {r[0] for r in rows}
    todo = [i for i in p['items'] if i[0] not in done]
    print(f'# {paket}: gotovo {len(done)}/{len(p["items"])}, ostalo {len(todo)}')
    for k, v in p['pools'].items():
        print(f'# Katalogfrage {k}: {v["katalog_frage"]}')
    for code, kat, beg in todo[:n]:
        terms = [t for t in p['pools'][kat]['terms'] if t != beg]
        print(f'\n{code} | BEGRIFF: {beg}\n   Kandidaten für falsche Antworten: {"; ".join(terms[:40])}')

def validate(p, rows_existing, new):
    items = {i[0]: i for i in p['items']}
    done = {r[0] for r in rows_existing}
    seen_q = {r[3] for r in rows_existing}
    ok, bad = [], []
    for r in new:
        try:
            if not (isinstance(r, list) and len(r) == 7): raise ValueError('nije 7 polja')
            code, typ, diff, frage, expl, wr, wiki = r
            if code not in items: raise ValueError('šifra nije u paketu')
            if code in done or code in [o[0] for o in ok]: raise ValueError('šifra već odgovorena')
            beg = items[code][2]
            if typ not in ('dazu', 'nicht_dazu'): raise ValueError('typ')
            if diff not in ('leicht', 'mittel', 'schwer'): raise ValueError('schwierigkeit')
            if not (isinstance(wr, list) and len(wr) == 3 and all(isinstance(w, list) and len(w) == 2 for w in wr)): raise ValueError('nema točno 3 kriva [tekst,objašnjenje]')
            if not (50 <= len(frage) <= 140): raise ValueError(f'duljina pitanja {len(frage)} (treba 50–140)')
            if not frage.rstrip().endswith('?'): raise ValueError('pitanje mora završiti s ?')
            if s2.curenje_cijelo(beg, frage): raise ValueError('pojam se pojavljuje u pitanju')
            if s2.provjeri_curenje(beg, frage): raise ValueError('dio pojma curi u pitanju (preformuliraj)')
            texts = [beg] + [w[0] for w in wr]
            if len({s2._norm(t) for t in texts}) != 4: raise ValueError('duplikat među opcijama / točan odgovor među krivima')
            expls = [expl] + [w[1] for w in wr]
            if any(len(str(e).strip()) < 50 for e in expls): raise ValueError('objašnjenje prekratko (<50 znakova) – treba konkretna činjenica')
            if len(set(expls)) != 4: raise ValueError('ista objašnjenja')
            if typ == 'nicht_dazu' and not any(x in frage for x in ('NICHT', 'KEIN', 'KEINE')): raise ValueError('nicht_dazu bez NICHT/KEIN')
            if frage in seen_q: raise ValueError('isto pitanje već postoji')
            seen_q.add(frage)
            for w in wr:
                if s2.curenje_cijelo(w[0], frage): raise ValueError(f'kriva opcija „{w[0]}“ je u pitanju')
            ok.append(r)
        except Exception as e:
            bad.append((r[0] if isinstance(r, list) and r else '?', str(e)))
    return ok, bad

def cmd_add(paket, fn):
    p, rows, an = load(paket)
    new = json.load(open(fn, encoding='utf-8'))
    ok, bad = validate(p, rows, new)
    rows += ok
    os.makedirs(os.path.dirname(an), exist_ok=True)
    json.dump(rows, open(an, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    print(f'PRIHVAĆENO {len(ok)}, ODBIJENO {len(bad)}; ukupno {len(rows)}/{len(p["items"])}')
    for c, e in bad: print(f'  ODBIJENO {c}: {e}')

def cmd_status(paket):
    p, rows, _ = load(paket)
    print(f'{paket}: {len(rows)}/{len(p["items"])}')

if __name__ == '__main__':
    c = sys.argv[1]
    if c == 'next': cmd_next(sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 20)
    elif c == 'add': cmd_add(sys.argv[2], sys.argv[3])
    elif c == 'status': cmd_status(sys.argv[2])
