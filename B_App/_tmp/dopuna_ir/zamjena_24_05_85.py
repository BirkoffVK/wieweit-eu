"""IR-EXYU: pitanje 24.05.85 „Navedi slavenski jezik.“ = zajedničko 24.05.03 → zamjena novim pitanjem 24.05.86 „pismo“ (Kresimir 14. 12. 2026).
Novo pitanje = nova šifra (pravilo projekta). Piše SQL u supabase/migrations/; izvodi Claude, zatim → Done/.
Pokretanje iz B_App: py -X utf8 _tmp/dopuna_ir/zamjena_24_05_85.py"""
import json
from pathlib import Path

ZG, ED, STARA, NOVA = 'hr-EXYU', '02', '24.05.85', '24.05.86'
RAZINA = 'ir:IR-EXYU'
DANAS = '2026-12-14'
PV = {5: 100000, 4: 30000, 3: 8000, 2: 2000, 1: 400}

PITANJE = {
    'hr': ('Navedi pismo kojim se piše ili se nekad pisalo.',
           'Vrijedi naziv pisma ili abecede (sustava znakova za pisanje), npr. latinica. Ne vrijede jezici, pojedinačna slova, fontovi ni tajne šifre.'),
    'bs': ('Navedi pismo kojim se piše ili se nekad pisalo.',
           'Vrijedi naziv pisma ili abecede (sistema znakova za pisanje), npr. latinica. Ne vrijede jezici, pojedinačna slova, fontovi ni tajne šifre.'),
    'sr': ('Navedi pismo kojim se piše ili se nekad pisalo.',
           'Važi naziv pisma ili azbuke (sistema znakova za pisanje), npr. latinica. Ne važe jezici, pojedinačna slova, fontovi ni tajne šifre.'),
    'sl': ('Navedi pisavo, s katero se piše ali se je nekoč pisalo.',
           'Velja ime pisave ali abecede (sistema znakov za pisanje), npr. latinica. Ne veljajo jeziki, posamezne črke, fonti ali tajne šifre.'),
    'mk': ('Наведи писмо со кое се пишува или се пишувало.',
           'Важи назив на писмо или азбука (систем на знаци за пишување), на пр. латиница. Не важат јазици, поединечни букви, фонтови ни тајни шифри.'),
    'sq': ('Përmendni një shkrim ose alfabet që përdoret ose është përdorur dikur.',
           'Vlen emri i një shkrimi ose alfabeti (sistem shenjash për të shkruar), p.sh. alfabeti latin. Nuk vlejnë gjuhët, shkronjat e veçanta, fontet ose kodet sekrete.'),
}

# poznatost, raketa, {jezik: [naziv, aliasi…]}
O = [
    (5, False, {'hr': ['Latinica', 'Latinsko pismo', 'Abeceda'], 'bs': ['Latinica', 'Latinsko pismo', 'Abeceda'], 'sr': ['Latinica', 'Latinsko pismo', 'Abeceda'],
                'sl': ['Latinica', 'Latinska pisava', 'Abeceda'], 'mk': ['Латиница', 'Латинско писмо'], 'sq': ['Alfabeti latin', 'Latinishtja', 'Shkrimi latin']}),
    (5, False, {'hr': ['Ćirilica', 'Azbuka'], 'bs': ['Ćirilica', 'Azbuka'], 'sr': ['Ćirilica', 'Azbuka'],
                'sl': ['Cirilica', 'Azbuka'], 'mk': ['Кирилица', 'Азбука'], 'sq': ['Cirilika', 'Alfabeti cirilik']}),
    (5, False, {'hr': ['Glagoljica'], 'bs': ['Glagoljica'], 'sr': ['Glagoljica'], 'sl': ['Glagolica'], 'mk': ['Глаголица'], 'sq': ['Glagolitika', 'Alfabeti glagolitik']}),
    (4, False, {'hr': ['Grčko pismo', 'Grčki alfabet', 'Alfabet'], 'bs': ['Grčko pismo', 'Grčki alfabet', 'Alfabet'], 'sr': ['Grčko pismo', 'Grčki alfabet', 'Alfabet'],
                'sl': ['Grška pisava', 'Grška abeceda', 'Alfabet'], 'mk': ['Грчко писмо', 'Грчка азбука', 'Алфабет'], 'sq': ['Alfabeti grek', 'Shkrimi grek']}),
    (4, False, {'hr': ['Hijeroglifi', 'Egipatski hijeroglifi', 'Hijeroglifsko pismo'], 'bs': ['Hijeroglifi', 'Egipatski hijeroglifi', 'Hijeroglifsko pismo'],
                'sr': ['Hijeroglifi', 'Egipatski hijeroglifi', 'Hijeroglifsko pismo'], 'sl': ['Hieroglifi', 'Egipčanski hieroglifi', 'Hieroglifska pisava'],
                'mk': ['Хиероглифи', 'Египетски хиероглифи'], 'sq': ['Hieroglifet', 'Hieroglifet egjiptiane']}),
    (4, True, {'hr': ['Brajevo pismo', 'Brailleovo pismo', 'Brajica'], 'bs': ['Brajevo pismo', 'Brailleovo pismo', 'Brajica'], 'sr': ['Brajevo pismo', 'Brajica'],
               'sl': ['Braillova pisava', 'Brajica'], 'mk': ['Брајово писмо', 'Брајова азбука'], 'sq': ['Alfabeti Braille', 'Braille']}),
    (4, False, {'hr': ['Kinesko pismo', 'Kineski znakovi', 'Hanzi'], 'bs': ['Kinesko pismo', 'Kineski znakovi', 'Hanzi'], 'sr': ['Kinesko pismo', 'Kineski znakovi', 'Hanzi'],
                'sl': ['Kitajska pisava', 'Kitajske pismenke', 'Hanzi'], 'mk': ['Кинеско писмо', 'Кинески знаци'], 'sq': ['Shkrimi kinez', 'Hanzi']}),
    (4, False, {'hr': ['Arapsko pismo', 'Arapski alfabet'], 'bs': ['Arapsko pismo', 'Arapski alfabet'], 'sr': ['Arapsko pismo', 'Arapski alfabet'],
                'sl': ['Arabska pisava', 'Arabska abeceda'], 'mk': ['Арапско писмо', 'Арапска азбука'], 'sq': ['Alfabeti arab', 'Shkrimi arab']}),
    (3, False, {'hr': ['Bosančica', 'Bosanska ćirilica', 'Begovica'], 'bs': ['Bosančica', 'Bosanska ćirilica', 'Begovica'], 'sr': ['Bosančica', 'Bosanska ćirilica'],
                'sl': ['Bosančica', 'Bosanska cirilica'], 'mk': ['Босанчица', 'Босанска кирилица'], 'sq': ['Bosançica', 'Cirilika boshnjake']}),
    (3, False, {'hr': ['Hebrejsko pismo', 'Hebrejski alfabet'], 'bs': ['Hebrejsko pismo', 'Hebrejski alfabet'], 'sr': ['Hebrejsko pismo', 'Hebrejski alfabet'],
                'sl': ['Hebrejska pisava', 'Hebrejska abeceda'], 'mk': ['Хебрејско писмо', 'Еврејско писмо'], 'sq': ['Alfabeti hebraik', 'Shkrimi hebraik']}),
    (3, False, {'hr': ['Klinasto pismo', 'Klinopis'], 'bs': ['Klinasto pismo', 'Klinopis'], 'sr': ['Klinasto pismo', 'Klinopis'],
                'sl': ['Klinopis', 'Klinasta pisava'], 'mk': ['Клинесто писмо', 'Клинопис'], 'sq': ['Shkrimi kuneiform', 'Kuneiformi']}),
    (3, True, {'hr': ['Runsko pismo', 'Rune', 'Runice', 'Futhark'], 'bs': ['Runsko pismo', 'Rune', 'Runice', 'Futhark'], 'sr': ['Runsko pismo', 'Rune', 'Futark'],
               'sl': ['Runska pisava', 'Rune', 'Futhark'], 'mk': ['Рунско писмо', 'Руни', 'Футарк'], 'sq': ['Shkrimi runik', 'Runat', 'Futhark']}),
    (3, False, {'hr': ['Japansko pismo'], 'bs': ['Japansko pismo'], 'sr': ['Japansko pismo'], 'sl': ['Japonska pisava'], 'mk': ['Јапонско писмо'], 'sq': ['Shkrimi japonez']}),
    (2, False, {'hr': ['Hiragana'], 'bs': ['Hiragana'], 'sr': ['Hiragana'], 'sl': ['Hiragana'], 'mk': ['Хирагана'], 'sq': ['Hiragana']}),
    (2, False, {'hr': ['Katakana'], 'bs': ['Katakana'], 'sr': ['Katakana'], 'sl': ['Katakana'], 'mk': ['Катакана'], 'sq': ['Katakana']}),
    (2, False, {'hr': ['Kanji', 'Kandži'], 'bs': ['Kanji', 'Kandži'], 'sr': ['Kandži', 'Kanji'], 'sl': ['Kandži', 'Kanji'], 'mk': ['Канџи', 'Канџи знаци'], 'sq': ['Kanji']}),
    (2, False, {'hr': ['Hangul', 'Korejsko pismo'], 'bs': ['Hangul', 'Korejsko pismo'], 'sr': ['Hangul', 'Korejsko pismo'], 'sl': ['Hangul', 'Korejska pisava'],
                'mk': ['Хангул', 'Корејско писмо'], 'sq': ['Hangul', 'Shkrimi korean']}),
    (2, False, {'hr': ['Arebica'], 'bs': ['Arebica', 'Arabica'], 'sr': ['Arebica'], 'sl': ['Arebica'], 'mk': ['Аребица'], 'sq': ['Arebica']}),
    (2, False, {'hr': ['Feničko pismo', 'Fenička abeceda', 'Feničanski alfabet'], 'bs': ['Feničko pismo', 'Fenička abeceda', 'Feničanski alfabet'],
                'sr': ['Feničansko pismo', 'Feničanska azbuka', 'Feničko pismo'], 'sl': ['Feničanska pisava', 'Feničanska abeceda'],
                'mk': ['Феникиско писмо', 'Феникиска азбука'], 'sq': ['Alfabeti fenikas', 'Shkrimi fenikas']}),
    (2, False, {'hr': ['Majansko pismo', 'Majanski hijeroglifi'], 'bs': ['Majansko pismo', 'Majanski hijeroglifi'], 'sr': ['Majansko pismo', 'Majanski hijeroglifi'],
                'sl': ['Majevska pisava', 'Majevski hieroglifi'], 'mk': ['Мајанско писмо', 'Мајански хиероглифи'], 'sq': ['Shkrimi maja', 'Hieroglifet maja']}),
    (2, False, {'hr': ['Stenografija', 'Brzopis'], 'bs': ['Stenografija', 'Brzopis'], 'sr': ['Stenografija', 'Brzopis'], 'sl': ['Stenografija', 'Hitropis'],
                'mk': ['Стенографија', 'Брзопис'], 'sq': ['Stenografia', 'Stenografi']}),
    (1, False, {'hr': ['Devanagari'], 'bs': ['Devanagari'], 'sr': ['Devanagari'], 'sl': ['Devanagari'], 'mk': ['Деванагари'], 'sq': ['Devanagari']}),
    (1, False, {'hr': ['Armensko pismo', 'Armenski alfabet'], 'bs': ['Armensko pismo', 'Armenski alfabet'], 'sr': ['Jermensko pismo', 'Jermenska azbuka'],
                'sl': ['Armenska pisava', 'Armenska abeceda'], 'mk': ['Ерменско писмо', 'Ерменска азбука'], 'sq': ['Alfabeti armen', 'Shkrimi armen']}),
    (1, False, {'hr': ['Gruzijsko pismo', 'Gruzijski alfabet'], 'bs': ['Gruzijsko pismo', 'Gruzijski alfabet'], 'sr': ['Gruzijsko pismo', 'Gruzijska azbuka'],
                'sl': ['Gruzijska pisava', 'Gruzijska abeceda'], 'mk': ['Грузиско писмо', 'Грузиска азбука'], 'sq': ['Alfabeti gjeorgjian', 'Shkrimi gjeorgjian']}),
    (1, False, {'hr': ['Tajlandsko pismo', 'Tajsko pismo'], 'bs': ['Tajlandsko pismo', 'Tajsko pismo'], 'sr': ['Tajlandsko pismo', 'Tajsko pismo'],
                'sl': ['Tajska pisava'], 'mk': ['Тајландско писмо', 'Тајско писмо'], 'sq': ['Shkrimi tajlandez', 'Shkrimi tai']}),
    (1, False, {'hr': ['Etiopsko pismo', 'Geez'], 'bs': ['Etiopsko pismo', 'Geez'], 'sr': ['Etiopsko pismo', 'Geez'], 'sl': ['Etiopska pisava', 'Geez'],
                'mk': ['Етиописко писмо', 'Геез'], 'sq': ['Shkrimi etiopas', 'Geez']}),
    (1, False, {'hr': ['Linear B', 'Linearno pismo B'], 'bs': ['Linear B', 'Linearno pismo B'], 'sr': ['Linear B', 'Linearno pismo B'], 'sl': ['Linear B', 'Linearna pisava B'],
                'mk': ['Линеарно Б', 'Линеарно писмо Б'], 'sq': ['Lineari B', 'Shkrimi Linear B']}),
    (1, False, {'hr': ['Ogamsko pismo', 'Ogam'], 'bs': ['Ogamsko pismo', 'Ogam'], 'sr': ['Ogamsko pismo', 'Ogam'], 'sl': ['Ogamska pisava', 'Ogam'],
                'mk': ['Огамско писмо', 'Огам'], 'sq': ['Shkrimi ogam', 'Ogam']}),
    (1, False, {'hr': ['Gotsko pismo', 'Gotski alfabet'], 'bs': ['Gotsko pismo', 'Gotski alfabet'], 'sr': ['Gotsko pismo', 'Gotska azbuka'],
                'sl': ['Gotska pisava', 'Gotska abeceda'], 'mk': ['Готско писмо', 'Готска азбука'], 'sq': ['Alfabeti gotik', 'Shkrimi gotik']}),
    (1, False, {'hr': ['Etruščansko pismo', 'Etrursko pismo'], 'bs': ['Etruščansko pismo', 'Etrursko pismo'], 'sr': ['Etrursko pismo', 'Etruščansko pismo'],
                'sl': ['Etruščanska pisava'], 'mk': ['Етрурско писмо', 'Етрушчанско писмо'], 'sq': ['Alfabeti etrusk', 'Shkrimi etrusk']}),
    (1, False, {'hr': ['Elbasansko pismo', 'Elbasanski alfabet'], 'bs': ['Elbasansko pismo', 'Elbasanski alfabet'], 'sr': ['Elbasansko pismo', 'Elbasanska azbuka'],
                'sl': ['Elbasanska pisava'], 'mk': ['Елбасанско писмо', 'Елбасанска азбука'], 'sq': ['Alfabeti i Elbasanit', 'Shkrimi i Elbasanit']}),
    (1, False, {'hr': ['Mongolsko pismo'], 'bs': ['Mongolsko pismo'], 'sr': ['Mongolsko pismo'], 'sl': ['Mongolska pisava'], 'mk': ['Монголско писмо'], 'sq': ['Shkrimi mongol']}),
    (1, False, {'hr': ['Tifinagh', 'Berbersko pismo'], 'bs': ['Tifinagh', 'Berbersko pismo'], 'sr': ['Tifinag', 'Berbersko pismo'], 'sl': ['Tifinag', 'Berberska pisava'],
                'mk': ['Тифинаг', 'Берберско писмо'], 'sq': ['Tifinagh', 'Shkrimi berber']}),
]

JEZICI = ['hr', 'bs', 'sr', 'sl', 'mk', 'sq']


def main():
    assert sum(1 for o in O if o[1]) == 2
    for p, _, t in O:
        assert set(t) == set(JEZICI), t
    top = sorted((o[0] for o in O), reverse=True)[:5]
    lak = max(1, min(10, round(2 * sum(top) / 5)))
    fr = [{'zielgruppe': ZG, 'edition': ED, 'code': NOVA, 'gruppe': '24', 'untergruppe': '24.05', 'razina': RAZINA,
           'typ': 'offen', 'komplett': False, 'kurzliste': False, 'leichtigkeit': lak, 'aktiv': True, 'freigabe': False,
           'status': 'bereit', 'status_katalog': 'Spremno', 'qa': '00', 'version': 1, 'antworten_art': 'universal', 'geltung': RAZINA,
           'quelle': f'claude {DANAS} (IR-EXYU, zamjena za 24.05.85)', 'quelle_sprache': 'hr', 'stand': DANAS, 'meta': {}}]
    ft = [{'zielgruppe': ZG, 'edition': ED, 'code': NOVA, 'sprache': j, 'frage': PITANJE[j][0], 'grenzen': PITANJE[j][1], 'qa': '00', 'version': 1}
          for j in JEZICI]
    an, at = [], []
    for i, (p, raketa, t) in enumerate(O, 1):
        k = f'{NOVA}_{i:03d}'
        an.append({'zielgruppe': ZG, 'edition': ED, 'code': k, 'frage_code': NOVA, 'status': 'Aktivno', 'aktiv': True,
                   'jackpot': raketa, 'qa': '00', 'version': 1, 'quelle_sprache': 'hr'})
        for j in JEZICI:
            at.append({'zielgruppe': ZG, 'edition': ED, 'code': k, 'sprache': j, 'name': t[j][0], 'aliase': t[j][1:],
                       'pv_monat': PV[p], 'pv_quelle': 'schaetzung', 'pv_hinweis': f'Claude poznatost 1–5, {DANAS}', 'qa': '00', 'version': 1})
    lit = lambda o: "$j$" + json.dumps(o, ensure_ascii=False) + "$j$"
    ins = lambda tab, rows: (f'insert into public.{tab} ({", ".join(rows[0])})\n'
                             f'select {", ".join(rows[0])} from jsonb_populate_recordset(null::public.{tab}, {lit(rows)}::jsonb);\n')
    w = f"zielgruppe = '{ZG}' and edition = '{ED}'"
    s = (f'-- IR-EXYU: 24.05.85 „Navedi slavenski jezik.“ je isto pitanje kao zajedničko 24.05.03 → brisanje i novo pitanje {NOVA} „pismo“\n'
         f'-- (Kresimir 14. 12. 2026). {len(O)} odgovora × {len(JEZICI)} jezika, 2 rakete, bez odobrenja.\n'
         'begin;\n'
         f"delete from public.katalog_antworten_text where {w} and code like '{STARA}\\_%';\n"
         f"delete from public.katalog_antworten where {w} and frage_code = '{STARA}';\n"
         f"delete from public.katalog_fragen_text where {w} and code = '{STARA}';\n"
         f"delete from public.katalog_fragen where {w} and code = '{STARA}';\n"
         + ins('katalog_fragen', fr) + ins('katalog_fragen_text', ft) + ins('katalog_antworten', an) + ins('katalog_antworten_text', at)
         + 'commit;\n')
    mig = Path(__file__).resolve().parents[2] / 'supabase' / 'migrations' / '20261214200000_ir_exyu_24_05_85_zamjena.sql'
    mig.write_text(s, encoding='utf-8')
    print(mig, f'{len(O)} odgovora, leichtigkeit {lak}, {len(s.encode()) // 1024} KB')


if __name__ == '__main__':
    main()
