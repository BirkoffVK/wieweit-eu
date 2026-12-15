# spojeno.json (Haiku agenti) → čišćenje → SQL za nove skupine ru-RU, az-AZ, hy-AM, ka-GE (152 zajednička pitanja, ed_02).
#   py -X utf8 prevedi.py provjeri  →  py -X utf8 sql_bauen.py
# Struktura iz en-GB (katalog_fragen / katalog_antworten, status/aktiv/jackpot i pv), tekstovi iz prijevoda; granice prazne (Kresimir 14. 12.:
# granice u pravilu izbaciti). freigabe = false, qa = '00'. Dvostruki naziv u istom pitanju → odgovor van za tu skupinu; alias koji pripada
# drugom odgovoru istog pitanja van; bg/el: latinični zapis kao alias; ru/hy/ka: latinični zapis kao alias.
import json, re, unicodedata
from pathlib import Path

D = Path(__file__).resolve().parent
OUT = Path('C:/B_U_26/wieweit-eu/B_App/supabase/migrations')
PREFIX = '20261214283000_val3d_'
MAX = 420_000
SKUPINE = {'ru': ('ru-RU', 'RU', 'Русский – Россия'), 'az': ('az-AZ', 'AZ', 'Azərbaycan dili – Azərbaycan'), 'hy': ('hy-AM', 'AM', 'Հայերեն – Հայաստան'), 'ka': ('ka-GE', 'GE', 'ქართული – საქართველო')}
GLAVA = '-- Treći val (d) prijevoda 152 zajedničkih pitanja (ru/az/hy/ka) iz en-GB, Haiku agenti + Claudeova provjera, 14. 12. 2026. Izvor: B_App/_tmp/prijevod_152_val1/sql_bauen.py – ne uređivati ručno.\n'

BG = dict(zip('абвгдежзийклмнопрстуфхцчшщъьюя', ['a', 'b', 'v', 'g', 'd', 'e', 'zh', 'z', 'i', 'y', 'k', 'l', 'm', 'n', 'o', 'p', 'r', 's', 't', 'u',
                                                'f', 'h', 'ts', 'ch', 'sh', 'sht', 'a', 'y', 'yu', 'ya']))
EL2 = {'αι': 'ai', 'ει': 'ei', 'οι': 'oi', 'ου': 'ou', 'αυ': 'av', 'ευ': 'ev', 'μπ': 'b', 'ντ': 'nt', 'γκ': 'gk', 'γγ': 'ng', 'τσ': 'ts', 'τζ': 'tz'}
EL = dict(zip('αβγδεζηθικλμνξοπρσςτυφχψω', ['a', 'v', 'g', 'd', 'e', 'z', 'i', 'th', 'i', 'k', 'l', 'm', 'n', 'x', 'o', 'p', 'r', 's', 's', 't', 'y',
                                              'f', 'ch', 'ps', 'o']))


def bez_naglaska(t):
    return ''.join(c for c in unicodedata.normalize('NFD', t) if not unicodedata.combining(c))


def velika(src, out):
    return out[:1].upper() + out[1:] if src[:1].isupper() else out


def lat_bg(t):
    return velika(t, ''.join(BG.get(c.lower(), c) for c in t))


def lat_el(t):
    s = bez_naglaska(t).lower()
    out, i = '', 0
    while i < len(s):
        if s[i:i + 2] in EL2:
            out += EL2[s[i:i + 2]]; i += 2
        else:
            out += EL.get(s[i], s[i]); i += 1
    return velika(t, out)


RU = dict(zip('абвгдеёжзийклмнопрстуфхцчшщъыьэюя', ['a','b','v','g','d','e','e','zh','z','i','y','k','l','m','n','o','p','r','s','t','u',
                                                'f','kh','ts','ch','sh','shch','','y','','e','yu','ya']))
HY = dict(zip('աբգդեզէըթժիլխծկհձղճմյնշոչպջռսվտրցւփքօֆ', ['a','b','g','d','e','z','e','y','t','zh','i','l','kh','ts','k','h','dz','gh','ch','m',
                                                'y','n','sh','o','ch','p','j','r','s','v','t','r','ts','v','p','k','o','f']))
KA = dict(zip('აბგდევზთიკლმნოპჟრსტუფქღყშჩცძწჭხჯჰ', ['a','b','g','d','e','v','z','t','i','k','l','m','n','o','p','zh','r','s','t','u',
                                                'p','k','gh','q','sh','ch','ts','dz','ts','ch','kh','j','h']))


def lat_ru(t):
    return velika(t, ''.join(RU.get(c.lower(), c) for c in t))


def lat_hy(t):
    s = t.lower().replace('ու', 'u').replace('և', 'ev')
    return velika(t, ''.join(HY.get(c, c) for c in s))


def lat_ka(t):
    return ''.join(KA.get(c, c) for c in t)


def n(t):
    t = unicodedata.normalize('NFKD', (t or '').lower().replace('ı', 'i'))
    t = ''.join(c for c in t if not unicodedata.combining(c))
    return re.sub(r'[\W_]+', ' ', t).strip()


def ima(t, rx):
    return re.search(rx, t) is not None


def dodaci(j, t):
    if j == 'bg' and ima(t, '[\u0400-\u04FF]'):
        return [lat_bg(t)]
    if j == 'el' and ima(t, '[\u0370-\u03FF\u1F00-\u1FFF]'):
        return [lat_el(t)]
    if j == 'ru' and ima(t, '[\u0400-\u04FF]'):
        return [lat_ru(t)]
    if j == 'hy' and ima(t, '[\u0530-\u058F]'):
        return [lat_hy(t)]
    if j == 'ka' and ima(t, '[\u10A0-\u10FF]'):
        return [lat_ka(t)]
    if j == 'tr' and ('ı' in t or 'İ' in t):
        return [t.replace('ı', 'i').replace('İ', 'I')]
    return []


def cisti(j, lista, izv):
    vidjeno, out = {}, []
    for o in lista:
        k = n(o['name'])
        if not k or k in vidjeno:
            izv.append(f'{j}\t{o["code"]}\tisti naziv kao {vidjeno.get(k)}\t{o["name"]}'); continue
        vidjeno[k] = o['code']; out.append(o)
    for o in out:
        o['aliase'] = o['aliase'] + dodaci(j, o['name']) + [d for t in o['aliase'] for d in dodaci(j, t)]
    zauzeto = {}
    for o in out:
        for t in [o['name']] + o['aliase']:
            zauzeto.setdefault(n(t), set()).add(o['code'])
    for o in out:
        al, seen = [], {n(o['name'])}
        for t in o['aliase']:
            k = n(t)
            if not k or len(k.replace(' ', '')) < 3 or k in seen or len(zauzeto.get(k, ())) > 1:
                continue
            seen.add(k); al.append(t.strip())
        o['aliase'] = al[:6]
    return out


def J(x):
    s = json.dumps(x, ensure_ascii=False)
    assert '$ex$' not in s
    return s


def dijelovi(redovi):
    dio, vel = [], 0
    for r in redovi:
        g = len(J(r).encode('utf-8')) + 1
        if vel + g > MAX and dio:
            yield dio; dio, vel = [], 0
        dio.append(r); vel += g
    if dio:
        yield dio


def main():
    src = {r['code']: r for r in json.load(open(D / 'izvor' / 'en.json', encoding='utf-8'))}
    sp = json.load(open(D / 'spojeno.json', encoding='utf-8'))
    dorada = 0                                       # bg/el dorada (Haiku): domaći naziv naprijed, latinični postaje alias; „=“ = ostaje latinica
    for f in sorted((D / 'dorada_izlaz').glob('*.jsonl')):
        for l in f.read_text(encoding='utf-8').splitlines():
            if not l.strip().startswith('{'):
                continue
            o = json.loads(l)
            a = sp.get(o['c'].rsplit('_', 1)[0], {}).get('ant', {}).get(o['c'])
            for j in ():
                v = str(o.get(j, '')).strip()
                if a and v and v != '=' and v != a[j][0]:
                    a[j] = [v] + a[j][:3]; dorada += 1
    print('dorada bg/el', dorada)
    rucno = json.load(open(D / 'rucno.json', encoding='utf-8')) if (D / 'rucno.json').exists() else {}
    for kj, v in rucno.items():                      # Claudeove ručne ispravke: "šifra|jezik" → [naziv, aliasi…]
        k, j = kj.split('|')
        if k.startswith('Q:'):
            sp[k[2:]]['frage'][j] = v
        else:
            sp[k.rsplit('_', 1)[0]]['ant'][k][j] = v
    gr = [json.loads(l) for f in sorted((D / 'izlaz_grupe').glob('*.jsonl')) for l in f.read_text(encoding='utf-8').splitlines() if l.strip()]
    for f in OUT.glob(PREFIX + '*'):
        f.unlink()
    datoteke, izv = [], []

    def pisi(ime, sql):
        p = OUT / f'{PREFIX}{ime}.sql'
        p.write_text(GLAVA + sql, encoding='utf-8')
        datoteke.append((p.name, len(sql.encode('utf-8'))))

    sql = ''
    for j, (zg, geb, naziv) in SKUPINE.items():
        sql += (f"insert into public.zielgruppen (id, sprache, gebiet, name, dodatni_jezici, sortierung)\n"
                f"select '{zg}', '{j}', '{geb}', '{naziv}', '{{}}', coalesce(max(sortierung), 0) + 1 from public.zielgruppen\n"
                f"on conflict (id) do nothing;\n")
    pisi('00_skupine', sql)

    for j, (zg, geb, naziv) in SKUPINE.items():
        fr = [{'code': c, 'frage': sp[c]['frage'][j]} for c in src if sp.get(c, {}).get('frage') and sp[c]['frage'].get(j)]
        pisi(f'{j}_01_fragen',
             f"-- {zg}: {len(fr)} zajedničkih pitanja (struktura iz en-GB, bez granica)\n"
             f"insert into public.katalog_fragen (edition, zielgruppe, code, gruppe, untergruppe, bereich, typ, komplett, kurzliste, modus, status, freigabe,\n"
             f"  status_katalog, leichtigkeit, geltung, antworten_art, vorlage, quelle, stand, entstanden, meta, qa, aktiv, quelle_sprache, razina)\n"
             f"select k.edition, '{zg}', k.code, k.gruppe, k.untergruppe, k.bereich, k.typ, k.komplett, k.kurzliste, k.modus, k.status, false,\n"
             f"  k.status_katalog, k.leichtigkeit, k.geltung, k.antworten_art, k.vorlage, 'claude 2026-12-14 ({zg} iz en-GB, Haiku)', '2026-12-14', k.entstanden, k.meta, '00', k.aktiv, '{j}', k.razina\n"
             f"  from jsonb_to_recordset($ex${J(fr)}$ex$::jsonb) as x(code text, frage text)\n"
             f"  join public.katalog_fragen k on k.zielgruppe = 'en-GB' and k.edition = '02' and k.code = x.code and k.razina = 'zajednicko'\n"
             f"on conflict do nothing;\n"
             f"insert into public.katalog_fragen_text as t (edition, zielgruppe, code, sprache, frage, grenzen, frage_quelle, qa)\n"
             f"select k.edition, '{zg}', x.code, '{j}', x.frage, null, x.frage, '00'\n"
             f"  from jsonb_to_recordset($ex${J(fr)}$ex$::jsonb) as x(code text, frage text)\n"
             f"  join public.katalog_fragen k on k.zielgruppe = '{zg}' and k.edition = '02' and k.code = x.code\n"
             f"on conflict (edition, zielgruppe, code, sprache) do update set frage = excluded.frage, grenzen = null, version = t.version + 1, geaendert = now();\n")
        odg = []
        for c, r in src.items():
            lista = []
            for a in r['ant']:
                t = sp.get(c, {}).get('ant', {}).get(a[0], {}).get(j)
                if not t or not str(t[0]).strip():
                    izv.append(f'{j}\t{a[0]}\tbez prijevoda'); continue
                lista.append({'code': a[0], 'frage': c, 'name': str(t[0]).strip(), 'aliase': [str(x).strip() for x in t[1:4] if str(x).strip()]})
            odg += cisti(j, lista, izv)
        for i, d in enumerate(dijelovi(odg), 2):
            pisi(f'{j}_{i:02d}_odgovori',
                 f"-- {zg}: odgovori ({len(d)}); status/aktiv/jackpot i pv iz en-GB\n"
                 f"insert into public.katalog_antworten (edition, zielgruppe, code, frage_code, status, jackpot, neu, qa, aktiv, quelle_sprache)\n"
                 f"select s.edition, '{zg}', x.code, x.frage, s.status, s.jackpot, s.neu, '00', s.aktiv, '{j}'\n"
                 f"  from jsonb_to_recordset($ex${J(d)}$ex$::jsonb) as x(code text, frage text)\n"
                 f"  join public.katalog_antworten s on s.zielgruppe = 'en-GB' and s.edition = '02' and s.code = x.code\n"
                 f"  join public.katalog_fragen k on k.zielgruppe = '{zg}' and k.edition = '02' and k.code = x.frage\n"
                 f"on conflict do nothing;\n"
                 f"insert into public.katalog_antworten_text as t (edition, zielgruppe, code, sprache, name, aliase, pv_monat, pv_quelle, pv_hinweis, pv_zeitraum, pv_excel, qa)\n"
                 f"select s.edition, '{zg}', x.code, '{j}', x.name, x.aliase, s.pv_monat, s.pv_quelle, s.pv_hinweis, s.pv_zeitraum, s.pv_excel, '00'\n"
                 f"  from jsonb_to_recordset($ex${J(d)}$ex$::jsonb) as x(code text, frage text, name text, aliase text[])\n"
                 f"  join public.katalog_antworten_text s on s.zielgruppe = 'en-GB' and s.edition = '02' and s.code = x.code and s.sprache = 'en'\n"
                 f"  join public.katalog_antworten a on a.zielgruppe = '{zg}' and a.edition = '02' and a.code = x.code\n"
                 f"on conflict (edition, zielgruppe, code, sprache) do update set name = excluded.name, aliase = excluded.aliase, version = t.version + 1, geaendert = now();\n")
        gn = [{'kod': g['kod'], 'name': g[j]} for g in gr if g.get(j)]
        pisi(f'{j}_90_gruppen_namen',
             f"-- {zg}: {len(gn)} naziva grupa\n"
             f"insert into public.gruppen_namen as t (zielgruppe, kod, name, qa)\n"
             f"select '{zg}', x.kod, x.name, 'ki' from jsonb_to_recordset($ex${J(gn)}$ex$::jsonb) as x(kod text, name text)\n"
             f"on conflict (zielgruppe, kod) do update set name = excluded.name, geaendert = now();\n")
        print(f'{zg}: pitanja {len(fr)}, odgovora {len(odg)}, grupa {len(gn)}')
    (D / 'sql_izvjestaj.tsv').write_text('\n'.join(izv) + '\n', encoding='utf-8')
    print('izvještaj', len(izv), '·', len(datoteke), 'datoteka, najveća', max(b for _, b in datoteke) // 1024, 'KB')


if __name__ == '__main__':
    main()
