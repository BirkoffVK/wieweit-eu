# 108-18: usporedba lib/zahlenJezici.ts s ICU „spellout“ iz Windowsa (icu.dll). Ulaz: ispis.json {N, out: {jezik: {w, o}}}. Razlike pregledava Claude: ICU nije uvijek u pravu.
import ctypes as C, json, sys, unicodedata
from collections import OrderedDict
sys.stdout.reconfigure(encoding='utf-8')
d = C.WinDLL('icu.dll'); H = C.c_void_p; I = C.POINTER(C.c_int)
d.unum_open.restype = H; d.unum_open.argtypes = [C.c_int, C.c_wchar_p, C.c_int, C.c_char_p, C.c_void_p, I]
d.unum_formatInt64.argtypes = [H, C.c_int64, C.c_wchar_p, C.c_int, C.c_void_p, I]; d.unum_setTextAttribute.argtypes = [H, C.c_int, C.c_wchar_p, C.c_int, I]
def otvori(loc, skup):
    e = C.c_int(0); h = d.unum_open(5, None, 0, loc.encode(), None, C.byref(e)); e = C.c_int(0); d.unum_setTextAttribute(h, 6, '%spellout-' + skup, -1, C.byref(e)); return h if e.value <= 0 else None
B = C.create_unicode_buffer(500)
def f(h, n): e = C.c_int(0); d.unum_formatInt64(h, n, B, 500, None, C.byref(e)); return B.value.replace('\u00ad', '')
def cist(x): return unicodedata.normalize('NFC', x).replace('ʼ', '’').replace("'", '’').replace('ş', 'ș').replace('ţ', 'ț')
ORD = {'fr': 'ordinal-masculine', 'it': 'ordinal-masculine', 'es': 'ordinal-masculine', 'pt': 'ordinal-masculine', 'ca': 'ordinal-masculine', 'nl': 'ordinal', 'da': 'ordinal-common', 'nb': 'ordinal-masculine', 'sv': 'ordinal-neuter', 'lb': 'ordinal-masculine', 'ru': 'ordinal-masculine', 'bg': 'ordinal-masculine', 'el': 'ordinal-masculine', 'fi': 'ordinal', 'hu': 'ordinal', 'tr': 'ordinal', 'az': 'ordinal'}
# poznate razlike (ICU griješi ili su oba oblika ispravna): regex na ICU zapis, zatim se uspoređuje bez razmaka, crtica i zareza
import re
CIR = str.maketrans('абвгдђежзијклљмнњопрстћуфхцчџш', 'abvgdđežziјklљmnњoprstćufhcčџš')
P = {'bs': [('jedenaest', 'jedanaest'), ('šestnaest', 'šesnaest'), ('dvesta', 'dvjesto'), ('trista', 'tristo'), ('dve ', 'dvije '), ('^hiljadu?|jedna hiljada', 'hiljadu')], 'sr': [], 'sl': [('štrin', 'štirin'), ('asem', 'osem'), ('dvije', 'dva'), ('tisuć[ae]', 'tisoč'), ('jedna ', '')],
     'mk': [('еднасто', 'сто')], 'bg': [('йсет', 'десет')], 'cs': [('jeden', 'jedna')], 'ru': [('^одна тысяча', 'тысяча')], 'uk': [('^одна тисяча', 'тисяча')], 'sk': [('jednasto', 'sto'), ('jedna tisíc', 'tisíc')], 'lv': [], 'et': [('ükssada', 'sada'), ('üks tuhat', 'tuhat')],
     'el': [('εννεν', 'ενεν'), ('χίλιάδες', 'χιλιάδες')], 'az': [('atmıș', 'altmış'), ('səqsən', 'səksən'), ('ș', 'ş')], 'tr': [('ș', 'ş')], 'hy': [('իննաս', 'իննս'), ('տասն$', 'տասը')], 'ka': [('თრვ', 'თვრ')], 'fr': [], 'pt': [('dezess', 'dezass'), ('dezen', 'dezan')],
     'ro': [('patruspre', 'paispre'), ('șasespre', 'șaispre'), ('șasez', 'șaiz')], 'lb': [('an(?=[vfs])', 'a')], 'da': [('^hundrede', 'et hundrede')], 'nb': [('é', 'e')], 'sv': [('^etthundra', 'hundra'), ('^ettusen', 'tusen')], 'is': [('sjó', 'sjö')], 'it': [('unmila', 'unomila')]}
def nor(j, x, icu=False):
    x = cist(x)
    if icu:
        for a, b in P.get(j, []): x = re.sub(cist(a), cist(b), x)
        if j == 'sr': x = ''.join({'љ': 'lj', 'њ': 'nj', 'џ': 'dž', 'ј': 'j'}.get(c, c) for c in x.translate(CIR))
    return re.sub('[ ,-]', '', x)
D = json.load(open(sys.argv[1], encoding='utf-8')); N = D['N']; samo = sys.argv[2:]
for j, x in D['out'].items():
    if samo and j not in samo: continue
    skup = 'cardinal' if j in ('nl', 'et', 'fi', 'hu', 'ga', 'tr', 'az', 'hy', 'ka') else 'numbering'
    for ime, brojevi, mi, s in (('BROJ', N, x['w'], skup), ('REDNI', range(1, 1001), x['o'], ORD.get(j))):
        if any(not w or 'undefined' in w or '  ' in w or w != w.strip() or w != unicodedata.normalize('NFC', w) for w in mi): print(j, ime, 'NEISPRAVNO', [w for w in mi if not w or 'undefined' in w or '  ' in w][:5])
        dup = len(mi) - len(set(zip(brojevi, mi))); isti = len(set(mi)) != len(set(brojevi))
        if isti: print(j, ime, 'ISTI ZAPIS ZA RAZNE BROJEVE')
        h = otvori(j, s) if s and j != 'la' else None
        if not h: print(f'{j} {ime}: bez ICU'); continue
        raz = OrderedDict((n, (a, cist(f(h, n)))) for n, a in zip(brojevi, mi) if nor(j, a) != nor(j, f(h, n), True))
        print(f'{j} {ime}: razlika {len(raz)}/{len(mi)}', ' | '.join(f'{n}: {a} ≠ {b}' for n, (a, b) in list(raz.items())[:7]))
