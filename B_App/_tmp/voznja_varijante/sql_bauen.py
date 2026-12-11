# final/<grupa>/*.json → supabase/migrations/20261210400000_voznja_ed02_<grupa>_NN.sql (≤ ~900 kB po datoteci).
# Upis bez odobrenja (freigabe = false), skupine de-AT/de-CH ostaju neaktivne (zielgruppen.aktiv = false).   py -X utf8 sql_bauen.py
import json, sys
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
D = Path(__file__).resolve().parent
MIG = D.parents[1] / 'supabase' / 'migrations'
TABLICE = ['katalog_fragen', 'katalog_fragen_text', 'katalog_antworten', 'katalog_antworten_text']
IZOSTAVI = {'kat_id', 'geaendert'}           # kat_id je generiran, geaendert = now()
MAX = 900_000


def main():
    for g in ('de-AT', 'de-CH'):
        k = {t: json.loads((D / 'final' / g / f'{t}.json').read_text(encoding='utf-8')) for t in TABLICE}
        for r in k['katalog_fragen']:
            r['freigabe'] = False
        for r in k['katalog_antworten']:
            if r['status'] == 'Neaktivno':
                r['aktiv'] = False
        dijelovi, br = [], 0
        for t in TABLICE:
            rows = k[t]
            cols = [c for c in rows[0] if c not in IZOSTAVI]
            paket = []
            def ispis():
                j = json.dumps(paket, ensure_ascii=False)
                assert '$j$' not in j
                dijelovi.append(f'insert into public.{t} ({", ".join(cols)})\nselect {", ".join(cols)} from jsonb_populate_recordset(null::public.{t}, $j${j}$j$::jsonb);\n')
            vel = 0
            for r in rows:
                s = len(json.dumps(r, ensure_ascii=False).encode())
                if paket and vel + s > MAX:
                    ispis(); paket, vel = [], 0
                paket.append({c: r.get(c) for c in cols}); vel += s
            if paket:
                ispis()
        for i, d in enumerate(dijelovi, 1):
            p = MIG / f'20261210400000_voznja_ed02_{g}_{i:02d}.sql'
            glava = (f'-- Vožnja ed_02 {g} ({i}/{len(dijelovi)}): kopija de-DE ed_02 + prilagodba (Haiku, Claudeov pregled) + 5 lokalnih pitanja.\n'
                     f'-- Izvor: B_App/_tmp/voznja_varijante/final/{g}/ (sql_bauen.py). Bez odobrenja (freigabe = false); skupina neaktivna.\n')
            p.write_text(glava + 'begin;\n' + d + 'commit;\n', encoding='utf-8')
            print(p.name, f'{p.stat().st_size // 1024} kB')


main()
