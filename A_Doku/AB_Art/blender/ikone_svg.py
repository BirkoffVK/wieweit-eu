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
# Sprint 82-B (12. 12. 2026): ikone kategorija – 24 grupe (01 … 24) + 9 starih područja. Bez teksta, brojeva i zastava.
def RR(cx, cy, l, w, ang, c):  # pravokutnik zakrenut za ang (stupnjevi), duža os l
    a = math.radians(ang); ux, uy = math.cos(a), math.sin(a); nx, ny = -uy, ux
    return PG([(cx + ux * sl * l / 2 + nx * sw * w / 2, cy + uy * sl * l / 2 + ny * sw * w / 2) for sl, sw in ((-1, -1), (1, -1), (1, 1), (-1, 1))], c)
def CAPSULE(cx, cy, l, r, ang, c1, c2, n=16):  # kapsula iz dvije polovice
    a = math.radians(ang); ux, uy = math.cos(a), math.sin(a); nx, ny = -uy, ux; h = l / 2 - r
    def half(s, c):
        ex, ey = cx + ux * h * s, cy + uy * h * s; pts = [(cx + nx * r, cy + ny * r)]
        for i in range(n + 1):
            t = math.pi * i / n; k1, k2 = math.cos(t), s * math.sin(t)
            pts.append((ex + r * (nx * k1 + ux * k2), ey + r * (ny * k1 + uy * k2)))
        pts.append((cx - nx * r, cy - ny * r)); return PG(pts, c)
    return [half(1, c1), half(-1, c2)]
def NGON(cx, cy, r, n, rot, c): return PG([(cx + r * math.cos(math.radians(rot + 360 * i / n)), cy + r * math.sin(math.radians(rot + 360 * i / n))) for i in range(n)], c)
PIN = 'M50 6 C30 6 18 22 18 40 C18 62 50 94 50 94 C50 94 82 62 82 40 C82 22 70 6 50 6 Z'
def lopta():  # vanjske plohe odrezane na rub lopte (točke izvan kruga povučene na rub)
    def odrez(cx, cy, r, rot, R0=42, m=12):
        v = [(cx + r * math.cos(math.radians(rot + 72 * i)), cy + r * math.sin(math.radians(rot + 72 * i))) for i in range(5)]
        pts = []
        for i in range(5):
            (x1, y1), (x2, y2) = v[i], v[(i + 1) % 5]
            for j in range(m):
                x, y = x1 + (x2 - x1) * j / m, y1 + (y2 - y1) * j / m; d = math.hypot(x - 50, y - 50)
                if d > R0: x, y = 50 + (x - 50) * R0 / d, 50 + (y - 50) * R0 / d
                pts.append((x, y))
        return PG(pts, D)
    out = [C(50, 50, 42, W), NGON(50, 50, 13, 5, -90, D)]
    for k in range(5):
        a = -90 + 72 * k; x, y = 50 + 43 * math.cos(math.radians(a)), 50 + 43 * math.sin(math.radians(a))
        out.append(SEG(50 + 10 * math.cos(math.radians(a)), 50 + 10 * math.sin(math.radians(a)), x, y, 3, D))
        out.append(odrez(x, y, 15, a + 36))
    return out
def klapa():
    out = [R(12, 44, 76, 46, D, 6), R(20, 58, 44, 5, W, 2.5), R(20, 71, 30, 5, W, 2.5), R(12, 32, 76, 12, W, 2)]
    for x in (20, 40, 60, 80): out.append(PG([(max(12, x), 32), (min(88, x + 9), 32), (max(12, x + 3), 44), (max(12, x - 6), 44)], D))
    p = lambda t, s: (12 + 72 * t + 3 * s, 24 - 20 * t + 11 * s)  # gornji krak, otvoren
    out.append(PG([p(0, 0), p(1, 0), p(1, 1), p(0, 1)], W))
    for t in (0.14, 0.42, 0.70): out.append(PG([p(t, 0), p(t + 0.12, 0), p(t + 0.06, 1), p(t - 0.06 if t > 0.1 else t, 1)], D))
    return out
def mikroskop():
    return [R(18, 84, 62, 9, W, 4), THICK((62, 86), (88, 58), (60, 34), 10, G), R(28, 62, 46, 6, W, 3),
            RR(42, 31, 42, 15, 61, W), RR(31.5, 12, 9, 20, 61, D), RR(53, 52, 10, 9, 61, D)]
def maske():
    lice = 'M{0} {1} C{2} {3} {4} {3} {5} {1} L{5} {6} C{5} {7} {8} {9} {10} {9} C{11} {9} {0} {7} {0} {6} Z'
    def maska(ox, oy, c, sretna):
        f = lambda x: x + ox; g = lambda y: y + oy
        d = lice.format(f(0), g(8), f(16), g(0), f(36), f(50), g(34), g(54), f(36), g(66), f(25), f(14))
        oci = [E(f(14), g(26), 5.5, 4, D), E(f(36), g(26), 5.5, 4, D)]
        usta = (f'M{f(12)} {g(42)} C{f(18)} {g(54)} {f(32)} {g(54)} {f(38)} {g(42)} C{f(32)} {g(47)} {f(18)} {g(47)} {f(12)} {g(42)} Z' if sretna else
                f'M{f(12)} {g(52)} C{f(18)} {g(40)} {f(32)} {g(40)} {f(38)} {g(52)} C{f(32)} {g(46)} {f(18)} {g(46)} {f(12)} {g(52)} Z')
        return [P(d, c)] + oci + [P(usta, D)]
    return maska(44, 30, G, False) + maska(6, 6, W, True)
KATEGORIEN = {
  '01': [R(10, 44, 24, 44, W, 3), R(38, 24, 24, 64, W, 3), PG([(38, 24), (50, 6), (62, 24)], G), R(66, 36, 24, 52, W, 3),
         R(15, 52, 6, 7, D, 1), R(23, 52, 6, 7, D, 1), R(15, 66, 6, 7, D, 1), R(23, 66, 6, 7, D, 1),
         R(43, 34, 6, 8, D, 1), R(51, 34, 6, 8, D, 1), R(43, 50, 6, 8, D, 1), R(51, 50, 6, 8, D, 1), R(45, 70, 10, 18, D, 2),
         R(71, 44, 6, 7, D, 1), R(79, 44, 6, 7, D, 1), R(71, 58, 6, 7, D, 1), R(79, 58, 6, 7, D, 1), R(4, 86, 92, 7, G, 3.5)],
  '02': [C(50, 50, 42, W), ELLRING(50, 50, 22, 42, 16, 40, D), R(8, 47, 84, 6, D), R(17, 27, 66, 5, D, 2.5), R(17, 68, 66, 5, D, 2.5), R(47, 8, 6, 84, D)],
  '03': [R(26, 6, 48, 62, W, 13), R(33, 15, 34, 20, D, 5), C(38, 53, 5.5, G), C(62, 53, 5.5, G),
         R(26, 78, 48, 5, W, 2.5), R(18, 89, 64, 5, W, 2.5), SEG(40, 70, 28, 96, 5, D), SEG(60, 70, 72, 96, 5, D)],
  '04': [PG([(40, 74), (68, 26), (96, 74)], G), PG([(4, 74), (38, 14), (72, 74)], W), PG([(28, 32), (38, 14), (48, 32), (43, 36), (38, 30), (33, 36)], D),
         R(10, 80, 80, 6, W, 3), R(24, 90, 52, 6, W, 3)],
  '05': [R(39, 6, 5, 28, D, 2), R(56, 6, 5, 28, D, 2), R(39, 5, 22, 6, D, 3), R(16, 30, 68, 56, W, 10), R(31, 30, 7, 56, G), R(62, 30, 7, 56, G),
         C(28, 91, 6, D), C(72, 91, 6, D)],
  '06': [RR(42, 60, 68, 11, 123, G), RR(63, 26, 52, 18, 33, W)],
  '07': [P('M36 34 L36 20 Q36 13 43 13 L57 13 Q64 13 64 20 L64 34 L57 34 L57 20 L43 20 L43 34 Z', D),
         R(8, 30, 84, 58, G, 9), R(8, 52, 84, 6, D), R(41, 46, 18, 16, W, 3)],
  '08': [R(14, 46, 52, 40, W, 3), PG([(4, 50), (40, 14), (76, 50)], G), R(33, 62, 14, 24, D, 3), R(19, 54, 10, 10, D, 2), R(51, 54, 10, 10, D, 2),
         R(80, 62, 6, 26, D, 2), C(83, 52, 13, G), R(4, 84, 92, 7, G, 3.5)],
  '09': [R(4, 14, 16, 7, D, 3.5), SEG(16, 17, 30, 72, 7, D), PG([(22, 28), (94, 28), (84, 62), (32, 62)], W),
         R(40, 34, 5, 22, D, 2.5), R(54, 34, 5, 22, D, 2.5), R(68, 34, 5, 22, D, 2.5), R(28, 68, 58, 7, D, 3.5), C(36, 84, 8, D), C(78, 84, 8, D)],
  '10': [PG([(24, 48), (34, 24), (66, 24), (80, 48)], G), R(4, 44, 92, 26, G, 11), PG([(31, 45), (39, 30), (48, 30), (48, 45)], D),
         PG([(53, 45), (53, 30), (63, 30), (72, 45)], D), R(86, 50, 8, 6, W, 3), C(26, 72, 12, D), C(74, 72, 12, D), C(26, 72, 5, W), C(74, 72, 5, W)],
  '11': CAPSULE(50, 50, 92, 20, -45, W, G),
  '12': [P('M32 10 L42 10 Q50 22 58 10 L68 10 L94 30 L82 48 L72 40 L72 90 L28 90 L28 40 L18 48 L6 30 Z', W), R(28, 56, 44, 9, G)],
  '13': klapa(),
  '14': [E(28, 76, 14, 11, W), E(70, 68, 14, 11, W), R(35, 26, 8, 50, W), R(77, 16, 8, 52, W), PG([(35, 24), (85, 12), (85, 28), (35, 40)], W)],
  '15': [C(24, 22, 13, G), C(76, 22, 13, G), C(24, 22, 6.5, D), C(76, 22, 6.5, D), C(50, 46, 32, G), E(50, 60, 15, 11, W),
         E(50, 55, 6, 4, D), C(38, 40, 4.5, D), C(62, 40, 4.5, D), PG([(34, 80), (50, 87), (34, 94)], W), PG([(66, 80), (50, 87), (66, 94)], W), C(50, 87, 4.5, W)],
  '16': [P('M28 26 L72 26 C88 26 96 40 96 58 C96 74 90 82 80 82 C70 82 66 70 60 66 L40 66 C34 70 30 82 20 82 C10 82 4 74 4 58 C4 40 12 26 28 26 Z', W),
         R(20, 39, 7, 21, D, 2), R(13, 46, 21, 7, D, 2), C(72, 40, 5, G), C(81, 49, 5, D), C(63, 49, 5, D), C(72, 58, 5, G)],
  '17': [PG([(12, 80), (50, 38), (88, 80)], W), PG([(20, 60), (50, 22), (80, 60)], W), PG([(28, 40), (50, 12), (72, 40)], W),
         R(42, 78, 16, 16, D, 2), C(38, 68, 4, G), C(62, 66, 4, G), C(48, 50, 4, G), C(56, 34, 3.5, G), STAR(50, 11, 11, 4.6, G)],
  '18': lopta(),
  '19': [PG([(28, 4), (46, 4), (58, 40), (40, 40)], W), PG([(54, 4), (72, 4), (60, 40), (42, 40)], W),
         C(50, 64, 30, G), RING(50, 64, 22, 18, W), C(50, 64, 10, W)],
  '20': [P('M50 50 C62 50 82 66 82 78 C82 88 72 92 64 90 C58 89 54 86 50 86 C46 86 42 89 36 90 C28 92 18 88 18 78 C18 66 38 50 50 50 Z', W),
         LEAF(16, 46, 8, 11, -25 + 90, W), LEAF(36, 24, 8.5, 12, -8 + 90, W), LEAF(64, 24, 8.5, 12, 8 + 90, W), LEAF(84, 46, 8, 11, 25 + 90, W)],
  '21': [R(44, 56, 12, 38, D, 3), SEG(50, 70, 32, 56, 6, D), C(50, 34, 28, G), C(26, 50, 18, G), C(74, 50, 18, G), C(50, 56, 18, G)],
  '22': [P('M40 8 L60 8 L60 15 L56 15 L56 38 L84 82 C87 88 84 92 78 92 L22 92 C16 92 13 88 16 82 L44 38 L44 15 L40 15 Z', W),
         P('M31 62 L69 62 L80 80 C82 84 80 86 76 86 L24 86 C20 86 18 84 20 80 Z', G), C(44, 74, 4.5, W), C(57, 70, 3.5, W), STAR(82, 20, 10, 4.2, G), STAR(16, 34, 6, 2.5, G)],
  '23': [PG([(6, 30), (50, 6), (94, 30)], W), R(8, 30, 84, 8, W), R(15, 42, 11, 38, W), R(34, 42, 11, 38, W), R(55, 42, 11, 38, W), R(74, 42, 11, 38, W),
         R(8, 82, 84, 7, W, 2), R(4, 90, 92, 6, W, 2), C(50, 21, 4, D)],
  '24': [R(10, 20, 18, 74, W, 3), R(10, 30, 18, 5, D), R(10, 80, 18, 5, D), R(31, 30, 16, 64, G, 3), R(31, 40, 16, 5, W), R(31, 80, 16, 5, W),
         R(50, 14, 20, 80, W, 3), R(50, 26, 20, 5, D), R(50, 82, 20, 5, D), RR(81, 56, 76, 14, 75, G)],
  'geografie': [PG([(6, 24), (34, 14), (34, 84), (6, 94)], W), PG([(34, 14), (66, 24), (66, 94), (34, 84)], G), PG([(66, 24), (94, 14), (94, 84), (66, 94)], W)]
               + TF([P(PIN, D), C(50, 40, 13, W)], 50, 34, 0.6),
  'natur': [SEG(6, 94, 22, 78, 6, W), P('M16 84 C12 40 40 12 90 10 C88 60 60 88 16 84 Z', W), THICK((20, 80), (44, 54), (78, 20), 5, D)],
  'essen': [C(50, 52, 30, W), RING(50, 52, 21, 18, D), R(6, 12, 3.5, 24, W, 1.7), R(11.5, 12, 3.5, 24, W, 1.7), R(17, 12, 3.5, 24, W, 1.7),
            R(6, 30, 14.5, 10, W, 4), R(10, 36, 6.5, 56, W, 3), P('M84 12 C94 18 95 42 90 56 L84 56 Z', W), R(83, 50, 8, 42, W, 4)],
  'sport': [RING(18, 28, 12, 7, G), SEG(26, 34, 40, 40, 4, G), C(46, 60, 28, W), R(46, 32, 48, 22, W, 5), C(46, 60, 10, D), R(78, 32, 8, 10, D, 2)],
  'kultur': maske(),
  'wissenschaft': mikroskop(),
  'alltag': [THICK((32, 28), (24, 18), (34, 6), 5, G), THICK((50, 28), (42, 18), (52, 6), 5, G), RING(70, 60, 17, 9, W),
             R(14, 34, 58, 56, W, 9), R(14, 50, 58, 9, G)],
  'offen': [R(10, 10, 80, 80, W, 16), C(30, 30, 7, D), C(70, 30, 7, D), C(50, 50, 7, D), C(30, 70, 7, D), C(70, 70, 7, D)],
  'regional': [P(PIN, W), PG([(36, 42), (50, 28), (64, 42)], G), R(40, 40, 20, 16, G, 1.5)],
}
KATEGORIEN = {k: [x for el in v for x in (el if isinstance(el, list) else [el])] for k, v in KATEGORIEN.items()}  # THICK vraća popis
base = os.path.dirname(os.path.abspath(__file__))
for vrsta, d in (('erfolge', ERFOLGE), ('fahrzeuge', FAHRZEUGE), ('sonstiges', SONSTIGES), ('kategorien', KATEGORIEN)):
    os.makedirs(os.path.join(base, 'svg', vrsta), exist_ok=True)
    for k, parts in d.items():
        open(os.path.join(base, 'svg', vrsta, k + '.svg'), 'w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">' + ''.join(parts) + '</svg>')
print(len(ERFOLGE), len(FAHRZEUGE), len(SONSTIGES))
