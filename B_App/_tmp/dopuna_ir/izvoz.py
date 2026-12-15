"""Dopuna IR lista (Gemini / ChatGPT) – izvoz pitanja IR regije iz baze u pakete za običan chat (kao dopuna_152_en).
Modeli dobivaju SAMO pitanja (bez postojećih odgovora) i slažu popis na jeziku izvora regije.
IR liste se zaključavaju kod objave (Kresimir 14. 12. 2026) – ovo je jedina dopuna prije objave.
Pokretanje iz B_App: py -X utf8 _tmp/dopuna_ir/izvoz.py [DACH|EXYU ...]   (zadano: obje)
Samo čita bazu. Izlaz: _tmp/dopuna_ir/<regija>/paketi/paket_NN.md + <regija>/izvoz.json (pitanja + postojeći odgovori, za spajanje)."""
import json, subprocess, sys
from pathlib import Path

OVDJE = Path(__file__).parent
PO_PAKETU = 5
REGIJE = {
    'DACH': {'izvor': 'de-DACH', 'jezik': 'de', 'uputa': 'uputa_dach.md'},
    'EXYU': {'izvor': 'hr-EXYU', 'jezik': 'hr', 'uputa': 'uputa_exyu.md'},
}
# Ostale IR lige (14. 12. 2026): zajednička uputa uputa_ir.md s podacima regije
def _r(izvor, jezik, mapa, regija, drzave, jezik_en, pravopis, alias, pitanje, primjer):
    return {'izvor': izvor, 'jezik': jezik, 'mapa': mapa, 'uputa': 'uputa_ir.md', 'polja': {
        '{REGIJA}': regija, '{DRZAVE}': drzave, '{JEZIK}': jezik_en, '{PRAVOPIS}': pravopis, '{ALIAS}': alias,
        '{PRIMJER_PITANJE}': pitanje, '{PRIMJER}': ',\n'.join('    ' + json.dumps(x, ensure_ascii=False) for x in primjer)}}
REGIJE.update({
    'BRIT': _r('en-BRIT', 'en', 'brit', 'British Isles', 'the United Kingdom (England, Scotland, Wales, Northern Ireland) and Ireland',
               'English', 'British spelling', '**Scottish, Irish or Welsh English word or spelling variant for the same thing** (e.g. swede / turnip / neep)',
               'Name a vegetable', [['Aubergine', 'Eggplant'], ['Courgette', 'Zucchini'], ['Swede', 'Neep']]),
    'FR': _r('fr-FRMC', 'fr', 'fr', 'France and Monaco', 'France and Monaco', 'French', 'standard spelling with accents',
             '**regional French word for the same thing** (e.g. pomme de terre / patate)', 'Cite un légume',
             [['Aubergine'], ['Courgette'], ['Pomme de terre', 'Patate']]),
    'APEN': _r('it-APEN', 'it', 'apen', 'Italy and Malta', 'Italy, San Marino, Vatican City and Malta', 'Italian', 'standard spelling with accents',
               '**regional Italian word for the same thing** (e.g. anguria / cocomero)', 'Nomina una verdura',
               [['Melanzana'], ['Zucchina', 'Zucchino'], ['Anguria', 'Cocomero']]),
    'IBER': _r('es-IBER', 'es', 'iber', 'Iberian Peninsula', 'Spain, Portugal, Andorra and Gibraltar', 'Spanish (Spain)', 'standard spelling with accents and ñ',
               '**regional Spanish word for the same thing** (e.g. judía verde / habichuela)', 'Nombra una verdura',
               [['Berenjena'], ['Calabacín'], ['Judía verde', 'Habichuela']]),
    'BENELUX': _r('nl-BENELUX', 'nl', 'benelux', 'Benelux', 'the Netherlands, Belgium and Luxembourg', 'Dutch', 'standard spelling',
                  '**Flemish (Belgian Dutch) word for the same thing** (e.g. paprika / kroot)', 'Noem een groente',
                  [['Aubergine'], ['Courgette'], ['Rode biet', 'Kroot']]),
    'V4': _r('pl-V4', 'pl', 'v4', 'Central Europe', 'Poland, Czechia, Slovakia and Hungary', 'Polish', 'standard spelling with ą, ę, ł, ó, ś, ź, ż, ć, ń',
             '**regional Polish word for the same thing** (e.g. ziemniak / kartofel / pyra)', 'Wymień warzywo',
             [['Bakłażan', 'Oberżyna'], ['Cukinia'], ['Ziemniak', 'Kartofel', 'Pyra']]),
    'NORD': _r('sv-NORD', 'sv', 'nord', 'Nordic and Baltic countries', 'Sweden, Norway, Denmark, Finland, Iceland, Estonia, Latvia and Lithuania',
               'Swedish', 'standard spelling with å, ä, ö', '**regional or Finland-Swedish word for the same thing**', 'Nämn en grönsak',
               [['Aubergine'], ['Zucchini', 'Squash'], ['Kålrot', 'Rotabagge']]),
    'JIE': _r('ro-JIE', 'ro', 'jie', 'South-East Europe', 'Romania, Moldova, Bulgaria, Greece and Albania', 'Romanian',
              'standard spelling with ă, â, î, ș, ț', '**regional or Moldovan word for the same thing** (e.g. roșie / pătlăgea roșie)', 'Numește o legumă',
              [['Vânătă'], ['Dovlecel'], ['Roșie', 'Pătlăgea roșie']]),
    'ISTOK': _r('uk-ISTOK', 'uk', 'istok', 'East and Caucasus', 'Ukraine, Georgia, Armenia and Azerbaijan', 'Ukrainian',
                'Cyrillic script, Ukrainian spelling – no Russian words or Russian spellings', '**regional Ukrainian word for the same thing**',
                'Назви овоч', [['Баклажан', 'Синенький'], ['Кабачок'], ['Картопля', 'Бульба']]),
    'TR': _r('tr-SIMPLON', 'tr', 'simplon', 'Turkey and Turkish diaspora',
             'Turkey and among Turkish speakers in Germany, Austria, Switzerland, France, the Netherlands and Belgium', 'Turkish',
             'standard spelling with ç, ğ, ı, İ, ö, ş, ü', '**regional Turkish word for the same thing**',
             'Bir sebze söyle', [['Patlıcan'], ['Kabak'], ['Biber']]),
})


def upit(sql):
    r = subprocess.run(['npx', 'supabase', 'db', 'query', '--remote', '--read-only', '--output-format', 'json', sql],
                       capture_output=True, text=True, encoding='utf-8', shell=True)
    t = r.stdout
    return json.loads(t[t.index('{'):])['rows']


def samo_pitanja(dio):
    d = lambda x: json.dumps(x, ensure_ascii=False)
    return '[\n' + ',\n'.join('  ' + d({'question_code': x['question_code'], 'question': x['question'], 'note': x['note']}) for x in dio) + '\n]'


def regija(ime):
    r = REGIJE[ime]
    zg, j = r['izvor'], r['jezik']
    pitanja = upit(
        "select t.code, t.frage, t.grenzen from katalog_fragen_text t join katalog_fragen f "
        "on f.zielgruppe=t.zielgruppe and f.edition=t.edition and f.code=t.code "
        f"where t.zielgruppe='{zg}' and t.edition='02' and t.sprache='{j}' and f.razina='ir:IR-{ime}' order by t.code")
    odg = upit(
        "select a.frage_code, a.code, t.name, t.aliase, t.pv_monat from katalog_antworten a "
        "join katalog_antworten_text t on t.zielgruppe=a.zielgruppe and t.edition=a.edition and t.code=a.code "
        f"and t.sprache='{j}' where a.zielgruppe='{zg}' and a.edition='02' and a.aktiv order by a.code")
    po = {}
    for o in odg:
        po.setdefault(o['frage_code'], []).append(o)
    nema = [p['code'] for p in pitanja if p['code'] not in po]
    assert not nema, nema
    sve = [{'question_code': p['code'], 'question': p['frage'], 'note': p['grenzen'] or None,
            'answers': [{'code': o['code'], 'name': o['name'], 'aliases': o['aliase'] or [], 'monthly_views': o['pv_monat']}
                        for o in po[p['code']]]} for p in pitanja]
    mapa = OVDJE / r.get('mapa', ime.lower())
    (mapa / 'paketi').mkdir(parents=True, exist_ok=True)
    (mapa / 'izvoz.json').write_text(json.dumps(sve, ensure_ascii=False, indent=1), encoding='utf-8')
    uputa = (OVDJE / r['uputa']).read_text(encoding='utf-8')
    for i in range(0, len(sve), PO_PAKETU):
        br = i // PO_PAKETU + 1
        dio = sve[i:i + PO_PAKETU]
        txt = uputa
        for k, v in r.get('polja', {}).items():
            txt = txt.replace(k, v)
        txt = txt.replace('{PAKET}', f'{br:02d}').replace('{N}', str(len(dio))) + '\n```json\n' + samo_pitanja(dio) + '\n```\n'
        (mapa / 'paketi' / f'paket_{br:02d}.md').write_text(txt, encoding='utf-8')
    print(f'{ime}: {len(sve)} pitanja, {sum(len(x["answers"]) for x in sve)} postojećih odgovora, '
          f'{(len(sve) + PO_PAKETU - 1) // PO_PAKETU} paketa')


if __name__ == '__main__':
    for ime in (sys.argv[1:] or [k for k in REGIJE if k not in ('DACH', 'EXYU')]):
        regija(ime.upper())
