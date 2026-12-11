# 26 tekstova sučelja (dodani nakon 4. 12.) za 30 osnovnih jezika → SQL.   py -X utf8 upis.py
import json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
D = Path(__file__).resolve().parent
sys.path.insert(0, str(D))
from prijevod_a import T as A
from prijevod_b import T as B
T = {**A, **B}
ISPRAVCI = {('mt-MT', 7): 'Londra u x-Xlokk tal-Ingilterra', ('ga-IE', 8): 'Lár Thír Shasana agus an Bhreatain Bheag'}
for (g, i), v in ISPRAVCI.items():
    T[g][i] = v
izvor = json.loads((D / 'izvor.json').read_text(encoding='utf-8'))
KLJUCEVI = [r['schluessel'] for r in izvor]
assert len(KLJUCEVI) == 26 and len(T) == 30
de = {r['schluessel']: r['de'] for r in izvor}
redci = []
for g, vv in T.items():
    assert len(vv) == 26, (g, len(vv))
    for k, v in zip(KLJUCEVI, vv):
        ph = sorted(re.findall(r'\{\w+\}', de[k]))
        assert sorted(re.findall(r'\{\w+\}', v)) == ph, (g, k, v)
        assert v.strip() and not re.search(r'\b(the|und|der)\b', v), (g, k, v)
        assert ('✕' in v) == ('✕' in de[k]), (g, k)
        redci.append({'bereich': 'spiel', 'schluessel': k, 'sprache': g, 'wert': v, 'qa': 'ki'})
j = json.dumps(redci, ensure_ascii=False)
assert '$j$' not in j
sql = ('-- 26 tekstova sučelja igre dodanih nakon 4. 12. 2026 (regije karata HR/GB, „3 najčešća“, jezik pitanja, poruke) za 30 osnovnih jezika.\n'
       '-- Prijevod Claude 11. 12. 2026 iz en-GB/de-DE; varijante (de-AT, en-US, es-MX, sr-ME …) nasljeđuju osnovu. Generira B_App/_tmp/ui_26/upis.py.\n'
       'begin;\ninsert into public.ui_texte (bereich, schluessel, sprache, wert, qa)\n'
       "select r->>'bereich', r->>'schluessel', r->>'sprache', r->'wert', r->>'qa' from jsonb_array_elements($j$" + j + "$j$::jsonb) r\n"
       'on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = excluded.qa, geaendert = now();\ncommit;\n')
p = D.parents[1] / 'supabase' / 'migrations' / '20261211120000_ui_texte_26_kljuceva_30_jezika.sql'
p.write_text(sql, encoding='utf-8')
print(len(redci), 'redaka →', p.name, p.stat().st_size // 1024, 'kB')
