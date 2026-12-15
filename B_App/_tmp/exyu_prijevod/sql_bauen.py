# final/ → SQL za sl-SI / mk-MK / sq-XK (skupine, Vožnja, Duel, nazivi grupa) u supabase/migrations/ (svaka datoteka < 950 KB).
#   py -X utf8 sql_bauen.py [voznja] [duel] [grupe]     (bez argumenata: sve što postoji u final/)
# Struktura se kopira iz hr-HR (katalog_fragen / katalog_antworten / duell_fragen), tekstovi iz final/. freigabe = false, qa = '00'.
import json, sys
from pathlib import Path
from prevedi import JEZICI, duel_pitanja

D = Path(__file__).resolve().parent
OUT = Path('C:/B_U_26/wieweit-eu/B_App/supabase/migrations')
PREFIX = '20261212200000_exyu_'
MAX = 900_000
SKUPINE = {'sl-SI': ('sl', 'SI', 'Slovenščina – Slovenija', 'SI'), 'mk-MK': ('mk', 'MK', 'Македонски – Северна Македонија', 'MK'),
           'sq-XK': ('sq', 'XK', 'Shqip – Kosovë', 'XK')}
GLAVA = '-- sl-SI / mk-MK / sq-XK iz hr-HR (Haiku agenti + Claudeova lokalna pitanja i pregled), 12. 12. 2026. Izvor: B_App/_tmp/exyu_prijevod/sql_bauen.py – ne uređivati ručno.\n'
VRSTE = set(sys.argv[1:]) or {'voznja', 'duel', 'grupe'}


def J(x):
    s = json.dumps(x, ensure_ascii=False)
    assert '$ex$' not in s
    return s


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


def duel_final(j):
    """final/duel_<j>.tsv → popis pitanja; izvor = hr-HR šifra, nova šifra s prefiksom zemlje."""
    izvor = {x['id']: x for x in duel_pitanja(j)}
    out, cur = [], None
    p = D / 'final' / f'duel_{j}.tsv'
    for l in p.read_text(encoding='utf-8').splitlines():
        f = l.split('\t')
        if f[0] == 'Q':
            cur = {'izvor': f[1], 'text': f[2], 'o': []}; out.append(cur)
        elif f[0] in ('1', '2', '3', '4') and cur:
            cur['o'].append([int(f[0]), f[2], f[3] if len(f) > 3 and f[3] else None, f[1] == '*'])
    return [q for q in out if q['izvor'] in izvor and len(q['o']) == 4]


for f in OUT.glob(PREFIX + '*'):
    f.unlink()

sql = ''
for zg, (jez, geb, naziv, _) in SKUPINE.items():
    sql += (f"insert into public.zielgruppen (id, sprache, gebiet, name, dodatni_jezici, sortierung)\n"
            f"select '{zg}', '{jez}', '{geb}', '{naziv}', '{{}}', coalesce(max(sortierung), 0) + 1 from public.zielgruppen\n"
            f"on conflict (id) do nothing;\n")
pisi('00_skupine', sql)

for zg, (jez, geb, naziv, pre) in SKUPINE.items():
    g = jez
    if 'voznja' in VRSTE and (D / 'final' / f'voznja_{zg}.json').exists():
        V = json.load(open(D / 'final' / f'voznja_{zg}.json', encoding='utf-8'))
        fr = [{'code': c, 'frage': f['frage'], 'grenzen': f['grenzen'], 'lokal': bool(f.get('lokal'))} for c, f in V['fragen'].items()]
        pisi(f'{g}_01_voznja_fragen',
             f"-- {zg}: {len(fr)} pitanja Vožnje (struktura iz hr-HR; lokalna pitanja na šiframa hrvatske geografije)\n"
             f"insert into public.katalog_fragen (edition, zielgruppe, code, gruppe, untergruppe, bereich, typ, komplett, kurzliste, modus, status, freigabe,\n"
             f"  status_katalog, leichtigkeit, geltung, antworten_art, vorlage, quelle, stand, entstanden, meta, qa, aktiv, quelle_sprache)\n"
             f"select k.edition, '{zg}', k.code, k.gruppe, k.untergruppe, k.bereich, k.typ,\n"
             f"  case when x.lokal then false else k.komplett end, case when x.lokal then false else k.kurzliste end, k.modus, k.status, false, k.status_katalog, k.leichtigkeit,\n"
             f"  case when k.geltung = 'land:HR' or x.lokal then 'land:{geb}' else k.geltung end, k.antworten_art, k.vorlage,\n"
             f"  case when x.lokal then 'claude 2026-12-12 ({zg}, lokalno)' else 'claude 2026-12-12 ({zg} iz hr-HR, Haiku)' end, '2026-12-12', k.entstanden, k.meta, '00', k.aktiv, '{jez}'\n"
             f"  from jsonb_to_recordset($ex${J(fr)}$ex$::jsonb) as x(code text, frage text, grenzen text, lokal boolean)\n"
             f"  join public.katalog_fragen k on k.zielgruppe = 'hr-HR' and k.edition = '02' and k.code = x.code\n"
             f"on conflict do nothing;\n"
             f"insert into public.katalog_fragen_text as t (edition, zielgruppe, code, sprache, frage, grenzen, frage_quelle, qa)\n"
             f"select k.edition, '{zg}', x.code, '{jez}', x.frage, x.grenzen, x.frage, '00'\n"
             f"  from jsonb_to_recordset($ex${J(fr)}$ex$::jsonb) as x(code text, frage text, grenzen text)\n"
             f"  join public.katalog_fragen k on k.zielgruppe = '{zg}' and k.code = x.code\n"
             f"on conflict (edition, zielgruppe, code, sprache) do update set frage = excluded.frage, grenzen = excluded.grenzen, version = t.version + 1, geaendert = now();\n")
        odg = [{'code': a['code'], 'frage': a['pitanje'], 'name': a['name'], 'aliase': a['aliase'], 'pv': a['pv_monat'],
                'jackpot': a['jackpot'], 'novo': a['novo']} for a in V['antworten']]
        for i, d in enumerate(dijelovi(odg, 420_000), 2):
            pisi(f'{g}_{i:02d}_voznja_odgovori',
                 f"-- {zg}: odgovori Vožnje ({len(d)}); prevedeni: status/aktiv/jackpot i pv iz hr-HR; lokalni: Aktivno, procjena\n"
                 f"insert into public.katalog_antworten (edition, zielgruppe, code, frage_code, status, jackpot, neu, qa, aktiv, quelle_sprache)\n"
                 f"select k.edition, '{zg}', x.code, x.frage, case when x.novo then 'Aktivno' else coalesce(s.status, 'Aktivno') end,\n"
                 f"  case when x.novo then x.jackpot else coalesce(s.jackpot, false) end, s.neu, '00',\n"
                 f"  case when x.novo then true else coalesce(s.aktiv, true) end, '{jez}'\n"
                 f"  from jsonb_to_recordset($ex${J(d)}$ex$::jsonb) as x(code text, frage text, jackpot boolean, novo boolean)\n"
                 f"  join public.katalog_fragen k on k.zielgruppe = '{zg}' and k.code = x.frage\n"
                 f"  left join public.katalog_antworten s on not x.novo and s.zielgruppe = 'hr-HR' and s.edition = k.edition and s.code = x.code\n"
                 f"on conflict do nothing;\n"
                 f"insert into public.katalog_antworten_text as t (edition, zielgruppe, code, sprache, name, aliase, pv_monat, pv_quelle, pv_hinweis, pv_zeitraum, pv_excel, qa)\n"
                 f"select k.edition, '{zg}', x.code, '{jez}', x.name, x.aliase, x.pv,\n"
                 f"  case when x.novo then 'schaetzung' else s.pv_quelle end, case when x.novo then 'Claude procjena 12. 12. 2026' else s.pv_hinweis end,\n"
                 f"  case when x.novo then null else s.pv_zeitraum end, case when x.novo then null else s.pv_excel end, '00'\n"
                 f"  from jsonb_to_recordset($ex${J(d)}$ex$::jsonb) as x(code text, frage text, name text, aliase text[], pv integer, novo boolean)\n"
                 f"  join public.katalog_fragen k on k.zielgruppe = '{zg}' and k.code = x.frage\n"
                 f"  left join public.katalog_antworten_text s on not x.novo and s.zielgruppe = 'hr-HR' and s.edition = k.edition and s.code = x.code and s.sprache = 'hr'\n"
                 f"on conflict (edition, zielgruppe, code, sprache) do update set name = excluded.name, aliase = excluded.aliase, pv_monat = excluded.pv_monat,\n"
                 f"  version = t.version + 1, geaendert = now();\n")
        print(zg, 'voznja pitanja', len(fr), 'odgovora', len(odg))
    if 'duel' in VRSTE and (D / 'final' / f'duel_{jez}.tsv').exists():
        Q = duel_final(jez)
        redovi = [{'id': pre + q['izvor'][2:], 'izvor': q['izvor'], 'text': q['text'], 'o': q['o']} for q in Q]
        for i, d in enumerate(dijelovi(redovi), 1):
            pisi(f'{g}_5{i:02d}_duel',
                 f"-- {zg}: Duel {len(d)} pitanja (struktura iz hr-HR, prijevod Haiku agenti 12. 12. 2026)\n"
                 f"drop table if exists pg_temp.x;\n"
                 f"create temp table x as select * from jsonb_to_recordset($ex${J(d)}$ex$::jsonb) as x(id text, izvor text, text text, o jsonb);\n"
                 f"insert into public.duell_fragen (id, liga, paket, typ, bereich, schwierigkeit, quelle, test, aktiv, thema, sprache, katalog_code, edition, pruefung, zielgruppe)\n"
                 f"select x.id, f.liga, replace(f.paket, 'hr-HR', '{zg}'), f.typ, f.bereich, f.schwierigkeit, f.quelle, f.test, true, f.thema, '{jez}', f.katalog_code, f.edition,\n"
                 f"  coalesce(f.pruefung, '{{}}'::jsonb) || jsonb_build_object('{zg}', 'prijevod iz hr-HR (Haiku agenti 12. 12. 2026)', 'izvor_hr', x.izvor),\n"
                 f"  '{zg}'\n"
                 f"  from x join public.duell_fragen f on f.id = x.izvor\n"
                 f"on conflict (id) do nothing;\n"
                 f"insert into public.duell_optionen (code, frage_id, nr, richtig)\n"
                 f"select x.id || '-' || (e->>0), x.id, (e->>0)::int, (e->>3)::boolean from x, jsonb_array_elements(x.o) e\n"
                 f"on conflict (code) do nothing;\n"
                 f"insert into public.duell_texte as t (code, sprache, text, erklaerung, qa)\n"
                 f"select x.id, '{jez}', x.text, null, 'ki' from x\n"
                 f"union all select x.id || '-' || (e->>0), '{jez}', e->>1, e->>2, 'ki' from x, jsonb_array_elements(x.o) e\n"
                 f"on conflict (code, sprache) do update set text = excluded.text, erklaerung = excluded.erklaerung, version = t.version + 1, geaendert = now();\n")
        print(zg, 'duel', len(redovi))
    if 'grupe' in VRSTE and (D / 'final' / f'grupe_{jez}.tsv').exists():
        gn = [{'kod': l.split('\t')[0], 'name': l.split('\t')[1]} for l in (D / 'final' / f'grupe_{jez}.tsv').read_text(encoding='utf-8').splitlines() if '\t' in l]
        pisi(f'{g}_90_gruppen_namen',
             f"-- {zg}: {len(gn)} naziva grupa\n"
             f"insert into public.gruppen_namen as t (zielgruppe, kod, name, qa)\n"
             f"select '{zg}', x.kod, x.name, 'ki' from jsonb_to_recordset($ex${J(gn)}$ex$::jsonb) as x(kod text, name text)\n"
             f"on conflict (zielgruppe, kod) do update set name = excluded.name, geaendert = now();\n")
        print(zg, 'grupe', len(gn))

for n, b in datoteke:
    print(f'{n}  {b / 1024:.0f} KB')
