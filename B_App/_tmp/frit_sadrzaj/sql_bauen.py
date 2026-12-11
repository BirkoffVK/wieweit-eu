# final/ → SQL za fr-FR / it-IT (skupine, Vožnja, Duel, nazivi grupa) u supabase/migrations/ (svaka datoteka < 950 KB).
#   py -X utf8 sql_bauen.py
# Struktura se kopira iz de-CH (katalog_fragen / katalog_antworten / duell_fragen), tekstovi iz final/.
import json
from pathlib import Path

D = Path(__file__).resolve().parent
OUT = Path('C:/B_U_26/wieweit-eu/B_App/supabase/migrations')
PREFIX = '20261212100000_frit_'
MAX = 900_000
SKUPINE = {'fr-FR': ('fr', 'FR', 'Français – France', 'frfr'), 'it-IT': ('it', 'IT', 'Italiano – Italia', 'itit')}
GLAVA = '-- fr-FR / it-IT iz de-CH (chf/chi) + Claudeova lokalna pitanja i pregled, 12. 12. 2026. Izvor: B_App/_tmp/frit_sadrzaj/sql_bauen.py – ne uređivati ručno.\n'


def J(x):
    s = json.dumps(x, ensure_ascii=False)
    assert '$fi$' not in s
    return s


for f in OUT.glob(PREFIX + '*'):
    f.unlink()
datoteke = []


def pisi(ime, sql):
    p = OUT / f'{PREFIX}{ime}.sql'
    p.write_text(GLAVA + sql, encoding='utf-8')
    datoteke.append((p.name, len(sql.encode('utf-8'))))


def dijelovi(redovi, MAX=MAX):
    dio, vel = [], 0
    for r in redovi:
        g = len(J(r).encode('utf-8')) + 1
        if vel + g > MAX and dio:
            yield dio; dio, vel = [], 0
        dio.append(r); vel += g
    if dio:
        yield dio


# ---------- 00: skupine ----------
sql = ''
for zg, (jez, geb, naziv, _) in SKUPINE.items():
    sql += (f"insert into public.zielgruppen (id, sprache, gebiet, name, dodatni_jezici, sortierung)\n"
            f"select '{zg}', '{jez}', '{geb}', '{naziv}', '{{}}', coalesce(max(sortierung), 0) + 1 from public.zielgruppen\n"
            f"on conflict (id) do nothing;\n")
pisi('00_skupine', sql)

GN = json.load(open(D / 'final' / 'gruppen_namen.json', encoding='utf-8'))
for zg, (jez, geb, naziv, kurz) in SKUPINE.items():
    g = geb.lower()
    # ---------- Vožnja ----------
    V = json.load(open(D / 'final' / f'voznja_{zg}.json', encoding='utf-8'))
    fr = [{'code': c, 'frage': f['frage'], 'grenzen': f['grenzen'], 'lokal': bool(f.get('lokal')), 'komplett': f.get('komplett')} for c, f in V['fragen'].items()]
    pisi(f'{g}_01_voznja_fragen',
         f"-- {zg}: {len(fr)} pitanja Vožnje (struktura iz de-CH; lokalna pitanja quelle claude)\n"
         f"insert into public.katalog_fragen (edition, zielgruppe, code, gruppe, untergruppe, bereich, typ, komplett, kurzliste, modus, status, freigabe,\n"
         f"  status_katalog, leichtigkeit, geltung, antworten_art, vorlage, quelle, stand, entstanden, meta, qa, aktiv, quelle_sprache)\n"
         f"select k.edition, '{zg}', k.code, k.gruppe, k.untergruppe, k.bereich, k.typ,\n"
         f"  coalesce(x.komplett, k.komplett), k.kurzliste, k.modus, k.status, k.freigabe, k.status_katalog, k.leichtigkeit,\n"
         f"  case when k.geltung in ('land:CH', 'region:DACH') then 'land:{geb}' else k.geltung end, k.antworten_art, k.vorlage,\n"
         f"  case when x.lokal then 'claude 2026-12-11 ({zg}, lokalno)' else 'claude 2026-12-11 ({zg} iz de-CH)' end, '2026-12-11', k.entstanden, k.meta, '00', k.aktiv, '{jez}'\n"
         f"  from jsonb_to_recordset($fi${J(fr)}$fi$::jsonb) as x(code text, frage text, grenzen text, lokal boolean, komplett boolean)\n"
         f"  join public.katalog_fragen k on k.zielgruppe = 'de-CH' and k.code = x.code\n"
         f"on conflict do nothing;\n"
         f"insert into public.katalog_fragen_text as t (edition, zielgruppe, code, sprache, frage, grenzen, frage_quelle, qa)\n"
         f"select k.edition, '{zg}', x.code, '{jez}', x.frage, x.grenzen, x.frage, '00'\n"
         f"  from jsonb_to_recordset($fi${J(fr)}$fi$::jsonb) as x(code text, frage text, grenzen text)\n"
         f"  join public.katalog_fragen k on k.zielgruppe = '{zg}' and k.code = x.code\n"
         f"on conflict (edition, zielgruppe, code, sprache) do update set frage = excluded.frage, grenzen = excluded.grenzen, version = t.version + 1, geaendert = now();\n")
    odg = [{'code': a['code'], 'frage': a['pitanje'], 'name': a['name'], 'aliase': a['aliase'][:6], 'pv': a['pv_monat'],
            'jackpot': a['jackpot'], 'novo': a['novo']} for a in V['antworten']]
    for i, d in enumerate(dijelovi(odg, 420_000), 2):
        pisi(f'{g}_{i:02d}_voznja_odgovori',
             f"-- {zg}: odgovori Vožnje ({len(d)}); postojeći: status/aktiv iz de-CH, pv iz chf/chi retka; novi: Aktivno, procjena\n"
             f"insert into public.katalog_antworten (edition, zielgruppe, code, frage_code, status, jackpot, neu, qa, aktiv, quelle_sprache)\n"
             f"select k.edition, '{zg}', x.code, x.frage, case when x.novo then 'Aktivno' else coalesce(s.status, 'Aktivno') end, x.jackpot, s.neu, '00',\n"
             f"  case when x.novo then true else coalesce(s.aktiv, true) end, '{jez}'\n"
             f"  from jsonb_to_recordset($fi${J(d)}$fi$::jsonb) as x(code text, frage text, jackpot boolean, novo boolean)\n"
             f"  join public.katalog_fragen k on k.zielgruppe = '{zg}' and k.code = x.frage\n"
             f"  left join public.katalog_antworten s on not x.novo and s.zielgruppe = 'de-CH' and s.code = x.code\n"
             f"on conflict do nothing;\n"
             f"insert into public.katalog_antworten_text as t (edition, zielgruppe, code, sprache, name, aliase, pv_monat, pv_quelle, pv_hinweis, pv_zeitraum, pv_excel, qa)\n"
             f"select k.edition, '{zg}', x.code, '{jez}', x.name, x.aliase, x.pv,\n"
             f"  case when x.novo then 'schaetzung' else s.pv_quelle end, case when x.novo then 'Claude procjena 11. 12. 2026' else s.pv_hinweis end,\n"
             f"  case when x.novo then null else s.pv_zeitraum end, case when x.novo then null else s.pv_excel end, '00'\n"
             f"  from jsonb_to_recordset($fi${J(d)}$fi$::jsonb) as x(code text, frage text, name text, aliase text[], pv integer, novo boolean)\n"
             f"  join public.katalog_fragen k on k.zielgruppe = '{zg}' and k.code = x.frage\n"
             f"  left join public.katalog_antworten_text s on not x.novo and s.zielgruppe = 'de-CH' and s.code = x.code and s.sprache = 'ch{jez[0]}'\n"
             f"on conflict (edition, zielgruppe, code, sprache) do update set name = excluded.name, aliase = excluded.aliase, pv_monat = excluded.pv_monat,\n"
             f"  version = t.version + 1, geaendert = now();\n")
    # ---------- Duel ----------
    Q = json.load(open(D / 'final' / f'duel_{zg}.json', encoding='utf-8'))
    redovi = []
    for q in Q:
        redovi.append({'id': q['id'], 'izvor': q['izvor'], 'text': q['text'], 'erkl': q.get('erklaerung'), 'ki': q['qa'] == 'ki',
                       'o': [[o['nr'], o['text'], o.get('erklaerung'), o['richtig']] for o in q['opcije']]})
    for i, d in enumerate(dijelovi(redovi), 1):
        pisi(f'{g}_5{i}_duel',
             f"-- {zg}: Duel {len(d)} pitanja (struktura iz de-CH, tekstovi chf/chi očišćeni od švicarizama; ki = prilagodba Haiku + Claude pregled)\n"
             f"drop table if exists pg_temp.x;\n"
             f"create temp table x as select * from jsonb_to_recordset($fi${J(d)}$fi$::jsonb) as x(id text, izvor text, text text, erkl text, ki boolean, o jsonb);\n"
             f"insert into public.duell_fragen (id, liga, paket, typ, bereich, schwierigkeit, quelle, test, aktiv, thema, sprache, katalog_code, edition, pruefung, zielgruppe)\n"
             f"select x.id, f.liga, replace(f.paket, 'de-CH', '{zg}'), f.typ, f.bereich, f.schwierigkeit, f.quelle, f.test, true, f.thema, '{jez}', f.katalog_code, f.edition,\n"
             f"  coalesce(f.pruefung, '{{}}'::jsonb) || jsonb_build_object('{zg}', case when x.ki then 'prilagodba zemlji (Haiku + Claude pregled 11. 12. 2026)' else 'iz ch{jez[0]} (švicarizmi zamijenjeni)' end, 'izvor_ch', x.izvor),\n"
             f"  '{zg}'\n"
             f"  from x join public.duell_fragen f on f.id = x.izvor\n"
             f"on conflict (id) do nothing;\n"
             f"insert into public.duell_optionen (code, frage_id, nr, richtig)\n"
             f"select x.id || '-' || (e->>0), x.id, (e->>0)::int, (e->>3)::boolean from x, jsonb_array_elements(x.o) e\n"
             f"on conflict (code) do nothing;\n"
             f"insert into public.duell_texte as t (code, sprache, text, erklaerung, qa)\n"
             f"select x.id, '{jez}', x.text, x.erkl, case when x.ki then 'ki' else 'neu' end from x\n"
             f"union all select x.id || '-' || (e->>0), '{jez}', e->>1, e->>2, case when x.ki then 'ki' else 'neu' end from x, jsonb_array_elements(x.o) e\n"
             f"on conflict (code, sprache) do update set text = excluded.text, erklaerung = excluded.erklaerung, version = t.version + 1, geaendert = now();\n")
    # ---------- nazivi grupa ----------
    gn = [{'kod': k, 'name': v} for k, v in GN[zg].items()]
    pisi(f'{g}_90_gruppen_namen',
         f"-- {zg}: {len(gn)} naziva grupa (jezik skupine je {jez} → naziv u gruppen_namen, kao en-CA)\n"
         f"insert into public.gruppen_namen as t (zielgruppe, kod, name, qa)\n"
         f"select '{zg}', x.kod, x.name, 'ki' from jsonb_to_recordset($fi${J(gn)}$fi$::jsonb) as x(kod text, name text)\n"
         f"on conflict (zielgruppe, kod) do update set name = excluded.name, geaendert = now();\n")
    print(zg, 'fragen', len(fr), 'odgovori', len(odg), 'duel', len(Q), 'grupe', len(gn))

for n, b in datoteke:
    print(f'{n}  {b / 1024:.0f} KB')
