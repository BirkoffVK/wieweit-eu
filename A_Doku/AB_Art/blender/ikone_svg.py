# Wie weit? – izvorne 2D ikone za Blender (26. 11. 2026). Pokretanje: python3 ikone_svg.py → svg/<vrsta>/<id>.svg
# Boje (klase u Blenderu): G žuta, D tamna, W bijela, V ljubičasta. Mreža 100 × 100. Redoslijed = slojevi (kasnije = gore).
import math, os
G, D, W, V = '#F4B41E', '#1A2530', '#F2F2EA', '#5B3F8C'
def P(d, c): return f'<path d="{d}" fill="{c}"/>'
def C(x, y, r, c): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>'
def E(x, y, rx, ry, c): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{c}"/>'
def R(x, y, w, h, c, rx=0): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" ry="{rx}" fill="{c}"/>'
def PG(pts, c): return P('M' + ' L'.join(f'{x:.2f} {y:.2f}' for x, y in pts) + ' Z', c)
def STAR(cx, cy, ro, ri, c, n=5, rot=-90):
    pts = []
    for i in range(2 * n):
        r = ro if i % 2 == 0 else ri; a = math.radians(rot + i * 180 / n)
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return PG(pts, c)
def RING(cx, cy, r1, r2, c, n=64):  # prsten kao dva poligona (vanjski + rupa), bez lukova
    def poly(r, rev):
        pts = [(cx + r * math.cos(2 * math.pi * i / n), cy + r * math.sin(2 * math.pi * i / n)) for i in range(n)]
        if rev: pts.reverse()
        return 'M' + ' L'.join(f'{x:.2f} {y:.2f}' for x, y in pts) + ' Z '
    return P(poly(r1, False) + poly(r2, True), c)
def SEG(x1, y1, x2, y2, w, c):  # debela crta
    dx, dy = x2 - x1, y2 - y1; l = math.hypot(dx, dy); nx, ny = -dy / l * w / 2, dx / l * w / 2
    return PG([(x1 + nx, y1 + ny), (x2 + nx, y2 + ny), (x2 - nx, y2 - ny), (x1 - nx, y1 - ny)], c)
def RAYS(cx, cy, r1, r2, w, n, c, rot=0):
    out = []
    for i in range(n):
        a = math.radians(rot + i * 360 / n); b = math.radians(w)
        out.append(PG([(cx + r1 * math.cos(a - b), cy + r1 * math.sin(a - b)), (cx + r2 * math.cos(a), cy + r2 * math.sin(a)),
                       (cx + r1 * math.cos(a + b), cy + r1 * math.sin(a + b))], c))
    return out

def TF(parts, ox, oy, sc):  # pomak + mjerilo za gotove dijelove (path s apsolutnim M/L/C/Z, circle, rect, ellipse)
    import re
    out = []
    for el in parts:
        if el.startswith('<path'):
            d = re.search(r'd="([^"]+)"', el).group(1)
            toks = re.findall(r'[MLCZAQ]|-?[0-9.]+', d); res = []; nums = []
            for t in toks:
                if t.isalpha():
                    if nums: res.append(' '.join(nums)); nums = []
                    res.append(t)
                else:
                    nums.append(t)
                    if len(nums) % 2 == 0 and len(nums) >= 2:
                        x, y = float(nums[-2]), float(nums[-1]); nums[-2:] = [f'{ox + (x - 50) * sc:.2f}', f'{oy + (y - 50) * sc:.2f}']
            if nums: res.append(' '.join(nums))
            out.append(el.replace(d, ' '.join(res)))
        elif el.startswith('<circle'):
            cx, cy, r = [float(v) for v in re.findall(r'(?:cx|cy|r)="([^"]+)"', el)]
            out.append(re.sub(r'cx="[^"]+" cy="[^"]+" r="[^"]+"', f'cx="{ox + (cx - 50) * sc:.2f}" cy="{oy + (cy - 50) * sc:.2f}" r="{r * sc:.2f}"', el))
        else:
            out.append(el)
    return out
def THICK(p0, p1, p2, w, c, head=0):  # debela krivulja (kvadratna) + strelica
    pts_l, pts_r = [], []; n = 24
    for i in range(n + 1):
        t = i / n; x = (1-t)**2*p0[0] + 2*(1-t)*t*p1[0] + t*t*p2[0]; y = (1-t)**2*p0[1] + 2*(1-t)*t*p1[1] + t*t*p2[1]
        dx = 2*(1-t)*(p1[0]-p0[0]) + 2*t*(p2[0]-p1[0]); dy = 2*(1-t)*(p1[1]-p0[1]) + 2*t*(p2[1]-p1[1]); l = math.hypot(dx, dy)
        nx, ny = -dy / l * w / 2, dx / l * w / 2; pts_l.append((x + nx, y + ny)); pts_r.append((x - nx, y - ny))
    out = [PG(pts_l + pts_r[::-1], c)]
    if head:
        dx, dy = p2[0] - p1[0], p2[1] - p1[1]; l = math.hypot(dx, dy); ux, uy = dx / l, dy / l; nx, ny = -uy, ux
        tip = (p2[0] + ux * head, p2[1] + uy * head)
        out.append(PG([tip, (p2[0] + nx * head * 0.9, p2[1] + ny * head * 0.9), (p2[0] - nx * head * 0.9, p2[1] - ny * head * 0.9)], c))
    return out
def LEAF(cx, cy, rx, ry, ang, c, n=20):
    a = math.radians(ang); pts = []
    for i in range(n):
        t = 2 * math.pi * i / n; x, y = rx * math.cos(t), ry * math.sin(t)
        pts.append((cx + x * math.cos(a) - y * math.sin(a), cy + x * math.sin(a) + y * math.cos(a)))
    return PG(pts, c)
def ELLRING(cx, cy, rx, ry, rx2, ry2, c, n=64):
    def poly(a, b, rev):
        pts = [(cx + a * math.cos(2 * math.pi * i / n), cy + b * math.sin(2 * math.pi * i / n)) for i in range(n)]
        if rev: pts.reverse()
        return 'M' + ' L'.join(f'{x:.2f} {y:.2f}' for x, y in pts) + ' Z '
    return P(poly(rx, ry, False) + poly(rx2, ry2, True), c)
def KRANZ(c, r=34, cx=50, cy=50):
    out = []
    for k in range(6):
        a = 105 + k * 24
        for ang in (a, 180 - a):
            x, y = cx + r * math.cos(math.radians(ang)), cy + r * math.sin(math.radians(ang))
            out.append(LEAF(x, y, 9.5, 4.2, ang + 90, c))
    return out
def HEX(cx, cy, r, c):
    return PG([(cx + r * math.cos(math.radians(90 + 60 * i)), cy + r * math.sin(math.radians(90 + 60 * i))) for i in range(6)], c)
TICKET = 'M14 26 L86 26 Q90 26 90 30 L90 42 A8 8 0 0 0 90 58 L90 70 Q90 74 86 74 L14 74 Q10 74 10 70 L10 58 A8 8 0 0 0 10 42 L10 30 Q10 26 14 26 Z'
def pencil():
    x0, y0, x1, y1, w = 18, 82, 80, 20, 18
    l = math.hypot(x1 - x0, y1 - y0); dx, dy = (x1 - x0) / l, (y1 - y0) / l; nx, ny = -dy, dx
    pt = lambda t, s: (x0 + dx * t + nx * s, y0 + dy * t + ny * s)
    return [PG([pt(14, -w / 2), pt(l - 12, -w / 2), pt(l - 12, w / 2), pt(14, w / 2)], G),
            PG([pt(l - 12, -w / 2), pt(l, -w / 2), pt(l, w / 2), pt(l - 12, w / 2)], W),
            PG([pt(0, 0), pt(14, -w / 2), pt(14, w / 2)], W), PG([pt(0, 0), pt(5, -w / 2 * 5 / 14), pt(5, w / 2 * 5 / 14)], D)]
def crescent(cx, cy, ro, ix, iy, ri, c):
    d = math.hypot(ix - cx, iy - cy); a = (ro * ro - ri * ri + d * d) / (2 * d); h = math.sqrt(ro * ro - a * a)
    mx, my = cx + a * (ix - cx) / d, cy + a * (iy - cy) / d
    p1 = (mx + h * (iy - cy) / d, my - h * (ix - cx) / d); p2 = (mx - h * (iy - cy) / d, my + h * (ix - cx) / d)
    return P(f'M{p1[0]:.2f} {p1[1]:.2f} A{ro} {ro} 0 1 0 {p2[0]:.2f} {p2[1]:.2f} A{ri} {ri} 0 0 1 {p1[0]:.2f} {p1[1]:.2f} Z', c)
def chevron(y, c): return PG([(12, y + 18), (50, y - 10), (88, y + 18), (88, y + 32), (50, y + 4), (12, y + 32)], c)
FLAME = ['M50 6 C62 26 82 40 80 64 C78 84 64 94 50 94 C36 94 20 84 20 64 C20 50 30 42 34 30 C40 40 42 46 46 48 C48 34 46 20 50 6 Z',
         'M50 52 C58 62 66 67 64 77 C62 86 56 90 50 90 C44 90 37 86 36 77 C36 69 44 63 50 52 Z']
def rocket(body, fin, flame, win=D):
    return [PG([(30, 50), (14, 74), (32, 72)], fin), PG([(70, 50), (86, 74), (68, 72)], fin), PG([(39, 68), (61, 68), (50, 94)], flame),
            P('M50 6 C66 18 72 40 70 68 L30 68 C28 40 34 18 50 6 Z', body), C(50, 36, 9, win)]
TROPHY = [P('M28 16 L18 16 C11 16 9 24 11 32 C13 41 21 45 28 45 L28 38 C23 38 19 35 18 31 C17 26 18 23 22 23 L28 23 Z', G),
          P('M72 16 L82 16 C89 16 91 24 89 32 C87 41 79 45 72 45 L72 38 C77 38 81 35 82 31 C83 26 82 23 78 23 L72 23 Z', G),
          R(44, 58, 12, 20, G), R(30, 76, 40, 12, G, 4), P('M27 10 L73 10 L73 34 C73 52 63 62 50 62 C37 62 27 52 27 34 Z', G),
          STAR(50, 33, 13, 5.5, W)]
FREUNDE = [C(66, 30, 12, W), P('M46 80 C48 62 56 52 66 52 C78 52 88 62 88 80 Z', W), C(36, 34, 14, G), P('M12 88 C12 67 23 57 36 57 C49 57 60 67 60 88 Z', G)]
UHR = [R(44, 4, 12, 10, G, 3), C(50, 52, 40, G), C(50, 52, 31, W), R(47, 28, 6, 27, D, 3), R(47, 49, 24, 6, D, 3), C(50, 52, 5, D)]
FRAGE = [P('M30 34 C30 18 42 8 52 8 C66 8 74 18 74 30 C74 42 64 46 58 52 C56 54 56 58 56 62 L44 62 C44 54 46 48 52 44 C58 40 62 36 62 30 C62 24 58 20 52 20 C46 20 42 24 42 34 Z', G), C(50, 80, 8, G)]

ERFOLGE = {
  'fahrten': [P(TICKET, G), R(20, 38, 30, 6, W, 3), R(20, 52, 22, 6, W, 3), R(62, 31, 4, 9, D, 2), R(62, 45.5, 4, 9, D, 2), R(62, 60, 4, 9, D, 2)],
  'serie': [P(FLAME[0], G), P(FLAME[1], W)],
  'ziel': [R(16, 8, 8, 86, W, 4), P('M24 14 C40 6 54 22 68 14 C76 10 82 12 86 14 L86 52 C78 48 72 49 64 52 C50 58 38 44 24 52 Z', G),
           R(37, 20, 13, 13, D, 1), R(63, 19, 13, 13, D, 1), R(26, 34, 11, 12, D, 1), R(50, 33, 13, 13, D, 1), R(76, 32, 9, 13, D, 1)],
  'kilometer': [R(22, 80, 56, 7, W, 3), R(30, 61, 40, 6, W, 3), R(36, 44, 28, 5, W, 2.5), R(41, 29, 18, 4, W, 2), R(45, 17, 10, 3, W, 1.5),
                PG([(24, 94), (35, 94), (48, 8), (45, 8)], G), PG([(65, 94), (76, 94), (55, 8), (52, 8)], G)],
  'grosser_tag': [R(12, 18, 76, 72, W, 9), R(12, 18, 76, 22, G, 9), R(12, 30, 76, 10, G), R(29, 10, 8, 18, D, 4), R(63, 10, 8, 18, D, 4), STAR(50, 64, 20, 8.5, G)],
  'regio_reisender': [R(45, 22, 10, 72, W, 4), PG([(18, 14), (70, 14), (84, 26), (70, 38), (18, 38)], G), PG([(82, 46), (30, 46), (16, 58), (30, 70), (82, 70)], G)],
  'raketen': rocket(G, W, W),
  'volltreffer': [C(50, 50, 42, G), C(50, 50, 31, W), C(50, 50, 20, G), C(50, 50, 9, D)],
  'raritaet': [PG([(50, 6), (60, 40), (94, 50), (60, 60), (50, 94), (40, 60), (6, 50), (40, 40)], G),
               PG([(80, 8), (83.5, 17), (92, 20), (83.5, 23), (80, 32), (76.5, 23), (68, 20), (76.5, 17)], W)],
  'tagesbester': [PG([(16, 74), (10, 30), (32, 48), (50, 18), (68, 48), (90, 30), (84, 74)], G), R(14, 72, 72, 14, G, 4),
                  C(10, 28, 6, W), C(50, 16, 6, W), C(90, 28, 6, W), C(50, 58, 6, D)],
  'mitautor': pencil(),
  'erobert': [P('M50 6 C30 6 18 22 18 40 C18 62 50 94 50 94 C50 94 82 62 82 40 C82 22 70 6 50 6 Z', G), C(50, 40, 13, D)],
  'bahnhoefe': [R(16, 44, 68, 46, W, 4), PG([(6, 48), (50, 12), (94, 48)], G), R(41, 62, 18, 28, D, 6), R(22, 56, 12, 13, D, 3), R(66, 56, 12, 13, D, 3), C(50, 34, 7, W), C(50, 34, 2.5, D)],
  'landesmeister': [P('M50 6 L86 18 L86 46 C86 70 70 86 50 94 C30 86 14 70 14 46 L14 18 Z', G), STAR(50, 48, 20, 8.5, W)],
  'duelle_gespielt': [PG([(58, 4), (20, 56), (46, 56), (38, 96), (80, 40), (54, 40), (64, 4)], G)],
  'duelle_gewonnen': TROPHY,
  'siegesserie': [chevron(60, W), chevron(36, G), chevron(12, G)],
  'perfektes_duell': [STAR(50, 54, 46, 19, G), STAR(50, 54, 15, 6.5, W)],
  'duell_rang': [R(10, 60, 22, 32, W, 4), R(39, 38, 22, 54, G, 4), R(68, 12, 22, 80, G, 4)],
  'gruppe_gestartet': [R(30, 56, 11, 28, W, 4), PG([(20, 38), (62, 14), (62, 86), (20, 62)], G), R(10, 38, 14, 24, G, 4),
                       R(70, 28, 20, 7, W, 3.5), R(72, 46.5, 22, 7, W, 3.5), R(70, 65, 20, 7, W, 3.5)],
  'gruppensieg': [PG([(28, 4), (46, 4), (58, 40), (40, 40)], W), PG([(54, 4), (72, 4), (60, 40), (42, 40)], D),
                  C(50, 64, 30, G), C(50, 64, 19, W), STAR(50, 64, 12, 5, G)],
  'volle_zehn': [PG([(8, 52), (22, 38), (40, 56), (78, 18), (92, 32), (40, 84)], G)],
  'freundesligen': FREUNDE,
  'mitspieler': [R(38, 42, 54, 38, W, 14), PG([(76, 76), (88, 92), (64, 78)], W), R(8, 12, 58, 42, G, 14), PG([(18, 48), (12, 68), (34, 52)], G),
                 C(24, 33, 4.5, D), C(37, 33, 4.5, D), C(50, 33, 4.5, D)],
  'liga_tagessieger': [R(8, 58, 28, 34, W, 3), R(64, 66, 28, 26, W, 3), R(36, 40, 28, 52, G, 3), STAR(50, 20, 15, 6.5, G)],
  'werber': [R(8, 22, 84, 58, W, 7), PG([(10, 26), (50, 56), (90, 26), (90, 36), (50, 66), (10, 36)], G)],
  'fruehzug': RAYS(50, 64, 34, 48, 9, 9, G, 180)[1:8] + [P('M18 64 A32 32 0 0 1 82 64 Z', G), R(6, 66, 88, 8, W, 4), R(22, 80, 56, 7, W, 3.5)],
  'pendlerzug': UHR,
  'mittagszug': RAYS(50, 50, 28, 46, 11, 8, G, 0) + [C(50, 50, 24, G)],
  'feierabendzug': [crescent(46, 52, 38, 64, 38, 30, G), STAR(82, 78, 9, 3.8, W), STAR(70, 16, 6, 2.5, W)],
  'geheim': FRAGE,
}
FAHRZEUGE = {
  'zu_fuss': [E(33, 68, 10, 17, W), C(22, 43, 3.2, W), C(30, 38, 3, W), C(38.5, 37.5, 2.8, W), C(46, 40, 2.5, W),
              E(67, 40, 10, 17, W), C(56, 15, 3.2, W), C(64, 10, 3, W), C(72.5, 9.5, 2.8, W), C(80, 12, 2.5, W)],
  'fahrrad': [RING(22, 62, 21, 16, W), RING(78, 62, 21, 16, W), C(22, 62, 3.5, D), C(78, 62, 3.5, D),
              SEG(22, 62, 40, 36, 5, G), SEG(22, 62, 48, 62, 5, G), SEG(48, 62, 40, 36, 5, G), SEG(40, 36, 68, 36, 5, G),
              SEG(48, 62, 68, 36, 5, G), SEG(68, 36, 78, 62, 5, G), SEG(68, 36, 65, 27, 4.5, G), C(48, 62, 4.5, D),
              R(32, 29, 16, 5.5, D, 2.7), R(59, 23, 15, 5.5, D, 2.7)],
  'bus': [R(8, 24, 84, 48, W, 10), R(16, 32, 15, 15, D, 3), R(35, 32, 15, 15, D, 3), R(54, 32, 15, 15, D, 3), R(73, 32, 12, 22, D, 3),
          R(8, 56, 62, 5, G), C(28, 74, 10, D), C(72, 74, 10, D), C(28, 74, 4, W), C(72, 74, 4, W)],
  'auto': [PG([(26, 48), (36, 26), (66, 26), (78, 48)], W), R(6, 44, 88, 26, W, 11), PG([(32, 45), (40, 31), (49, 31), (49, 45)], D),
           PG([(53, 45), (53, 31), (63, 31), (71, 45)], D), C(28, 72, 11, D), C(72, 72, 11, D), C(28, 72, 4.5, W), C(72, 72, 4.5, W)],
  'zug': [R(24, 10, 52, 68, W, 14), R(32, 20, 36, 22, D, 5), C(38, 60, 5.5, G), C(62, 60, 5.5, G), R(16, 80, 68, 8, D, 4)],
  'schnellzug': [C(18, 70, 5, D), C(34, 70, 5, D), C(66, 70, 5, D), C(82, 70, 5, D),
                 P('M4 66 L4 40 C4 34 8 30 14 30 L56 30 C72 30 86 40 96 60 L96 66 Z', W),
                 P('M10 37 L58 37 C67 37 74 40 81 47 L10 47 Z', D), R(4, 53, 86, 5, G), R(0, 76, 100, 5, D, 2.5)],
  'flugzeug': [PG([(30, 90), (50, 78), (70, 90), (70, 94), (30, 94)], W), PG([(6, 58), (50, 34), (94, 58), (94, 66), (50, 52), (6, 66)], W),
               R(43, 6, 14, 88, W, 7), R(46, 14, 8, 10, D, 4)],
  'rakete': rocket(W, G, G),
}
SONSTIGES = {
  'fahrschein': [P(TICKET, G), R(20, 38, 30, 6, W, 3), R(20, 52, 22, 6, W, 3), R(62, 31, 4, 9, D, 2), R(62, 45.5, 4, 9, D, 2), R(62, 60, 4, 9, D, 2)],
  'gruppenfahrschein': [P(TICKET, V), C(40, 42, 7, G), P('M28 66 C28 56 33 51 40 51 C47 51 52 56 52 66 Z', G), C(60, 40, 6, W), P('M50 62 C51 54 55 49 60 49 C66 49 70 54 71 62 Z', W)],
  'bahnpunkte': [C(50, 50, 42, G), RING(50, 50, 34, 29, W), STAR(50, 51, 20, 8.5, W)],
  'radar': [R(42, 66, 12, 30, D, 4), R(12, 26, 62, 42, G, 9), C(40, 47, 14, D), C(40, 47, 6, W), R(76, 34, 16, 26, W, 5), PG([(84, 6), (78, 22), (86, 22), (80, 32), (92, 16), (85, 16), (90, 6)], G)],
}

GEHEIM = {
  'mitternacht': [C(50, 54, 38, G), C(50, 54, 29, W), R(47, 30, 6, 27, D, 3), R(43, 33, 6, 24, D, 3), C(50, 54, 5, D), STAR(84, 16, 10, 4, W)],
  'fruehaufsteher': [C(24, 22, 11, G), C(76, 22, 11, G), SEG(30, 80, 20, 94, 7, G), SEG(70, 80, 80, 94, 7, G), C(50, 56, 36, G), C(50, 56, 27, W),
                     R(47, 36, 6, 23, D, 3), R(47, 53, 20, 6, D, 3), C(50, 56, 4.5, D)],
  'geblitzt': [R(42, 66, 12, 30, D, 4), R(12, 26, 62, 42, G, 9), C(40, 47, 14, D), C(40, 47, 6, W), R(76, 34, 16, 26, W, 5),
               PG([(84, 4), (78, 20), (86, 20), (80, 30), (92, 14), (85, 14), (90, 4)], G)],
  'punktlandung': [ELLRING(50, 80, 40, 13, 28, 8, W), E(50, 80, 15, 4.5, G),
                   P('M50 6 C38 6 31 15 31 26 C31 40 50 62 50 62 C50 62 69 40 69 26 C69 15 62 6 50 6 Z', G), C(50, 26, 8, D)],
  'knapp_daneben': [C(12, 74, 6, W), C(28, 74, 6, W), C(44, 74, 6, W), R(70, 14, 7, 76, W, 3.5),
                    P('M77 16 C84 12 90 18 96 16 L96 40 C90 42 84 36 77 40 Z', G), R(62, 86, 24, 7, W, 3.5)],
  'doppelrakete': TF(rocket(G, W, W), 30, 52, 0.62) + TF(rocket(W, G, G), 70, 44, 0.62),
  'einsamer_wolf': [PG([(16, 8), (36, 32), (64, 32), (84, 8), (88, 50), (68, 72), (50, 94), (32, 72), (12, 50)], G),
                    PG([(24, 20), (34, 32), (28, 36)], W), PG([(76, 20), (66, 32), (72, 36)], W),
                    PG([(36, 62), (64, 62), (57, 88), (43, 88)], W), PG([(43, 66), (57, 66), (50, 76)], D), C(37, 50, 5, D), C(63, 50, 5, D)],
  'heimspiel': [PG([(8, 50), (50, 10), (92, 50), (80, 50), (80, 90), (20, 90), (20, 50)], G),
                P('M50 82 C36 72 30 64 30 56 C30 50 35 46 40 46 C45 46 48 49 50 52 C52 49 55 46 60 46 C65 46 70 50 70 56 C70 64 64 72 50 82 Z', W)],
  'feiertag': [R(14, 44, 72, 48, G, 5), R(9, 32, 82, 15, G, 5), R(44, 32, 12, 60, W), E(37, 22, 13, 8, W), E(63, 22, 13, 8, W), C(50, 26, 6.5, W)],
  'gleichstand': [R(14, 28, 72, 15, G, 7.5), R(14, 57, 72, 15, G, 7.5)],
  'aufholjagd': THICK((12, 86), (62, 86), (76, 30), 13, G, 15),
}
ERFOLGE.update(GEHEIM)
# 37-07: zbirka Andenken – kofer s naljepnicama
ERFOLGE['andenken'] = [P('M37 30 L37 20 Q37 13 44 13 L56 13 Q63 13 63 20 L63 30 L56 30 L56 20 L44 20 L44 30 Z', D),
                       R(10, 28, 80, 60, G, 11), R(30, 28, 6, 60, W), R(64, 28, 6, 60, W),
                       C(50, 52, 10, W), STAR(50, 52, 6.5, 2.7, G), R(40, 70, 20, 10, D, 3)]
SONSTIGES.update({
  'stufe': [HEX(50, 50, 46, G), HEX(50, 50, 35, W)],
  'tausch': [R(12, 24, 54, 13, G, 6.5), PG([(60, 12), (88, 30.5), (60, 49)], G), R(34, 63, 54, 13, W, 6.5), PG([(40, 51), (12, 69.5), (40, 88)], W)],
  'streckenmeister': KRANZ(G) + [STAR(50, 48, 21, 9, W)],
  'abo': [R(8, 22, 84, 56, G, 9), R(8, 34, 84, 9, D), STAR(70, 62, 11, 4.6, W), R(18, 54, 30, 6, W, 3), R(18, 65, 20, 6, W, 3)],
})
base = os.path.dirname(os.path.abspath(__file__))
for vrsta, d in (('erfolge', ERFOLGE), ('fahrzeuge', FAHRZEUGE), ('sonstiges', SONSTIGES)):
    os.makedirs(os.path.join(base, 'svg', vrsta), exist_ok=True)
    for k, parts in d.items():
        open(os.path.join(base, 'svg', vrsta, k + '.svg'), 'w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">' + ''.join(parts) + '</svg>')
print(len(ERFOLGE), len(FAHRZEUGE), len(SONSTIGES))
