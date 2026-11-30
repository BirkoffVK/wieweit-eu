#!/usr/bin/env python3
"""QA alat za već napisane Duell-redove.
  python3 qa_tool.py show <PAKET> [start] [n]   -> ispis redaka (točan odgovor = BEGRIFF) s indeksom
  python3 qa_tool.py fix  <PAKET> <datoteka.json> -> zamjena postojećih redaka (isti begriff_code) novim 7-poljnim redcima, uz validaciju
Redak: [begriff_code, typ, schwierigkeit, frage, erklaerung_richtig, [[falsch,erkl]x3], wiki_slug]. Mijenjaju se SAMO šifre koje već postoje.
Prije prve izmjene paketa sprema se sigurnosna kopija u odgovori_hydrogen/_qa_backup/."""
import sys, os, json, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_tool as b
BASE = b.BASE

def cmd_show(paket, start=0, n=40):
    p, rows, _ = b.load(paket)
    beg = {i[0]: i[2] for i in p['items']}
    cat = {k: v['katalog_frage'] for k, v in p['pools'].items()}
    kat = {i[0]: i[1] for i in p['items']}
    print(f'# {paket}: {len(rows)} redaka (prikaz {start}..{min(start+n,len(rows))-1})')
    for ix, r in enumerate(rows[start:start+n], start):
        print(f'\n[{ix}] {r[0]} {r[1]}/{r[2]} | KATALOG: {cat.get(kat.get(r[0]),"?")[:60]}')
        print(f'  F: {r[3]}')
        print(f'  RICHTIG: {beg.get(r[0],"?")} :: {r[4]}')
        for w in r[5]: print(f'  falsch: {w[0]} :: {w[1]}')
        print(f'  slug: {r[6]!r}')

def cmd_fix(paket, fn):
    p, rows, an = b.load(paket)
    new = json.load(open(fn, encoding='utf-8'))
    idx = {r[0]: i for i, r in enumerate(rows)}
    bak = os.path.join(BASE, 'odgovori_hydrogen', '_qa_backup', os.path.basename(an))
    if not os.path.exists(bak):
        os.makedirs(os.path.dirname(bak), exist_ok=True); shutil.copy(an, bak)
    okn = 0
    for r in new:
        code = r[0] if isinstance(r, list) and r else None
        if code not in idx: print(f'  ODBIJENO {code}: šifra ne postoji u odgovorima'); continue
        rest = [x for x in rows if x[0] != code]
        ok, bad = b.validate(p, rest, [r])
        if bad: print(f'  ODBIJENO {bad[0][0]}: {bad[0][1]}'); continue
        rows[idx[code]] = ok[0]; okn += 1
    json.dump(rows, open(an, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    with open(os.path.join(BASE, '_claude', 'qa_log.tsv'), 'a', encoding='utf-8') as lg:
        lg.write(f'{paket}\t{okn}\t{os.path.basename(fn)}\n')
    print(f'ZAMIJENJENO {okn}/{len(new)} u {paket}')

if __name__ == '__main__':
    a = sys.argv[1:]
    if a[0] == 'show': cmd_show(a[1], int(a[2]) if len(a) > 2 else 0, int(a[3]) if len(a) > 3 else 40)
    elif a[0] == 'fix': cmd_fix(a[1], a[2])
