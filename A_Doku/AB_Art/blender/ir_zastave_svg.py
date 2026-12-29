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
    # 28. 12. 2026: izvan Europe
    'ir-andi': '#A63A8F', 'ir-konus': '#9AD0EC', 'ir-mxca': '#F08A1D', 'ir-karib': '#16B5A5', 'ir-au': '#C0452C', 'ir-ca-e': '#2B4BA3', 'ir-ca-w': '#7A4E2D',
    'ir-us-ne': '#4A6E96', 'ir-us-mw': '#E3B505', 'ir-us-se': '#F07FA0', 'ir-us-sc': '#B98A55', 'ir-us-mt': '#3F9B4B', 'ir-us-pac': '#1286B0',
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

# ---------- 28. 12. 2026: 13 IR liga izvan Europe (Krešimir odobrio simbole i boje) ----------
def _zrcalo(pts): return [(100 - x, y) for x, y in pts]

def ljama():  # Andean countries: ljama s prekrivačem
    return [C(16, 47, 6, W), R(24, 62, 8, 30, W, 2), R(36, 62, 7, 30, G, 2), R(50, 62, 7, 30, G, 2), R(60, 62, 8, 30, W, 2),
            P('M16 52 C16 42 24 40 32 40 L56 42 C60 34 60 24 61 15 C62 8 70 6 76 8 L88 13 C93 15 92 22 87 23 L76 25 C75 36 76 48 74 56 C72 66 66 69 58 69 L28 69 C20 69 16 62 16 52 Z', W),
            P('M28 36 L52 37 L54 60 L27 60 Z', G), R(26.5, 52, 28, 5, D, 1), LEAF(63, 2, 9, 3.6, 80, G), LEAF(71, 2, 9, 3.6, 100, W),
            C(76, 15, 2.6, D), R(12, 91, 70, 6, D, 3)]

def pingvin():  # Southern Cone: pingvin
    return [P('M24 40 C10 52 6 68 10 80 C20 76 26 64 28 54 Z', G), P('M76 40 C90 52 94 68 90 80 C80 76 74 64 72 54 Z', G), E(37, 95, 13, 5, G), E(63, 95, 13, 5, G),
            P('M50 2 C66 2 71 16 71 28 C84 44 84 84 66 94 L34 94 C16 84 16 44 29 28 C29 16 34 2 50 2 Z', D),
            P('M50 36 C68 36 72 54 70 72 C68 86 60 90 50 90 C40 90 32 86 30 72 C28 54 32 36 50 36 Z', W),
            C(42, 18, 7, W), C(58, 18, 7, W), C(43, 18, 3, D), C(57, 18, 3, D), PG([(42, 25), (58, 25), (50, 37)], G)]

def tukan():  # Mexico and Central America: tukan na grani
    return [P('M36 6 C50 2 58 14 57 28 C58 46 52 62 40 72 L24 98 L12 95 L20 70 C12 54 16 18 36 6 Z', D),
            P('M53 14 C70 4 92 10 98 32 C99 42 94 46 91 39 C86 31 72 33 55 34 Z', W), P('M88 17 C95 21 98 27 98 34 C99 42 94 46 91 39 C89 36 87 34 85 33 Z', G),
            P('M55 36 C54 50 46 56 38 51 C34 44 38 35 46 33 Z', W), C(44, 20, 6.5, W), C(44, 20, 3, D), LEAF(26, 58, 17, 6.5, 118, G), R(4, 74, 92, 7, G, 3.5)]

def palma():  # Caribbean: kokosova palma na otoku
    def grana(ex, ey, bx, by, w, c):  # list palme od krošnje (54, 30) do vrha
        return P(f'M54 30 C{bx} {by - w} {bx} {by - w} {ex} {ey} C{bx} {by + w} {bx} {by + w} 54 30 Z', c)
    return [P('M8 88 C20 68 80 68 92 88 Z', G), THICK((44, 80), (44, 52), (54, 32), 7, D),
            grana(12, 52, 22, 24, 11, G), grana(96, 52, 86, 24, 11, G), grana(6, 28, 28, 12, 11, W), grana(100, 28, 80, 12, 11, W), LEAF(47, 13, 17, 6.5, 65, W), LEAF(63, 13, 17, 6.5, 115, G),
            C(48, 35, 5.5, D), C(59, 36, 5.5, D), R(2, 86, 96, 8, W, 4)]

def klokan():  # Australia: klokan
    return [THICK((38, 76), (22, 96), (-2, 90), 8, W), LEAF(64, 6, 11, 4, 72, G), LEAF(72, 5, 11, 4, 95, W),
            P('M60 26 C52 30 48 38 40 46 C30 56 26 68 30 80 C36 86 48 86 54 80 C62 74 66 62 66 50 C68 42 71 36 73 29 L88 28 C94 27 94 20 89 18 L74 11 C64 10 60 16 60 26 Z', W),
            P('M34 60 C46 52 60 60 57 72 C55 80 48 84 46 89 L70 89 C75 89 75 97 70 97 L34 97 C31 92 34 86 37 82 C28 78 26 66 34 60 Z', G),
            THICK((65, 45), (77, 48), (77, 60), 5.5, G), C(76, 18, 2.6, D), C(90, 22, 2.6, D)]

def rep_kita():  # Eastern Canada: rep kita iz mora
    return [P('M50 40 C46 24 24 22 4 6 C2 30 16 46 38 50 C44 60 42 74 34 90 L66 90 C58 74 56 60 62 50 C84 46 98 30 96 6 C76 22 54 24 50 40 Z', W),
            THICK((2, 82), (17, 70), (34, 82), 7, G), THICK((34, 82), (50, 70), (66, 82), 7, G), THICK((66, 82), (83, 70), (98, 82), 7, G), R(2, 88, 96, 8, D, 4)]

def los():  # Western Canada: glava losa
    rog = [(42, 34), (30, 32), (25, 26), (29, 6), (19, 17), (13, 2), (9, 17), (0, 8), (0, 24), (8, 38), (22, 46), (42, 46)]
    return [PG(rog, W), PG(_zrcalo(rog), W), LEAF(28, 52, 12, 5, 160, G), LEAF(72, 52, 12, 5, 20, G),
            P('M36 32 C44 28 56 28 64 32 C68 48 63 58 63 70 C67 88 60 98 50 98 C40 98 33 88 37 70 C37 58 32 48 36 32 Z', G),
            C(42, 52, 3.2, D), C(58, 52, 3.2, D), E(50, 84, 11, 9, D)]

def neboderi():  # US - Northeast: neboderi
    def prozori(x, y, nx, ny, c, dx=9, dy=14): return [R(x + i * dx, y + j * dy, 4.6, 6.5, c, 1) for i in range(nx) for j in range(ny)]
    return [R(4, 44, 21, 48, W, 1), R(27, 22, 22, 70, G, 1), PG([(32, 22), (38, 2), (44, 22)], G), R(51, 34, 21, 58, W, 1), PG([(51, 34), (72, 22), (72, 34)], W),
            R(74, 54, 22, 38, G, 1)] + prozori(8, 52, 2, 3, G) + prozori(31.2, 30, 2, 4, W) + prozori(54.8, 42, 2, 3, G) + prozori(78.2, 62, 2, 2, W) + [R(0, 90, 100, 7, D, 3)]

def kukuruz():  # US - Midwest: klip kukuruza
    out = [P('M50 2 C68 8 71 42 66 72 L34 72 C29 42 32 8 50 2 Z', W)]
    for j, (y, n) in enumerate(((14, 2), (24, 3), (34, 3), (44, 3), (54, 3), (64, 3))):
        for i in range(n): out.append(E(50 + (i - (n - 1) / 2) * 10, y, 3.9, 3.6, G))
    return out + [P('M50 98 C24 90 14 62 20 34 C36 46 48 66 50 98 Z', D), P('M50 98 C76 90 86 62 80 34 C64 46 52 66 50 98 Z', D)]

def breskva():  # US - Southeast: breskva s listom
    return [P('M50 28 C66 14 94 26 92 56 C90 82 66 96 50 96 C34 96 10 82 8 56 C6 26 34 14 50 28 Z', W), THICK((50, 29), (39, 50), (45, 70), 4.5, G),
            THICK((50, 30), (48, 16), (55, 5), 5.5, D), LEAF(74, 13, 19, 8, 12, D)]

def sesir():  # US - South Central: kaubojski šešir
    return [P('M2 56 C12 52 20 68 50 68 C80 68 88 52 98 56 C96 78 76 86 50 86 C24 86 4 78 2 56 Z', W),
            P('M22 66 C26 44 28 20 39 16 C45 14 46 23 50 23 C54 23 55 14 61 16 C72 20 74 44 78 66 C66 76 34 76 22 66 Z', G),
            P('M24 55 C38 62 62 62 76 55 L78 66 C64 74 36 74 22 66 Z', D)]

def kaktus():  # US - Mountain West: kaktus
    return [R(40, 4, 20, 86, W, 10), R(14, 50, 34, 13, W, 6), R(14, 26, 13, 37, W, 6), R(54, 40, 32, 13, W, 6), R(73, 14, 13, 39, W, 6),
            R(45, 12, 2.8, 72, G, 1.4), R(53, 12, 2.8, 72, G, 1.4), P('M6 96 C16 80 84 80 94 96 Z', D)]

def val():  # US - Pacific: val i daska za surfanje
    return [LEAF(85, 47, 45, 9.5, 92, G), SEG(84, 10, 87, 84, 2.6, D),
            P('M0 92 L0 62 C6 30 30 10 54 18 C70 24 74 40 66 52 C62 43 52 43 48 51 C43 62 54 76 76 80 L76 92 Z', W),
            THICK((10, 66), (18, 38), (42, 32), 5, G), THICK((20, 78), (24, 54), (38, 46), 4.5, G), R(0, 88, 100, 8, D, 4)]

ZASTAVE = {
    'ir-andi': ljama(), 'ir-konus': pingvin(), 'ir-mxca': tukan(), 'ir-karib': palma(), 'ir-au': klokan(), 'ir-ca-e': rep_kita(), 'ir-ca-w': los(),
    'ir-us-ne': neboderi(), 'ir-us-mw': kukuruz(), 'ir-us-se': breskva(), 'ir-us-sc': sesir(), 'ir-us-mt': kaktus(), 'ir-us-pac': val(),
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
