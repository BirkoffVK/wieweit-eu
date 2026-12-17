# Wie weit? – neutralne zastave IR liga (15. 12. 2026). Pokretanje: py ir_zastave_svg.py → svg/zastave/<znak>.svg
# Zastava = pravokutnik 3:2 u boji lige (Blender, render_ikone.py › zastava()) + jedan simbol (W bijela, G žuta, D tamna).
# Pravila (90-10): bez teksta, bez uzoraka stvarnih zastava, grbova i znamenitih građevina; jedan motiv, čitljiv na 20 px.
import math, os
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ikone_svg.py'), encoding='utf-8').read()
exec(_src[:_src.index('base = os.path.dirname')])  # pomoćne funkcije i boje (G, D, W) iz ikona kategorija

# boja lige (pozadina zastave); susjedne lige jasno različite
ZASTAVA_FARBE = {
    'ir-dach': '#2F5FA8', 'ir-nord': '#4FA9CF', 'ir-exyu': '#14998F', 'ir-brit': '#3C8D46', 'ir-istok': '#6F8A26',
    'ir-apen': '#C2553D', 'ir-iber': '#E07F22', 'ir-benelux': '#CF4F7C', 'ir-frmc': '#7B52B5', 'ir-jie': '#8B5E3C',
    'ir-simplon': '#9E2F4F', 'ir-v4': '#C9A227',
}

def vrh_vijadukt():  # DACH: alpski vrhovi i jela
    return [PG([(44, 80), (70, 34), (96, 80)], G), PG([(4, 80), (42, 12), (80, 80)], W),
            PG([(28, 37), (42, 12), (56, 37), (49, 42), (42, 34), (35, 42)], D),
            PG([(14, 66), (26, 46), (38, 66)], D), PG([(10, 80), (26, 56), (42, 80)], D), R(23, 78, 6, 12, D, 1),
            R(2, 88, 96, 7, W, 3.5)]

def jedrilica():  # Ex-YU: jedrilica, otočić i valovi
    return [PG([(48, 6), (48, 64), (16, 64)], W), PG([(54, 14), (54, 64), (86, 64)], G), R(48, 6, 5, 62, D),
            P('M10 68 L90 68 L80 82 L20 82 Z', D),
            THICK((4, 92), (27, 84), (50, 92), 5, W), THICK((50, 92), (73, 84), (96, 92), 5, W)]

def svjetionik():  # Britanski otoci: svjetionik na stijeni
    return [PG([(36, 84), (40, 30), (60, 30), (64, 84)], W), PG([(37.5, 64), (38.6, 50), (61.4, 50), (62.5, 64)], G),
            R(36, 18, 28, 12, G, 2), PG([(32, 18), (50, 4), (68, 18)], D), R(34, 28, 32, 4, D),
            PG([(70, 20), (96, 10), (96, 30)], G), PG([(30, 20), (4, 10), (4, 30)], G),
            P('M14 96 C18 84 30 80 50 82 C70 80 82 84 86 96 Z', D)]

def grozd():  # Francuska i Monako: grozd s listom
    out = [THICK((50, 20), (52, 10), (60, 4), 5, D), LEAF(70, 16, 17, 9, -20, W), THICK((62, 18), (70, 16), (82, 12), 2.5, D)]
    for x, y in ((34, 30), (50, 30), (66, 30), (26, 46), (42, 46), (58, 46), (74, 46), (34, 62), (50, 62), (66, 62), (42, 78), (58, 78), (50, 93)):
        out.append(C(x, y, 9, G))
    return out

def sunce_more():  # Iberija: sunce nad morem
    return RAYS(50, 46, 26, 42, 9, 12, G) + [C(50, 46, 22, G), R(2, 64, 96, 10, W, 5),
            R(14, 78, 72, 8, W, 4), R(28, 90, 44, 7, W, 3.5)]

def maslina():  # Apenini i Malta: čempresi na brežuljku i sunce
    def cempres(x, y, h, w, c):
        return P(f'M{x} {y - h} C{x + w * 0.9} {y - h * 0.6} {x + w} {y - h * 0.15} {x + w * 0.45} {y} L{x - w * 0.45} {y} '
                 f'C{x - w} {y - h * 0.15} {x - w * 0.9} {y - h * 0.6} {x} {y - h} Z', c)
    return [C(74, 26, 13, G), P('M2 96 L2 76 C24 58 46 58 64 70 C76 62 88 62 98 68 L98 96 Z', W),
            cempres(26, 70, 58, 11, D), cempres(44, 66, 44, 9, D), cempres(60, 70, 32, 8, D)]

def vjetrenjaca():  # Benelux: vjetrenjača
    return [PG([(36, 94), (42, 40), (58, 40), (64, 94)], W), P('M38 42 C40 26 60 26 62 42 Z', D), R(45, 74, 10, 20, D, 4),
            RR(50, 38, 88, 10, 45, G), RR(50, 38, 88, 10, -45, G), C(50, 38, 6, D), R(32, 92, 36, 5, D, 2)]

def amfora():  # Jugoistok: amfora
    return [P('M40 8 L60 8 L58 18 C76 26 80 52 64 80 L56 94 L44 94 L36 80 C20 52 24 26 42 18 Z', W),
            P('M28 44 L72 44 C73 50 73 56 71 60 L29 60 C27 56 27 50 28 44 Z', G),
            THICK((42, 22), (24, 22), (32, 40), 5, D), THICK((58, 22), (76, 22), (68, 40), 5, D), R(38, 6, 24, 5, D, 2)]

def pahulja():  # Sjever i Baltik: pahulja
    out = [C(50, 50, 8, W)]
    for k in range(6):
        a = math.radians(90 + 60 * k); ex, ey = 50 + 44 * math.cos(a), 50 + 44 * math.sin(a)
        out.append(SEG(50, 50, ex, ey, 7, W))
        for d in (20, 31):
            mx, my = 50 + d * math.cos(a), 50 + d * math.sin(a)
            for s in (1, -1):
                b = a + s * math.radians(50); out.append(SEG(mx, my, mx + 12 * math.cos(b), my + 12 * math.sin(b), 5, W))
    out.append(C(50, 50, 4, G))
    return out

def caj():  # Turska (Simplon): čaša čaja u obliku tulipana na tanjuriću
    return [P('M30 10 L70 10 C70 24 60 32 60 44 C60 58 72 64 72 78 C72 88 64 92 50 92 C36 92 28 88 28 78 C28 64 40 58 40 44 C40 32 30 24 30 10 Z', W),
            P('M36 26 L64 26 C62 32 58 38 58 44 C58 58 68 64 68 77 C68 85 62 88 50 88 C38 88 32 85 32 77 C32 64 42 58 42 44 C42 38 38 32 36 26 Z', G),
            R(8, 90, 84, 8, D, 4), R(26, 6, 48, 6, W, 3)]

def suncokret():  # Istok i Kavkaz: suncokret
    out = []
    for k in range(14):
        a = 360 * k / 14; out.append(LEAF(50 + 30 * math.cos(math.radians(a)), 50 + 30 * math.sin(math.radians(a)), 15, 7, a, G))
    out += [C(50, 50, 22, D)]
    for k in range(7):
        a = math.radians(360 * k / 7); out.append(C(50 + 12 * math.cos(a), 50 + 12 * math.sin(a), 2.8, G))
    out.append(C(50, 50, 3, G))
    return out

def tulipan():  # Visegrád (V4): narodni tulipan s dva lista (vez PL, CZ, SK, HU)
    return [SEG(50, 92, 50, 48, 5, D), LEAF(37, 72, 15, 6, 35, W), LEAF(63, 72, 15, 6, -35, W),
            P('M28 18 C40 24 48 38 50 52 C38 52 26 44 28 18 Z', W), P('M72 18 C60 24 52 38 50 52 C62 52 74 44 72 18 Z', W),
            P('M50 8 C61 20 62 38 50 52 C38 38 39 20 50 8 Z', W), C(50, 40, 5, G), R(30, 90, 40, 6, D, 3)]

ZASTAVE = {
    'ir-v4': tulipan(),
    'ir-dach': vrh_vijadukt(), 'ir-exyu': jedrilica(), 'ir-brit': svjetionik(), 'ir-frmc': grozd(), 'ir-iber': sunce_more(),
    'ir-apen': maslina(), 'ir-benelux': vjetrenjaca(), 'ir-jie': amfora(), 'ir-nord': pahulja(), 'ir-simplon': caj(), 'ir-istok': suncokret(),
}
ZASTAVE = {k: [x for el in v for x in (el if isinstance(el, list) else [el])] for k, v in ZASTAVE.items()}

if __name__ == '__main__':
    base = os.path.dirname(os.path.abspath(__file__)); os.makedirs(os.path.join(base, 'svg', 'zastave'), exist_ok=True)
    for k, parts in ZASTAVE.items():
        open(os.path.join(base, 'svg', 'zastave', k + '.svg'), 'w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">' + ''.join(parts) + '</svg>')
    print(len(ZASTAVE))
