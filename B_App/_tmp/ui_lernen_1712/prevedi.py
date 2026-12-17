# 17. 12. 2026 (Sprint 96-07, Kresimir „da“): kopija _tmp/ui_rupe_1512/prevedi.py – novi tekstovi Lernena (uvod, karta, stupanj stanice) koji
# postoje u de-DE, a fale u osnovnim jezicima. Uz Weiche / Duell i naziv kvačice „Zweisprachig“ (lernen.zweisprachig) iz sučelja jezika.
#   py -X utf8 prevedi.py
import json, subprocess, sys
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
D = Path(__file__).resolve().parent
B = D.parent.parent
sys.path.insert(0, str(D.parent / 'ir_dach_pitanja'))
import ir, anthropic  # noqa: E402


def q(sql):
    f = D / 'upit.sql'
    f.write_text(sql, encoding='utf-8')
    r = subprocess.run(['npx', 'supabase', 'db', 'query', '--remote', '--yes', '-f', str(f)], capture_output=True, text=True, encoding='utf-8', cwd=B, shell=True)
    t = r.stdout
    return json.loads(t[t.index('{'):])['rows']


rupe = q("""with de as (select schluessel, wert from ui_texte where bereich='spiel' and sprache='de-DE' and aktiv and not coalesce(veraltet,false)),
 j as (select code from ui_sprachen where spiel and code <> 'de-DE' and (basis is null or basis = code))
 select j.code, de.schluessel, de.wert, (select wert from ui_texte e where e.schluessel=de.schluessel and e.sprache='en-GB' and e.bereich='spiel') en
 from j cross join de where not exists (select 1 from ui_texte s where s.schluessel=de.schluessel and s.sprache=j.code and s.bereich='spiel')
 order by 1, 2""")
po = {}
for r in rupe:
    po.setdefault(r['code'], []).append(r)
print(len(rupe), 'tekstova,', len(po), 'jezika:', ' '.join(f'{k} {len(v)}' for k, v in po.items()))
# naziv igre Weiche kako je već preveden u sučelju (čarobnjak) – isti pojam svugdje
WEICHE = {r['sprache']: r['wert'] for r in q("select sprache, wert from ui_texte where bereich='spiel' and schluessel='vodic.n_weiche'")}
DUELL = {r['sprache']: r['wert'] for r in q("select sprache, wert from ui_texte where bereich='spiel' and schluessel='navi.duell'")}
ZWEI = {r['sprache']: r['wert'] for r in q("select sprache, wert #>> '{}' as wert from ui_texte where bereich='spiel' and schluessel='lernen.zweisprachig'")}
c = anthropic.Anthropic(api_key=ir.kljuc())
redovi, usd = [], 0.0
for j, rr in po.items():
    txt = '\n'.join(f'{r["schluessel"]}\t{r["wert"]}\t{r["en"] or ""}' for r in rr)
    m = c.messages.create(model=ir.MODEL, max_tokens=8000, system=(
        f'You translate short UI texts of the train quiz game "WieWeit?" into the language with locale {j}. Input lines: key<TAB>German<TAB>English. '
        'Keep placeholders like {n}, {name} exactly; keep emojis; short and natural like a mobile game UI; informal "you". '
        f'The game mode "Weiche" is called "{WEICHE.get(j, "Weiche")}" in this language – always use exactly that name. '
        f'"Duell" is called "{DUELL.get(j, "Duell")}" in this language – always use that word (and its normal inflection). '
        f'The checkbox "Zweisprachig" is labelled "{ZWEI.get(j, "Zweisprachig")}" in this language – quote exactly that label. '
        'Keep the keys 1 2 3 4, A B C D and Enter as they are. '
        'Output only lines: key<TAB>translation'), messages=[{'role': 'user', 'content': txt}])
    usd += m.usage.input_tokens / 1e6 * 0.1 + m.usage.output_tokens / 1e6 * 0.5
    kljucevi = {r['schluessel'] for r in rr}
    n = 0
    for l in m.content[-1].text.splitlines():
        s = l.split('\t')
        if len(s) >= 2 and s[0].strip() in kljucevi and s[1].strip():
            redovi.append({'schluessel': s[0].strip(), 'sprache': j, 'wert': s[1].strip()}); n += 1
    print(j, f'{n}/{len(rr)}')
sql = ("-- 15. 12. 2026: rupe u sučelju (ključevi iz de-DE koji fale u osnovnim jezicima), prijevod Haiku. Izvor: B_App/_tmp/ui_rupe_1512/prevedi.py\n"
       "insert into public.ui_texte (bereich, schluessel, sprache, wert, qa)\n"
       f"select 'spiel', x.schluessel, x.sprache, to_jsonb(x.wert), 'import' from jsonb_to_recordset($j${json.dumps(redovi, ensure_ascii=False)}$j$::jsonb)\n"
       "  as x(schluessel text, sprache text, wert text)\non conflict do nothing;\n")
(B / 'supabase' / 'migrations' / f'{__import__("datetime").datetime.now():%Y%m%d%H%M%S}_sprint96_07_lernen_prijevod.sql').write_text(sql, encoding='utf-8')
print(len(redovi), 'redaka u SQL;', f'≈ {usd:.3f} $ (bez batcha, Haiku cijena)')
