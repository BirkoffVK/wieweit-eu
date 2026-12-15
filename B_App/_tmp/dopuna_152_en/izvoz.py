"""Izvoz 152 zajednička pitanja Vožnje (en-GB, izdanje 02) – SAMO PITANJA – u pakete za ChatGPT / Gemini (običan chat):
modeli sami slažu popise odgovora. Cijeli izvoz s odgovorima ostaje u izvoz_152_en.json (za usporedbu).
Pokretanje iz B_App: py -X utf8 _tmp/dopuna_152_en/izvoz.py
Samo čita bazu. Izlaz: _tmp/dopuna_152_en/paketi/paket_NN.md (uputa + podaci, za kopiranje u chat)."""
import json, subprocess, csv
from pathlib import Path

OVDJE = Path(__file__).parent
ZAJ = OVDJE.parent / 'zajednicka_pitanja' / 'voznja_po_pitanju.tsv'
SVOJA_ZEMLJA = {'02.02.10', '05.06.08', '18.03.03', '03.03.10'}   # spominju „svoju“ zemlju – nisu 1:1
PO_PAKETU = 5


def upit(sql):
    r = subprocess.run(['npx', 'supabase', 'db', 'query', '--remote', '--read-only', '--output-format', 'json', sql],
                       capture_output=True, text=True, encoding='utf-8', shell=True)
    t = r.stdout
    return json.loads(t[t.index('{'):])['rows']


def kompakt(dio):
    """JSON, ali jedan odgovor po retku (manje znakova za chat)."""
    d = lambda x: json.dumps(x, ensure_ascii=False)
    q = []
    for x in dio:
        a = ',\n'.join('  ' + d(o) for o in x['answers'])
        q.append(f'{{"question_code": {d(x["question_code"])}, "question": {d(x["question"])}, "note": {d(x["note"])}, "answers": [\n{a}\n]}}')
    return '[\n' + ',\n'.join(q) + '\n]'


def samo_pitanja(dio):
    d = lambda x: json.dumps(x, ensure_ascii=False)
    return '[\n' + ',\n'.join('  ' + d({'question_code': x['question_code'], 'question': x['question'], 'note': x['note']}) for x in dio) + '\n]'


def main():
    kodovi = sorted(r['sifra'] for r in csv.DictReader(open(ZAJ, encoding='utf-8'), delimiter='\t')
                    if r['vrsta'] == 'zajednicko' and r['sifra'] not in SVOJA_ZEMLJA)
    assert len(kodovi) == 152, len(kodovi)
    lista = ','.join(f"'{k}'" for k in kodovi)
    pitanja = {r['code']: r for r in upit(
        f"select code, frage, grenzen from katalog_fragen_text where zielgruppe='en-GB' and edition='02' and sprache='en' and code in ({lista})")}
    odg = upit(
        "select a.frage_code, a.code, t.name, t.aliase, t.pv_monat from katalog_antworten a "
        "join katalog_antworten_text t on t.zielgruppe=a.zielgruppe and t.edition=a.edition and t.code=a.code and t.sprache='en' "
        f"where a.zielgruppe='en-GB' and a.edition='02' and a.aktiv and a.frage_code in ({lista}) order by a.code")
    po = {}
    for o in odg:
        po.setdefault(o['frage_code'], []).append(o)
    nema = [k for k in kodovi if k not in pitanja or k not in po]
    assert not nema, nema

    uputa = (OVDJE / 'uputa.md').read_text(encoding='utf-8')
    d = OVDJE / 'paketi'; d.mkdir(exist_ok=True)
    sve = []
    for i in range(0, len(kodovi), PO_PAKETU):
        br = i // PO_PAKETU + 1
        dio = []
        for k in kodovi[i:i + PO_PAKETU]:
            q = pitanja[k]
            dio.append({'question_code': k, 'question': q['frage'], 'note': q['grenzen'] or None,
                        'answers': [{'code': o['code'], 'name': o['name'], 'aliases': o['aliase'] or [],
                                     'monthly_views': o['pv_monat']} for o in po[k]]})
        sve += dio
        txt = uputa.replace('{PAKET}', f'{br:02d}').replace('{N}', str(len(dio))) + '\n```json\n' + samo_pitanja(dio) + '\n```\n'
        (d / f'paket_{br:02d}.md').write_text(txt, encoding='utf-8')
        print(f'paket_{br:02d}: {len(dio)} pitanja, {len(txt)//1024} KB')
    (OVDJE / 'izvoz_152_en.json').write_text(json.dumps(sve, ensure_ascii=False, indent=1), encoding='utf-8')


def paketi_iz_jsona():
    """Samo nova uputa: paketi iz izvoz_152_en.json, bez baze. Svaki paket ostaje u mapi gdje već jest
    (paketi/ ili paketi/done_<model>/ – po tome Kresimir zna što je poslano); novi paket ide u paketi/."""
    sve = json.loads((OVDJE / 'izvoz_152_en.json').read_text(encoding='utf-8'))
    uputa = (OVDJE / 'uputa.md').read_text(encoding='utf-8')
    d = OVDJE / 'paketi'
    gdje = {}
    for f in d.rglob('paket_*.md'):
        assert f.name not in gdje, f'{f.name} postoji dvaput: {gdje[f.name]} i {f}'
        gdje[f.name] = f
    for i in range(0, len(sve), PO_PAKETU):
        br, dio = i // PO_PAKETU + 1, sve[i:i + PO_PAKETU]
        txt = uputa.replace('{PAKET}', f'{br:02d}').replace('{N}', str(len(dio))) + '\n```json\n' + samo_pitanja(dio) + '\n```\n'
        ime = f'paket_{br:02d}.md'
        cilj = gdje.get(ime, d / ime)
        cilj.write_text(txt, encoding='utf-8')
        print(cilj.relative_to(OVDJE))
    print(len(sve), 'pitanja,', br, 'paketa')


if __name__ == '__main__':
    import sys
    paketi_iz_jsona() if '--uputa' in sys.argv else main()
