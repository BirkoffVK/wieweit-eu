# Treći val prijevoda 152 zajedničkih pitanja: 19 jezika u 4 skupine (val3a…d). Postavlja mape, skripte i upute iz vala 1/2. 14. 12. 2026.
import json, shutil, re
from pathlib import Path
T = Path(__file__).parent
SK = {
 'a': (1300, {'pl': ('pl-PL', 'PL', 'Polski – Polska', 'poljski (Poljska)'), 'cs': ('cs-CZ', 'CZ', 'Čeština – Česko', 'češki (Češka)'),
              'sk': ('sk-SK', 'SK', 'Slovenčina – Slovensko', 'slovački (Slovačka)'), 'hu': ('hu-HU', 'HU', 'Magyar – Magyarország', 'mađarski (Mađarska)'),
              'uk': ('uk-UA', 'UA', 'Українська – Україна', 'ukrajinski (Ukrajina), ćirilica')}),
 'b': (1300, {'sv': ('sv-SE', 'SE', 'Svenska – Sverige', 'švedski (Švedska)'), 'nb': ('nb-NO', 'NO', 'Norsk – Norge', 'norveški bokmål (Norveška)'),
              'da': ('da-DK', 'DK', 'Dansk – Danmark', 'danski (Danska)'), 'fi': ('fi-FI', 'FI', 'Suomi – Suomi', 'finski (Finska)'),
              'is': ('is-IS', 'IS', 'Íslenska – Ísland', 'islandski (Island)')}),
 'c': (1300, {'et': ('et-EE', 'EE', 'Eesti – Eesti', 'estonski (Estonija)'), 'lv': ('lv-LV', 'LV', 'Latviešu – Latvija', 'latvijski (Latvija)'),
              'lt': ('lt-LT', 'LT', 'Lietuvių – Lietuva', 'litavski (Litva)'), 'ga': ('ga-IE', 'IE', 'Gaeilge – Éire', 'irski (Gaeilge, Irska)'),
              'mt': ('mt-MT', 'MT', 'Malti – Malta', 'malteški (Malta)')}),
 'd': (1600, {'ru': ('ru-RU', 'RU', 'Русский – Россия', 'ruski, ćirilica'), 'az': ('az-AZ', 'AZ', 'Azərbaycan dili – Azərbaycan', 'azerbajdžanski (latinica, ə ğ ı ş ç ö ü)'),
              'hy': ('hy-AM', 'AM', 'Հայերեն – Հայաստան', 'armenski (armensko pismo)'), 'ka': ('ka-GE', 'GE', 'ქართული – საქართველო', 'gruzijski (gruzijsko pismo)')}),
}
U2 = (T / 'prijevod_152_val2' / 'uputa.md').read_text(encoding='utf-8')
for s, (paket, J) in SK.items():
    D = T / f'prijevod_152_val3{s}'; (D / 'izvor').mkdir(parents=True, exist_ok=True)
    for f in ('izvor/en.json', 'izvor/grupe_en.json', 'prevedi.py', 'sql_bauen.py', 'pregled2.py'):
        shutil.copy(T / 'prijevod_152_val2' / f, D / f)
    jl = list(J)
    p = D / 'prevedi.py'; t = p.read_text(encoding='utf-8')
    t = t.replace("JEZICI = ['es', 'pt', 'brp']", f"JEZICI = {jl!r}").replace('PAKET = 2000', f'PAKET = {paket}')
    t = re.sub(r"def pismo_ok\(j, t\):.*?\n\n\n", "def pismo_ok(j, t):  # val 3: pisma po jeziku\n    PISMO = {'uk': '[Ѐ-ӿ]', 'ru': '[Ѐ-ӿ]', 'hy': '[԰-֏]', 'ka': '[Ⴀ-ჿ]'}\n    tuda = [rx for k, rx in {'c': '[Ѐ-ӿ]', 'g': '[Ͱ-Ͽ]', 'h': '[԰-֏]', 'k': '[Ⴀ-ჿ]'}.items() if rx != PISMO.get(j)]\n    return not any(re.search(rx, t) for rx in tuda)\n\n\n", t, flags=re.S)
    t = t.replace('Drugi val', f'Treći val ({s})').replace('es, pt, brp (pt-BR)', ', '.join(jl))
    p.write_text(t, encoding='utf-8')
    q = D / 'sql_bauen.py'; t = q.read_text(encoding='utf-8')
    t = t.replace("PREFIX = '20261214270000_val2_'", f"PREFIX = '2026121428{ 'abcd'.index(s) }000_val3{s}_'")
    t = re.sub(r"SKUPINE = \{.*?\}\n", 'SKUPINE = ' + repr({j: v[:3] for j, v in J.items()}) + '\n', t, flags=re.S)
    t = t.replace('Drugi val prijevoda 152 zajedničkih pitanja (es/pt/brp)', f"Treći val ({s}) prijevoda 152 zajedničkih pitanja ({'/'.join(jl)})")
    q.write_text(t, encoding='utf-8')
    jez = '\n'.join(f'- `{j}` {v[3]}' for j, v in J.items())
    pr = '{"c":"02.03.01_002",' + ','.join(f'"{j}":["…"]' for j in jl) + '}'
    u = U2.replace('na španjolski i portugalski', 'na ' + ', '.join(jl)).replace('prijevod_152_val2', f'prijevod_152_val3{s}')
    u = re.sub(r'## Jezici \(sva 3.*?\n\n## Pravila', f'## Jezici (svi {len(jl)} za svako pitanje i svaki odgovor)\n{jez}\n\nJezici s vlastitim pismom (ćirilica, armensko, gruzijsko) pišu naziv **svojim pismom**; latinicom samo marke i kratice koje se tamo stvarno tako pišu.\n\n## Pravila', u, flags=re.S)
    u = re.sub(r'```\n\{"c":"Q:.*?```', '```\n' + pr + '\n```', u, flags=re.S)
    u = u.replace('Svaki redak mora imati sva 3 jezika', f'Svaki redak mora imati svih {len(jl)} jezika').replace('(„Nombra …“, „Diz …“ / „Cite …“)', '')
    u = u.replace('(Londres, Viena, Colonia / Colónia, Carlomagno / Carlos Magno)', '').replace('(u Brazilu i Portugalu često različit!)', '')
    (D / 'uputa.md').write_text(u, encoding='utf-8')
    print(s, jl)
