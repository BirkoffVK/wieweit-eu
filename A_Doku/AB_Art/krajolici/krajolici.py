# Wie weit? – krajolici za donji rub pozadine (Sprint 86, dio B; 12. 12. 2026).
# Pokretanje: py -3 krajolici.py  →  <KARTA>/<KARTA>.svg, <KARTA>/<KARTA>-<podrucje>.svg, podrucja.json, pregled.html
# Pravila (86-B2): viewBox 0 0 1080 200, samo <path class="k1|k2|k3|k4|kv|ks">, bez boja / stilova / teksta, glavni motiv u x 340–740,
# vrh najviše do y ≈ 40, plohe najmanje ~3 jedinice, ≤ 15 KB, koordinate na 1 decimalu. Boje daje igra iz palete zemlje.
# Motivi su opći (planine, more, šuma, sela, svjetionik, vjetrenjača, vijadukt …) – bez poznatih građevina, grbova, zastava, teksta.
import math, random, os, json, hashlib

W, H = 1080, 200
X0, X1 = -10, 1090


def f(v):
    s = f'{v:.1f}'
    return s[:-2] if s.endswith('.0') else s


class L:  # jedan krajolik: popis ploha (klasa, točke)
    def __init__(s, seed):
        s.p = []; s.r = random.Random(int(hashlib.md5(seed.encode()).hexdigest()[:8], 16))

    def add(s, cls, pts):
        if len(pts) < 3: return
        r = [(round(x, 1), round(y, 1)) for x, y in pts]
        d = 'M' + f(r[0][0]) + ' ' + f(r[0][1]) + 'l'; prev = r[0]; parts = []
        for x, y in r[1:]:  # relativno, iz zaokruženih apsolutnih točaka (bez pomaka zbog zaokruživanja)
            dx, dy = round(x - prev[0], 1), round(y - prev[1], 1); prev = (x, y)
            if dx == 0 and dy == 0: continue
            parts.append(f(dx) + ('' if f(dy).startswith('-') else ' ') + f(dy))
        d += ''.join(p if p.startswith('-') or i == 0 else ' ' + p for i, p in enumerate(parts)) + 'z'
        if s.p and s.p[-1][0] == cls: s.p[-1] = (cls, s.p[-1][1] + d)  # susjedne plohe iste klase = jedan <path>
        else: s.p.append((cls, d))

    def svg(s):
        return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 200">'
                + ''.join(f'<path class="{c}" d="{d}"/>' for c, d in s.p) + '</svg>')


def yat(prof, x):  # visina profila u x (linearno)
    if x <= prof[0][0]: return prof[0][1]
    for (xa, ya), (xb, yb) in zip(prof, prof[1:]):
        if xa <= x <= xb: return ya + (yb - ya) * (x - xa) / (xb - xa or 1)
    return prof[-1][1]


def zatvori(prof, dno=H):
    return prof + [(prof[-1][0], dno), (prof[0][0], dno)]


# ---------- tlo, planine, brda ----------
def gorje(l, cls, base, top, n=7, w=(70, 150), centar=540, oster=True, step=6, jag=2.5, x0=X0, x1=X1, glavni=True, sirina=1.0):
    """Lanac planina (oster) ili brda. top = y najvišeg vrha (glavni vrh blizu centra)."""
    r = l.r; hmax = base - top; peaks = []
    if glavni: peaks.append((centar + r.uniform(-50, 50), hmax, r.uniform(*w) * 1.15 * sirina))
    for _ in range(n):
        cx = r.uniform(x0 - 40, x1 + 40); d = abs(cx - centar) / 540
        peaks.append((cx, hmax * r.uniform(0.40, 0.82) * (1 - 0.25 * d), r.uniform(*w) * sirina))
    pts = []
    x = x0
    while x <= x1 + 0.1:
        if oster:
            h = max(ph * max(0.0, 1 - abs(x - cx) / pw) ** 0.95 for cx, ph, pw in peaks)
            h += r.uniform(-jag, jag) * (0.3 + h / hmax)
        else:
            h = max(ph * math.exp(-((x - cx) / pw) ** 2) for cx, ph, pw in peaks)
            h = 0.75 * h + 0.25 * sum(ph * math.exp(-((x - cx) / pw) ** 2) for cx, ph, pw in peaks) / max(1, len(peaks) / 3)
        pts.append((x, max(top, min(base, base - h))))
        x += step
    l.add(cls, zatvori(pts)); return pts


def snijeg(l, prof, sy, cls='ks'):  # snježne kape iznad y = sy
    run = []
    for pt in prof + [(X1 + 10, H)]:
        if pt[1] < sy: run.append(pt)
        elif run:
            if len(run) >= 2 and run[-1][0] - run[0][0] >= 8:
                a, b = run[0][0], run[-1][0]; dno = []; n = max(2, int((b - a) / 9))
                for i in range(n + 1):
                    x = b - (b - a) * i / n; dno.append((x, sy + (6 if i % 2 else 0) - 2))
                l.add(cls, run + dno)
            run = []


def tlo(l, cls, base, amp=10, n=6, w=(90, 200), dolina=None, step=10):
    """Blago valovito tlo; dolina=(x, sirina, dubina) spušta tlo (za rijeku / vijadukt)."""
    r = l.r; waves = [(r.uniform(X0, X1), r.uniform(0.4, 1) * amp, r.uniform(*w)) for _ in range(n)]
    pts = []
    x = X0
    while x <= X1 + 0.1:
        y = base - sum(a * math.exp(-((x - c) / ww) ** 2) for c, a, ww in waves)
        if dolina: y += dolina[2] * math.exp(-((x - dolina[0]) / dolina[1]) ** 2)
        pts.append((x, min(H, y))); x += step
    l.add(cls, zatvori(pts)); return pts


def ravno(l, cls, y, amp=1.5, step=20):
    pts = [(x, y + l.r.uniform(-amp, amp)) for x in range(X0, X1 + 1, step)]
    l.add(cls, zatvori(pts)); return pts


def mese(l, cls, base, xs, vis=(40, 75), sir=(50, 140)):  # stolne planine (kanjon, zaleđe): sipar, stijena, polica, uži vrh
    for x in xs:
        r = l.r; h = r.uniform(*vis); w = r.uniform(*sir); s = r.uniform(8, 16)
        top = base - h; polica = top + h * r.uniform(0.3, 0.45); sipar = base - h * 0.25; u = w * r.uniform(0.12, 0.25)
        lft = [(x - w / 2 - s * 2.2, base), (x - w / 2 - s * 0.4, sipar), (x - w / 2, polica), (x - w / 2 + u, polica - 1), (x - w / 2 + u + 2, top)]
        rgt = [(x + w / 2 - u * 0.6 - 2, top + r.uniform(-1.5, 1.5)), (x + w / 2 - u * 0.6, polica), (x + w / 2, polica + 1),
               (x + w / 2 + s * 0.4, sipar), (x + w / 2 + s * 2.2, base)]
        l.add(cls, lft + rgt + [(x + w / 2 + s * 2.2, H), (x - w / 2 - s * 2.2, H)])


def vulkan(l, cls, x, base, top, w=230, snijeg_y=None):
    pts = []
    for i in range(41):
        t = -1 + i / 20; xx = x + t * w
        y = top + (base - top) * (abs(t) ** 0.75)
        if abs(t) < 0.09: y = top + 7 - 3 * (1 - abs(t) / 0.09)  # krater
        pts.append((xx, y))
    l.add(cls, zatvori(pts, base + 4))
    if snijeg_y: snijeg(l, pts, snijeg_y)
    return pts


# ---------- voda ----------
def more(l, y, x0=X0, x1=X1):
    l.add('kv', [(x0, y), (x1, y), (x1, H), (x0, H)])


def jezero(l, y, x0, x1, h=9):
    pts = [(x0, y + h * 0.5)]
    for i in range(1, 12): pts.append((x0 + (x1 - x0) * i / 12, y + l.r.uniform(-0.8, 0.8)))
    pts += [(x1, y + h * 0.5)]
    for i in range(11, 0, -1): pts.append((x0 + (x1 - x0) * i / 12, y + h + l.r.uniform(-1, 1)))
    l.add('kv', pts)


def rijeka(l, xt, yt, xb, wt=5, wb=110, zavoj=60):
    lft, rgt = [], []
    n = 16
    for i in range(n + 1):
        t = i / n; y = yt + (H + 2 - yt) * t; w = wt + (wb - wt) * t ** 1.6
        x = xt + (xb - xt) * t + zavoj * math.sin(t * math.pi * 1.3) * (0.4 + t)
        lft.append((x - w / 2, y)); rgt.append((x + w / 2, y))
    l.add('kv', lft + rgt[::-1])


def kanali(l, y0, n=4):
    for i in range(n):
        y = y0 + (H - y0) * (i + 0.6) / (n + 0.4); h = 3 + i * 2.2
        l.add('kv', [(X0, y), (X1, y - 1), (X1, y + h), (X0, y + h)])


def otok(l, cls, x, sea, w, h):
    pts = [(x - w, sea + 3)]
    for i in range(1, 20):
        t = -1 + i / 10; pts.append((x + t * w, sea - h * (1 - t * t) ** 0.8 * (0.85 + 0.15 * math.cos(t * 7))))
    pts.append((x + w, sea + 3)); l.add(cls, pts)


def litica(l, cls_lice, cls_trava, x0, x1, top, sea, strana='desno'):  # strma obala (bijele stijene)
    if strana == 'desno':
        lice = [(x0, top), (x1, top + 3), (x1 + 14, sea), (x0 - 10, sea)]
    else:
        lice = [(x0, top + 3), (x1, top), (x1 + 10, sea), (x0 - 14, sea)]
    l.add(cls_lice, lice)
    l.add(cls_trava, [(x0 - 4, top - 4), (x1 + 4, top - 2), (x1 + 4, top + 4), (x0 - 4, top + 4)])


# ---------- biljke ----------
def jela(l, cls, x, y, h):
    w = max(4, h * 0.42)
    l.add(cls, [(x, y - h), (x + w * 0.38, y - h * 0.55), (x + w * 0.25, y - h * 0.55), (x + w * 0.5, y - h * 0.12),
                (x + 1.6, y - h * 0.12), (x + 1.6, y + 2), (x - 1.6, y + 2), (x - 1.6, y - h * 0.12), (x - w * 0.5, y - h * 0.12),
                (x - w * 0.25, y - h * 0.55), (x - w * 0.38, y - h * 0.55)])


def krosnja(l, cls, x, y, h, n=10):  # listopadno drvo (okrugla krošnja + deblo)
    rr = h * 0.36; cy = y - h + rr
    kruna = [(x + rr * 1.05 * math.cos(math.radians(250 - 320 * i / n)), cy - rr * 0.95 * math.sin(math.radians(250 - 320 * i / n))) for i in range(n + 1)]
    l.add(cls, [(x - 1.7, y + 2), (x - 1.7, cy + rr * 0.85)] + kruna + [(x + 1.7, cy + rr * 0.85), (x + 1.7, y + 2)])


def cempres(l, cls, x, y, h):
    w = max(3.4, h * 0.14); pts = []
    for i in range(8):
        t = i / 7; pts.append((x + w * math.sin(math.pi * t) * (1.1 - 0.4 * t), y - h * t))
    l.add(cls, pts + [(x - xx + x, yy) for xx, yy in pts[::-1]])


def palma(l, cls, x, y, h, nagib=None):
    r = l.r; nag = nagib if nagib is not None else r.uniform(-0.25, 0.25)
    tx, ty = x + nag * h, y - h
    l.add(cls, [(x - 2.4, y + 2), (tx - 1.6, ty + 2), (tx + 1.6, ty + 2), (x + 2.4, y + 2)])
    for a in (-160, -125, -90, -55, -20, -100, -75):
        a += r.uniform(-8, 8); ln = h * r.uniform(0.38, 0.5); rad = math.radians(a)
        ex, ey = tx + ln * math.cos(rad), ty + ln * math.sin(rad) + ln * 0.35 * abs(math.cos(rad))
        mx, my = (tx + ex) / 2, (ty + ey) / 2 - 3; nx, ny = -math.sin(rad) * 2.2, math.cos(rad) * 2.2
        l.add(cls, [(tx, ty), (mx + nx, my + ny), (ex, ey), (mx - nx, my - ny)])


def kaktus(l, cls, x, y, h):
    w = max(5, h * 0.16); r = l.r
    l.add(cls, [(x - w / 2, y + 2), (x - w / 2, y - h + w / 2), (x, y - h), (x + w / 2, y - h + w / 2), (x + w / 2, y + 2)])
    for s in (-1, 1):
        if r.random() < 0.85:
            ay = y - h * r.uniform(0.35, 0.55); ah = h * r.uniform(0.25, 0.4); ax = x + s * (w / 2 + w * 0.9)
            l.add(cls, [(x + s * w / 2, ay), (ax, ay), (ax, ay - ah), (ax - s * w * 0.8, ay - ah), (ax - s * w * 0.8, ay - w * 0.8),
                        (x + s * w / 2, ay - w * 0.8)])


def grm(l, cls, x, y, w, h):
    pts = [(x - w / 2, y + 1)]
    for i in range(1, 6):
        t = i / 6; pts.append((x - w / 2 + w * t, y - h * math.sin(math.pi * t) ** 0.7))
    l.add(cls, pts + [(x + w / 2, y + 1)])


def trava(l, cls, x, y, h=6):
    l.add(cls, [(x - 4, y + 1), (x - 2.5, y - h * 0.7), (x - 0.8, y - 1), (x, y - h), (x + 0.8, y - 1), (x + 2.5, y - h * 0.8), (x + 4, y + 1)])


BILJKE = {'jela': jela, 'drvo': krosnja, 'cempres': cempres, 'palma': palma, 'kaktus': kaktus,
          'maslina': lambda l, c, x, y, h: krosnja(l, c, x, y, h * 0.8)}


def suma(l, cls, prof, x0, x1, vrsta='jela', gust=0.06, h=(16, 28), izuzmi=None):
    n = max(1, int((x1 - x0) * gust)); xs = sorted(l.r.uniform(x0, x1) for _ in range(n))
    for x in xs:
        if izuzmi and izuzmi[0] < x < izuzmi[1]: continue
        v = vrsta if isinstance(vrsta, str) else l.r.choice(vrsta)
        BILJKE[v](l, cls, x, yat(prof, x) + 1, l.r.uniform(*h))


def vinograd(l, cls, prof, x0, x1, redova=3):
    for k in range(redova):
        dy = 6 + k * 7; sz = 4 + k * 1.2
        x = x0 + k * 3
        while x < x1:
            y = yat(prof, x) + dy
            if y < H - 2: grm(l, cls, x, y, sz * 1.6, sz)
            x += sz * 2.6


# ---------- građevine (k4) ----------
def kuca(l, cls, x, y, w=14, h=10, krov=7):
    l.add(cls, [(x - w / 2, y + 2), (x - w / 2, y - h), (x, y - h - krov), (x + w / 2, y - h), (x + w / 2, y + 2)])


def toranj(l, cls, x, y, h=30, w=7, siljak=12):
    l.add(cls, [(x - w / 2, y + 2), (x - w / 2, y - h), (x, y - h - siljak), (x + w / 2, y - h), (x + w / 2, y + 2)])


def selo(l, cls, prof, x, n=5, crkva=True, razmak=17):
    r = l.r
    for i in range(n):
        xx = x + (i - (n - 1) / 2) * razmak + r.uniform(-3, 3)
        kuca(l, cls, xx, yat(prof, xx) + 1, r.uniform(11, 16), r.uniform(8, 12), r.uniform(5, 8))
    if crkva:
        xx = x + r.choice((-1, 1)) * razmak * 0.5; toranj(l, cls, xx, yat(prof, xx) + 1, r.uniform(24, 32))


def vjetrenjaca(l, cls, x, y, h=44):
    l.add(cls, [(x - 9, y + 2), (x - 6, y - h), (x, y - h - 7), (x + 6, y - h), (x + 9, y + 2)])
    cx, cy = x, y - h + 2
    for a in (35, 125, 215, 305):
        rad = math.radians(a); ux, uy = math.cos(rad), math.sin(rad); nx, ny = -uy, ux; ln = h * 0.62
        l.add(cls, [(cx + nx * 1.8, cy + ny * 1.8), (cx + ux * ln + nx * 1.8, cy + uy * ln + ny * 1.8),
                    (cx + ux * ln + nx * 7, cy + uy * ln + ny * 7), (cx + ux * ln * 0.3 + nx * 7, cy + uy * ln * 0.3 + ny * 7),
                    (cx + ux * ln * 0.3 - nx * 1.8, cy + uy * ln * 0.3 - ny * 1.8), (cx - nx * 1.8, cy - ny * 1.8)])


def vjetrenjaca_moderna(l, cls, x, y, h=60):
    l.add(cls, [(x - 2.2, y + 2), (x - 1.5, y - h), (x + 1.5, y - h), (x + 2.2, y + 2)])
    for a in (-90, 30, 150):
        rad = math.radians(a + l.r.uniform(0, 40)); ux, uy = math.cos(rad), math.sin(rad); nx, ny = -uy, ux; ln = h * 0.5
        l.add(cls, [(x + nx * 1.8, y - h + ny * 1.8), (x + ux * ln, y - h + uy * ln), (x - nx * 1.8, y - h - ny * 1.8)])


def svjetionik(l, x, y, h=58, cls='k4', pruge='ks'):
    wb, wt = 9, 6
    l.add(cls, [(x - wb, y + 2), (x - wt, y - h), (x + wt, y - h), (x + wb, y + 2)])
    for k in (0.25, 0.6):
        y0 = y - h * k; y1 = y0 - h * 0.13
        wa = wb - (wb - wt) * k; wbb = wb - (wb - wt) * (k + 0.13)
        l.add(pruge, [(x - wa, y0), (x - wbb, y1), (x + wbb, y1), (x + wa, y0)])
    l.add(cls, [(x - 8, y - h), (x - 8, y - h - 3), (x - 4.5, y - h - 3), (x - 4.5, y - h - 11), (x, y - h - 16),
                (x + 4.5, y - h - 11), (x + 4.5, y - h - 3), (x + 8, y - h - 3), (x + 8, y - h)])


def vijadukt(l, cls, x0, x1, yt, prof, raspon=None, deb=7):
    n = max(3, int((x1 - x0) / (raspon or 42))); sp = (x1 - x0) / n; stup = max(5, sp * 0.18)
    pts = [(x0, yt), (x1, yt), (x1, yat(prof, x1) + 2)]
    for i in range(n, 0, -1):
        a = x0 + sp * (i - 1); b = x0 + sp * i
        pa, pb = a + (stup / 2 if i > 1 else 0), b - (stup / 2 if i < n else 0)
        pts.append((pb, yat(prof, pb) + 2))
        rad = (pb - pa) / 2; cx = (pa + pb) / 2; ya = yt + deb + rad
        pts.append((pb, ya))
        for k in range(1, 12): t = math.pi * k / 12; pts.append((cx + rad * math.cos(t), ya - rad * math.sin(t)))
        pts.append((pa, ya)); pts.append((pa, yat(prof, pa) + 2))
    pts.append((x0, yat(prof, x0) + 2)); l.add(cls, pts)


def most(l, cls, x, yt, w, prof):  # jedan kameni luk preko rijeke
    pts = [(x - w / 2 - 14, yat(prof, x - w / 2 - 14) + 2), (x - w / 2 - 14, yt + 6), (x, yt - 8), (x + w / 2 + 14, yt + 6),
           (x + w / 2 + 14, yat(prof, x + w / 2 + 14) + 2)]
    rad = w / 2; yb = max(yat(prof, x - w / 2), yat(prof, x + w / 2)) + 2
    pts.append((x + rad, yb))
    for k in range(1, 16): t = math.pi * k / 16; pts.append((x + rad * math.cos(t), yb - rad * 0.9 * math.sin(t) - 2))
    pts.append((x - rad, yb)); l.add(cls, pts)


def silos(l, cls, x, y, h=40, w=11):
    pts = [(x - w / 2, y + 2), (x - w / 2, y - h)]
    for k in range(1, 8): t = math.pi * k / 8; pts.append((x - w / 2 * math.cos(t), y - h - w / 2 * math.sin(t)))
    l.add(cls, pts + [(x + w / 2, y - h), (x + w / 2, y + 2)])
    kuca(l, cls, x + w / 2 + 14, y, 26, 16, 10)


def jedrilica(l, cls, x, y, h=26):
    l.add(cls, [(x - 12, y - 3), (x + 12, y - 3), (x + 8, y + 2), (x - 8, y + 2)])
    l.add(cls, [(x - 1, y - 5), (x - 1, y - h), (x - 13, y - 6)])
    l.add(cls, [(x + 1.5, y - 5), (x + 1.5, y - h * 0.8), (x + 11, y - 6)])


def kopno(l, cls, x0, x1, sea, top, strana='lijevo', step=8):
    """Kopno koje se spušta u more: strana = gdje je kopno (lijevo / desno)."""
    r = l.r; a, b = (x0, x1)
    pts = []
    x = a
    while x <= b + 0.1:
        t = (x - a) / (b - a)
        k = (1 - t) if strana == 'lijevo' else t  # 1 = unutrašnjost, 0 = obala
        y = sea - (sea - top) * (k ** 0.6) * (0.85 + 0.15 * math.sin(x / 37 + r.uniform(0, 0.3)))
        pts.append((x, y)); x += step
    pts = [(p[0], min(sea + 2, p[1])) for p in pts]
    izlaz = max(0, H - sea) * 2.4  # obala ispod razine mora ide koso prema gledatelju (bez okomitog zida)
    if strana == 'lijevo': l.add(cls, pts + [(b + izlaz, H), (a, H)])
    else: l.add(cls, pts + [(b, H), (a - izlaz, H)])
    return pts


def grad(l, cls, prof, x, w=300, tornjevi=3):
    r = l.r; xx = x - w / 2
    while xx < x + w / 2:
        bw = r.uniform(12, 22); bh = r.uniform(14, 34) * (1.2 - abs(xx - x) / w)
        y = yat(prof, xx + bw / 2) + 1
        if r.random() < 0.5: kuca(l, cls, xx + bw / 2, y, bw, bh, r.uniform(5, 9))
        else: l.add(cls, [(xx, y + 2), (xx, y - bh), (xx + bw, y - bh), (xx + bw, y + 2)])
        xx += bw + r.uniform(0, 3)
    for _ in range(tornjevi):
        tx = x + r.uniform(-w / 3, w / 3); toranj(l, cls, tx, yat(prof, tx) + 1, r.uniform(40, 55), r.uniform(7, 10), r.uniform(10, 16))


# ---------- teme (recepti) ----------
def t_alpe(l, o):
    far = gorje(l, 'k1', 168, o.get('vrh', 40), n=8, w=(70, 150), centar=o.get('centar', 540))
    snijeg(l, far, o.get('snijeg', 78))
    mid = gorje(l, 'k2', 182, 100, n=9, w=(50, 110), centar=o.get('centar', 540) + 160, glavni=False)
    if o.get('jezero'): jezero(l, 176, 190, 890, 9)
    near = tlo(l, 'k3', 194, 14, dolina=(540, 170, 18) if o.get('vijadukt') else None)
    suma(l, 'k3', near, X0, X1, 'jela', 0.055, (16, 30), izuzmi=(330, 750))
    if o.get('vijadukt'): vijadukt(l, 'k4', 400, 690, 156, near, 48)
    if o.get('selo', True): selo(l, 'k4', near, o.get('selo_x', 620 if o.get('vijadukt') else 560), 4)


def t_brda(l, o):
    if o.get('planine'):
        far = gorje(l, 'k1', 160, o.get('vrh', 60), n=7, w=(80, 160)); snijeg(l, far, o['snijeg']) if o.get('snijeg') else None
    else:
        gorje(l, 'k1', 160, 85, n=7, w=(90, 190), oster=False)
    mid = gorje(l, 'k2', 180, 118, n=8, w=(70, 150), oster=False, centar=440)
    if o.get('jezero'): jezero(l, 172, 230, 850, 8)
    if o.get('dunav'): jezero(l, 178, X0, X1, 10)
    if o.get('vinograd'): vinograd(l, 'k3', mid, 620, 900, 2)
    near = tlo(l, 'k3', 193, 12, dolina=(540, 150, 18) if o.get('vijadukt') else None)
    if o.get('rijeka'): rijeka(l, 560, 176, 470, 5, 120)
    v = o.get('drvo', 'drvo')
    suma(l, 'k3', near, X0, X1, v, o.get('gust', 0.04), (14, 26), izuzmi=(330, 760))
    if o.get('vijadukt'): vijadukt(l, 'k4', 410, 680, 160, near, 45)
    if o.get('most'): most(l, 'k4', 540, 172, 60, near)
    if o.get('vjetrenjaca'): vjetrenjaca(l, 'k4', 650, yat(near, 650) + 1)
    if o.get('grad'): grad(l, 'k4', near, 560, 260)
    elif o.get('selo', True): selo(l, 'k4', near, o.get('selo_x', 600), 5)


def t_ravnica(l, o):
    if o.get('planine'):
        far = gorje(l, 'k1', 168, o.get('vrh', 70), n=8, w=(60, 140)); snijeg(l, far, o.get('vrh', 70) + 25) if o.get('snijeg', True) else None
    else:
        gorje(l, 'k1', 166, 130, n=6, w=(120, 260), oster=False)
    pr = ravno(l, 'k2', 172)
    suma(l, 'k2', pr, X0, X1, o.get('drvo', 'drvo'), 0.035, (9, 15), izuzmi=(360, 720))
    if o.get('dunav') or o.get('rijeka_siroka'): jezero(l, 178, X0, X1, 9)
    near = ravno(l, 'k3', 184, 1)
    for i, y in enumerate((189, 195)): l.add('k2', [(X0, y), (X1, y - 0.5), (X1, y + 3 + i), (X0, y + 3 + i)])
    if o.get('rijeka'): rijeka(l, 500, 176, 400, 5, 120)
    if o.get('kanali'): kanali(l, 182, 3)
    m = o.get('motiv', 'selo')
    if m == 'vjetrenjaca': vjetrenjaca(l, 'k4', 540, 184, 46); selo(l, 'k4', near, 650, 3, False)
    elif m == 'moderna': [vjetrenjaca_moderna(l, 'k4', x, 172, h) for x, h in ((430, 55), (520, 66), (610, 58))]; selo(l, 'k4', near, 720, 3)
    elif m == 'silos': silos(l, 'k4', 520, 184, 44); suma(l, 'k3', near, 600, 640, 'drvo', 0.08, (16, 22))
    elif m == 'grad': grad(l, 'k4', near, 540, 300, 3)
    else: selo(l, 'k4', near, 540, 6)
    suma(l, 'k3', near, X0, X1, o.get('drvo', 'drvo'), 0.02, (14, 24), izuzmi=(300, 780))


def t_obala(l, o):
    sea = o.get('more', 162)
    if o.get('planine'):
        far = gorje(l, 'k1', sea + 2, o.get('vrh', 60), n=7, w=(70, 150), centar=760); o.get('snijeg') and snijeg(l, far, o['snijeg'])
    else:
        gorje(l, 'k1', sea + 2, 110, n=6, w=(90, 200), oster=False, centar=780)
    more(l, sea)
    for x, w, h in o.get('otoci', []): otok(l, 'k2', x, sea, w, h)
    if o.get('litice'):
        litica(l, 'ks', 'k3', X0, 470, 128, sea + 8, 'desno')
        near = [(X0, 124), (470, 127)]
        svjetionik(l, 400, 124, 52)
        suma(l, 'k3', [(X0, 124), (380, 126)], X0, 370, 'drvo', 0.03, (12, 18))
    else:
        strana = o.get('strana', 'lijevo')
        if strana == 'lijevo': near = kopno(l, 'k3', X0, 520, sea, o.get('kopno', 120), 'lijevo')
        else: near = kopno(l, 'k3', 560, X1, sea, o.get('kopno', 120), 'desno')
        v = o.get('drvo', 'drvo')
        if v: suma(l, 'k3', near, X0, X1, v, 0.035, (12, 22), izuzmi=(330, 760))
        if o.get('svjetionik', True):
            xs = 470 if strana == 'lijevo' else 610; svjetionik(l, xs, yat(near, xs) + 1, 50)
        if o.get('selo', True): selo(l, 'k4', near, 360 if strana == 'lijevo' else 720, 5, o.get('crkva', True))
        if o.get('grad'): grad(l, 'k4', near, 330 if strana == 'lijevo' else 760, 230)
    if o.get('jedrilica', True): jedrilica(l, 'k4', 660 if o.get('strana', 'lijevo') == 'lijevo' else 430, sea + 16)
    l.add('k3', [(X0, 196), (X1, 196), (X1, H), (X0, H)])


def t_jadran(l, o):
    sea = 160
    gorje(l, 'k1', sea + 2, o.get('vrh', 72), n=8, w=(80, 170), oster=True, jag=1.5, centar=300)
    more(l, sea)
    for x, w, h in ((200, 150, 16), (520, 120, 12), (860, 200, 20), (700, 70, 8)): otok(l, 'k2', x + l.r.uniform(-30, 30), sea + 8, w, h)
    near = kopno(l, 'k3', 520, X1, 186, 140, 'desno')
    suma(l, 'k3', near, 700, X1, ['cempres', 'maslina'], 0.05, (16, 30))
    selo(l, 'k4', near, 650, 5)
    jedrilica(l, 'k4', 420, 182)


def t_fjord(l, o):
    far = gorje(l, 'k1', 160, 42, n=6, w=(60, 130), centar=540); snijeg(l, far, 80)
    more(l, 158, 330, 760)
    lft = kopno(l, 'k2', X0, 460, 172, 60, 'lijevo'); rgt = kopno(l, 'k2', 640, X1, 172, 70, 'desno')
    more(l, 172)
    near_l = kopno(l, 'k3', X0, 330, 192, 130, 'lijevo'); near_r = kopno(l, 'k3', 760, X1, 192, 125, 'desno')
    suma(l, 'k3', near_l, X0, 300, 'jela', 0.06, (16, 28)); suma(l, 'k3', near_r, 790, X1, 'jela', 0.06, (16, 28))
    selo(l, 'k4', [(400, 172), (700, 172)], 470, 3, True, 15)
    jedrilica(l, 'k4', 600, 188)


def t_jezera(l, o):
    gorje(l, 'k1', 160, o.get('vrh', 115), n=7, w=(100, 220), oster=False)
    pr = ravno(l, 'k2', 166, 1)
    suma(l, 'k2', pr, X0, X1, 'jela', 0.07, (12, 20))
    jezero(l, 166, X0, X1, 14)
    near = tlo(l, 'k3', 192, 10)
    suma(l, 'k3', near, X0, X1, o.get('drvo', 'jela'), 0.07, (18, 34), izuzmi=(420, 680))
    kuca(l, 'k4', 520, yat(near, 520) + 1, 24, 14, 10); kuca(l, 'k4', 560, yat(near, 560) + 1, 12, 9, 6)
    if o.get('jedrilica'): jedrilica(l, 'k4', 760, 176, 20)


def t_vulkan(l, o):
    sea = o.get('more', 168)
    if o.get('planine_iza'): gorje(l, 'k1', sea, 90, n=6, w=(80, 160), oster=False, centar=200, glavni=False)
    vulkan(l, 'k1' if not o.get('planine_iza') else 'k2', o.get('x', 540), sea + 4, o.get('vrh', 45), o.get('sirina', 260), o.get('snijeg', 70))
    if o.get('more_da', True): more(l, sea)
    near = kopno(l, 'k3', X0, 620, sea + 10, 150, 'lijevo') if o.get('more_da', True) else tlo(l, 'k3', 192, 10)
    v = o.get('drvo')
    if v: suma(l, 'k3', near, X0, X1, v, 0.04, (14, 26), izuzmi=(380, 700))
    selo(l, 'k4', near, o.get('selo_x', 380), 4)
    if o.get('more_da', True): jedrilica(l, 'k4', 800, sea + 20)


def t_sredozemlje(l, o):
    if o.get('more'):
        gorje(l, 'k1', 162, o.get('vrh', 80), n=7, w=(80, 170), oster=o.get('oster', False), centar=300)
        more(l, 160)
        near = kopno(l, 'k3', X0, 660, 188, 118, 'lijevo')
    else:
        gorje(l, 'k1', 165, o.get('vrh', 75), n=7, w=(90, 180), oster=o.get('oster', False))
        mid = gorje(l, 'k2', 182, 125, n=8, w=(80, 160), oster=False, centar=420)
        suma(l, 'k2', mid, X0, X1, ['cempres', 'maslina'], 0.03, (10, 16))
        near = tlo(l, 'k3', 194, 12)
    suma(l, 'k3', near, X0, X1, o.get('drvo', ['cempres', 'maslina', 'maslina']), 0.04, (18, 32), izuzmi=(380, 700))
    if o.get('grad'): grad(l, 'k4', near, 520, 240)
    else: selo(l, 'k4', near, 520, 6)
    if o.get('vinograd'): vinograd(l, 'k3', near, 700, 1000, 2)


def t_toskana(l, o):
    gorje(l, 'k1', 160, 70, n=7, w=(80, 160), oster=o.get('alpe', False))
    mid = gorje(l, 'k2', 178, 120, n=9, w=(60, 130), oster=False)
    near = tlo(l, 'k3', 192, 16, n=7, w=(80, 160))
    for x in range(430, 660, 22): cempres(l, 'k4', x, yat(near, x) + 1, 30)
    kuca(l, 'k4', 690, yat(near, 690) + 1, 30, 16, 9)
    suma(l, 'k3', near, X0, X1, 'maslina', 0.03, (12, 18), izuzmi=(400, 740))
    vinograd(l, 'k3', mid, 120, 360, 2)


def t_visoravan(l, o):
    if o.get('planine'):
        far = gorje(l, 'k1', 160, o.get('vrh', 55), n=7, w=(60, 140)); snijeg(l, far, o.get('vrh', 55) + 28)
    mese(l, 'k1' if not o.get('planine') else 'k2', 170, [150, 400, 780, 990], (45, 75), (90, 160))
    pr = ravno(l, 'k2', 174)
    near = tlo(l, 'k3', 194, 8, dolina=(540, 120, 10))
    rijeka(l, 540, 176, 560, 4, 90, 20)
    most(l, 'k4', 540, 176, 70, near)
    if o.get('kaktus'): [kaktus(l, 'k3', x, yat(near, x) + 1, l.r.uniform(18, 30)) for x in (180, 260, 820, 900)]
    else: suma(l, 'k3', near, X0, X1, 'maslina', 0.02, (12, 18), izuzmi=(380, 720))
    selo(l, 'k4', near, 720, 4, o.get('crkva', True))


def t_stepa(l, o):
    if o.get('planine', True):
        far = gorje(l, 'k1', 166, o.get('vrh', 50), n=8, w=(70, 150)); snijeg(l, far, o.get('vrh', 50) + 28)
    pr = ravno(l, 'k2', 174, 1)
    near = ravno(l, 'k3', 186, 1)
    for x in range(20, 1080, 46): trava(l, 'k3', x + l.r.uniform(-12, 12), 186, l.r.uniform(5, 9))
    if o.get('suma'): suma(l, 'k2', pr, X0, X1, 'jela', 0.08, (12, 20), izuzmi=(380, 700))
    if o.get('jezero'): jezero(l, 176, 620, 960, 8)
    selo(l, 'k4', near, 540, 4, o.get('crkva', False))


def t_kanjon(l, o):
    mese(l, 'k1', 166, [90, 330, 560, 800, 1020], (50, 95), (90, 170))
    mese(l, 'k2', 182, [200, 470, 700, 930], (30, 60), (60, 130))
    near = ravno(l, 'k3', 190, 1.5)
    for x in (130, 260, 420, 650, 820, 980): kaktus(l, 'k3', x + l.r.uniform(-20, 20), 191, l.r.uniform(22, 38))


def t_pustinja(l, o):
    if o.get('planine'):
        far = gorje(l, 'k1', 166, 50, n=7, w=(70, 150)); snijeg(l, far, 76)
    gorje(l, 'k2', 180, 135, n=8, w=(80, 160), oster=False)
    near = tlo(l, 'k3', 194, 10, n=8)
    if o.get('kaktus', True):
        for x in (120, 280, 470, 600, 760, 930): kaktus(l, 'k3', x + l.r.uniform(-20, 20), yat(near, x) + 1, l.r.uniform(22, 40))
    if o.get('selo'): selo(l, 'k4', near, 540, 4)


def t_tropi(l, o):
    sea = o.get('more', 164)
    if o.get('vulkan'): vulkan(l, 'k1', 400, sea + 2, 70, 220)
    else: gorje(l, 'k1', sea + 2, o.get('vrh', 85), n=6, w=(70, 150), oster=False, centar=360)
    more(l, sea)
    for x, w, h in o.get('otoci', [(780, 120, 14), (960, 60, 8)]): otok(l, 'k2', x, sea, w, h)
    near = kopno(l, 'k3', X0, 640, 188, 150, 'lijevo')
    for x in (260, 330, 400, 470, 560): palma(l, 'k3', x + l.r.uniform(-15, 15), yat(near, x) + 1, l.r.uniform(34, 50))
    suma(l, 'k3', near, X0, 230, 'drvo', 0.05, (16, 26))
    if o.get('selo', True): selo(l, 'k4', near, 150, 3, False)
    jedrilica(l, 'k4', 720, sea + 18)


def t_prasuma(l, o):
    gorje(l, 'k1', 166, o.get('vrh', 85), n=7, w=(70, 150), oster=False)
    mid = gorje(l, 'k2', 180, 130, n=9, w=(60, 130), oster=False)
    suma(l, 'k2', mid, X0, X1, 'drvo', 0.035, (18, 30))
    near = tlo(l, 'k3', 194, 10)
    if o.get('rijeka', True): rijeka(l, 540, 176, 480, 6, 130)
    suma(l, 'k3', near, X0, X1, ['drvo', 'palma', 'drvo'], 0.04, (26, 44), izuzmi=(400, 690))
    if o.get('vulkan'): pass


def t_ande(l, o):
    far = gorje(l, 'k1', 168, 40, n=9, w=(60, 130), jag=3.5); snijeg(l, far, 85)
    mid = gorje(l, 'k2', 182, 105, n=8, w=(50, 110), glavni=False, centar=760)
    if o.get('jezero'): jezero(l, 176, 160, 820, 10)
    near = tlo(l, 'k3', 194, 10)
    if o.get('kaktus'): [kaktus(l, 'k3', x, yat(near, x) + 1, 26) for x in (180, 820, 940)]
    else: suma(l, 'k3', near, X0, X1, o.get('drvo', 'drvo'), 0.03, (12, 22), izuzmi=(360, 740))
    selo(l, 'k4', near, 560, 4, o.get('crkva', True))


def t_pampa(l, o):
    if o.get('planine'):
        far = gorje(l, 'k1', 168, 60, n=8, w=(60, 130)); snijeg(l, far, 88)
    else: gorje(l, 'k1', 166, 140, n=5, w=(150, 280), oster=False)
    ravno(l, 'k2', 174, 1)
    near = ravno(l, 'k3', 186, 1)
    for x in range(10, 1080, 38): trava(l, 'k3', x + l.r.uniform(-10, 10), 186, l.r.uniform(5, 8))
    krosnja(l, 'k3', 430, 187, 46); krosnja(l, 'k3', 470, 187, 30)
    vjetrenjaca_moderna(l, 'k4', 640, 187, 50) if o.get('pumpa', True) else None
    kuca(l, 'k4', 700, 187, 28, 14, 8)
    if o.get('rijeka'): jezero(l, 178, X0, X1, 7)


def t_zaledje(l, o):
    mese(l, 'k1', 174, [250, 830], (45, 62), (130, 190))
    gorje(l, 'k1', 172, 125, n=4, w=(120, 240), oster=False, centar=560)
    pr = ravno(l, 'k2', 178, 1)
    near = ravno(l, 'k3', 189, 1.2)
    for x in range(20, 1080, 55): grm(l, 'k3', x + l.r.uniform(-15, 15), 189, l.r.uniform(10, 18), l.r.uniform(5, 9))
    krosnja(l, 'k3', 470, 190, 50); krosnja(l, 'k3', 900, 190, 36)
    vjetrenjaca_moderna(l, 'k4', 600, 190, 52); kuca(l, 'k4', 650, 190, 26, 12, 7)


def t_dine(l, o):
    sea = 168
    gorje(l, 'k1', sea, 140, n=5, w=(150, 280), oster=False)
    more(l, sea)
    near = gorje(l, 'k2', 186, 148, n=8, w=(60, 120), oster=False, centar=420, glavni=True)
    for x in range(30, 1060, 34): trava(l, 'k3', x + l.r.uniform(-8, 8), yat(near, x) + 1, l.r.uniform(6, 10))
    svjetionik(l, 560, yat(near, 560) + 1, 62)
    kuca(l, 'k4', 600, yat(near, 600) + 1, 18, 10, 9)
    l.add('k3', [(X0, 192), (X1, 191), (X1, H), (X0, H)])
    if o.get('jedrilica', True): jedrilica(l, 'k4', 860, 176, 22)


def t_klanac(l, o):
    gorje(l, 'k1', 160, 60, n=7, w=(70, 150), oster=True, jag=2)
    lft = kopno(l, 'k2', X0, 470, 190, 80, 'lijevo'); rgt = kopno(l, 'k2', 610, X1, 190, 90, 'desno')
    floor = [(X0, 186), (X1, 186)]
    rijeka(l, 540, 160, 540, 10, 140, 10)
    suma(l, 'k3', lft, X0, 400, 'jela', 0.05, (14, 24)); suma(l, 'k3', rgt, 680, X1, 'jela', 0.05, (14, 24))
    most(l, 'k4', 540, 170, 80, [(X0, 194), (X1, 194)])
    selo(l, 'k4', lft, 380, 3, False); selo(l, 'k4', rgt, 700, 3, True)


def t_gorje_jezero(l, o):
    gorje(l, 'k1', 165, o.get('vrh', 62), n=7, w=(90, 190), oster=False)
    mid = gorje(l, 'k2', 178, 110, n=7, w=(80, 160), oster=False, centar=700, glavni=False)
    jezero(l, 172, 140, 920, 10)
    near = tlo(l, 'k3', 194, 12)
    kuca(l, 'k4', 520, yat(near, 520) + 1, 26, 12, 9)
    if o.get('vijadukt'): vijadukt(l, 'k4', 600, 860, 150, near, 36)
    suma(l, 'k3', near, X0, 300, 'jela', 0.03, (14, 22))


def t_grad(l, o):
    if o.get('more'):
        gorje(l, 'k1', 162, o.get('vrh', 85), n=6, w=(80, 170), oster=False, centar=300)
        more(l, 160)
        near = kopno(l, 'k3', X0, 760, 186, 130, 'lijevo')
        jedrilica(l, 'k4', 880, 178)
    else:
        gorje(l, 'k1', 165, o.get('vrh', 90), n=6, w=(90, 190), oster=False)
        near = tlo(l, 'k3', 192, o.get('brdo', 8), dolina=None)
        if o.get('brdo', 8) > 15: pass
    grad(l, 'k4', near, 530, o.get('sirina', 320), 3)
    suma(l, 'k3', near, X0, X1, o.get('drvo', 'drvo'), 0.025, (14, 22), izuzmi=(330, 750))


TEME = {'alpe': t_alpe, 'brda': t_brda, 'ravnica': t_ravnica, 'obala': t_obala, 'jadran': t_jadran, 'fjord': t_fjord, 'jezera': t_jezera,
        'vulkan': t_vulkan, 'sredozemlje': t_sredozemlje, 'toskana': t_toskana, 'visoravan': t_visoravan, 'stepa': t_stepa,
        'kanjon': t_kanjon, 'pustinja': t_pustinja, 'tropi': t_tropi, 'prasuma': t_prasuma, 'ande': t_ande, 'pampa': t_pampa,
        'zaledje': t_zaledje, 'dine': t_dine, 'klanac': t_klanac, 'gorje_jezero': t_gorje_jezero, 'grad': t_grad}


# ---------- zemlje (katalog paleta, Gemini-dokument str. 9–13) ----------
# kod: (naziv, skupina, A, B, C, tema, opcije)
ZE, SI, ME, AM, JA = ('Zapadna i sjeverna Europa', 'Središnja, istočna i jugoistočna Europa', 'Mediteran i Euroazija',
                      'Sjeverna i Srednja Amerika, Karibi', 'Južna Amerika, Australija i Oceanija')
Z = {
  # Zapadna i sjeverna Europa
  'DE': ('Njemačka', ZE, '#383B40', '#B84A49', '#D8A533', 'brda', {'rijeka': True, 'gust': 0.05}),
  'FR': ('Francuska', ZE, '#456C9C', '#C65A5D', '#F5F1EC', 'brda', {'vijadukt': True, 'selo_x': 760}),
  'GB': ('Ujedinjeno Kraljevstvo', ZE, '#354E78', '#B84D56', '#F5F2ED', 'obala', {'strana': 'desno', 'kopno': 128}),
  'IE': ('Irska', ZE, '#55936F', '#D28B47', '#F5F2EA', 'brda', {'gust': 0.015, 'selo_x': 560}),
  'NL': ('Nizozemska', ZE, '#426C9C', '#B95A59', '#F5F2EC', 'ravnica', {'kanali': True, 'motiv': 'vjetrenjaca'}),
  'BE': ('Belgija', ZE, '#3A3C40', '#C45D59', '#D6AA40', 'ravnica', {'motiv': 'grad'}),
  'LU': ('Luksemburg', ZE, '#6BA4CB', '#CA686B', '#F4F3EF', 'brda', {'vijadukt': True, 'gust': 0.06}),
  'DK': ('Danska', ZE, '#B94D55', '#F1D9D8', '#F7F5F0', 'ravnica', {'motiv': 'moderna'}),
  'SE': ('Švedska', ZE, '#4C78A2', '#D7B849', '#EAF0F3', 'jezera', {'jedrilica': True}),
  'NO': ('Norveška', ZE, '#405A81', '#B8595E', '#F4F2EE', 'fjord', {}),
  'FI': ('Finska', ZE, '#4F78A7', '#DBE5EE', '#F8F7F2', 'jezera', {'vrh': 135}),
  'IS': ('Island', ZE, '#537BA8', '#BE5D60', '#F4F4F0', 'vulkan', {'vrh': 52, 'snijeg': 78}),
  'EE': ('Estonija', ZE, '#5998C8', '#45484C', '#F4F3EF', 'obala', {'drvo': 'jela', 'strana': 'lijevo', 'kopno': 145}),
  'LV': ('Latvija', ZE, '#914A56', '#D9A5A9', '#F6F2EF', 'ravnica', {'rijeka': True, 'drvo': 'jela'}),
  'LT': ('Litva', ZE, '#58846A', '#C96B59', '#D6B34E', 'jezera', {'drvo': ['jela', 'drvo']}),
  'AT': ('Austrija', ZE, '#BD5058', '#E6A3A6', '#F6F4EF', 'alpe', {'vijadukt': True}),
  'CH': ('Švicarska', ZE, '#BF5059', '#E8B4B5', '#F7F5F0', 'alpe', {'jezero': True}),
  'LI': ('Lihtenštajn', ZE, '#496B9B', '#BA565E', '#D6B65F', 'alpe', {'vrh': 55, 'centar': 420}),
  # Središnja, istočna i jugoistočna Europa
  'PL': ('Poljska', SI, '#C36070', '#E8B9BE', '#F6F3EF', 'ravnica', {'rijeka': True}),
  'CZ': ('Češka', SI, '#506F9E', '#B9505A', '#F6F4EF', 'brda', {'grad': True}),
  'SK': ('Slovačka', SI, '#5078A5', '#C05A62', '#F4F2EE', 'brda', {'planine': True, 'vrh': 50, 'snijeg': 78, 'drvo': 'jela', 'gust': 0.06}),
  'HU': ('Mađarska', SI, '#68926F', '#BB5B61', '#F5F2EC', 'ravnica', {'dunav': True}),
  'RO': ('Rumunjska', SI, '#4F77A8', '#D7B348', '#BF5C62', 'brda', {'planine': True, 'vrh': 55, 'drvo': 'jela', 'gust': 0.06}),
  'BG': ('Bugarska', SI, '#609674', '#C66265', '#F4F3EC', 'brda', {'planine': True, 'vrh': 62, 'snijeg': 85, 'vinograd': True}),
  'SI': ('Slovenija', SI, '#497BA9', '#C35F64', '#F4F2EF', 'alpe', {'jezero': True, 'vrh': 48}),
  'HR': ('Hrvatska', SI, '#527EAE', '#C85A60', '#F6F3EF', 'jadran', {}),
  'BA': ('Bosna i Hercegovina', SI, '#4E73A6', '#DAB74B', '#F5F3EE', 'klanac', {}),
  'RS': ('Srbija', SI, '#5078A3', '#B9545D', '#F6F3EF', 'ravnica', {'dunav': True, 'motiv': 'selo'}),
  'ME': ('Crna Gora', SI, '#B74E58', '#C9A453', '#F5EEE4', 'obala', {'planine': True, 'vrh': 45, 'strana': 'desno', 'drvo': 'cempres', 'kopno': 115}),
  'MK': ('Sjeverna Makedonija', SI, '#BC5357', '#D9B34B', '#F6EFD9', 'brda', {'planine': True, 'vrh': 55, 'jezero': True}),
  'AL': ('Albanija', SI, '#BC5158', '#40444A', '#F3E9E6', 'sredozemlje', {'more': True, 'oster': True, 'vrh': 50}),
  'XK': ('Kosovo', SI, '#4D76A8', '#D0AD55', '#F5F3EE', 'brda', {'planine': True, 'vrh': 58}),
  'UA': ('Ukrajina', SI, '#4C83B8', '#DDB94D', '#EDF0E8', 'ravnica', {'rijeka_siroka': True}),
  'MD': ('Moldova', SI, '#4C77A8', '#D4B34F', '#B95C62', 'brda', {'vinograd': True, 'selo_x': 560}),
  'BY': ('Bjelorusija', SI, '#BE585C', '#62936F', '#F4F0EB', 'jezera', {'vrh': 140, 'drvo': ['jela', 'drvo']}),
  # Mediteran i Euroazija
  'ES': ('Španjolska', ME, '#BE5355', '#D9A83D', '#F3E6CB', 'sredozemlje', {'vrh': 70, 'drvo': 'maslina', 'vinograd': True}),
  'PT': ('Portugal', ME, '#4D8A6C', '#BC5358', '#D6B44E', 'obala', {'strana': 'lijevo', 'drvo': 'maslina'}),
  'IT': ('Italija', ME, '#59936F', '#C25F65', '#F6F4EF', 'toskana', {}),
  'GR': ('Grčka', ME, '#4D81B4', '#DCE7F1', '#F7F5F0', 'sredozemlje', {'more': True, 'vrh': 70, 'drvo': ['maslina', 'cempres']}),
  'MT': ('Malta', ME, '#C06066', '#E1B4B7', '#F6F2E9', 'obala', {'strana': 'desno', 'kopno': 140, 'drvo': None}),
  'CY': ('Cipar', ME, '#C98A52', '#7F9270', '#F6F2E7', 'sredozemlje', {'more': True, 'vrh': 85, 'drvo': ['maslina', 'cempres']}),
  'AD': ('Andora', ME, '#4D76A9', '#D8B54D', '#C45F64', 'alpe', {'vrh': 46}),
  'MC': ('Monako', ME, '#C35962', '#E8B6B8', '#F6F4EF', 'grad', {'more': True, 'vrh': 70, 'drvo': 'palma'}),
  'SM': ('San Marino', ME, '#6FA9D0', '#DCEAF1', '#F7F6F2', 'grad', {'brdo': 30, 'vrh': 110, 'sirina': 220}),
  'VA': ('Vatikan', ME, '#D6B94C', '#EAE5CE', '#F7F5F0', 'grad', {'drvo': 'cempres', 'sirina': 380}),
  'TR': ('Turska', ME, '#BA5159', '#E0B1B2', '#F7F3ED', 'visoravan', {'planine': True, 'vrh': 50}),
  'RU': ('Rusija', ME, '#547DA9', '#BC5C63', '#F5F3EE', 'stepa', {'planine': False, 'suma': True, 'crkva': True}),
  'KZ': ('Kazahstan', ME, '#56A6B8', '#D8B64D', '#EAF2ED', 'stepa', {'vrh': 45}),
  'GE': ('Gruzija', ME, '#C45A61', '#E6B3B7', '#F6F4EF', 'brda', {'planine': True, 'vrh': 40, 'snijeg': 75, 'vinograd': True}),
  'AM': ('Armenija', ME, '#BD5B61', '#537DAA', '#D69A4C', 'visoravan', {'planine': True, 'vrh': 42}),
  'AZ': ('Azerbajdžan', ME, '#5B9DC6', '#C65F64', '#62A17C', 'obala', {'planine': True, 'vrh': 50, 'snijeg': 80, 'strana': 'desno', 'drvo': None}),
  # Sjeverna i Srednja Amerika, Karibi
  'CA': ('Kanada', AM, '#BB545B', '#E4B2B3', '#F7F4EF', 'alpe', {'jezero': True, 'selo': False, 'vrh': 42}),
  'US': ('SAD', AM, '#3D5A86', '#B85761', '#F4F1EB', 'kanjon', {}),
  'MX': ('Meksiko', AM, '#568C6D', '#BA565B', '#F5F0E7', 'visoravan', {'kaktus': True, 'planine': True, 'vrh': 48}),
  'BZ': ('Belize', AM, '#4E77A9', '#BF6066', '#F5F1EB', 'tropi', {}),
  'CR': ('Kostarika', AM, '#456C99', '#C36067', '#F4F3ED', 'prasuma', {'vrh': 70}),
  'SV': ('El Salvador', AM, '#527FB0', '#D5E4F0', '#F5F4EE', 'vulkan', {'more_da': False, 'drvo': 'drvo', 'vrh': 55, 'snijeg': None, 'planine_iza': True}),
  'GT': ('Gvatemala', AM, '#71ADD0', '#D7E8F0', '#F5F4EE', 'vulkan', {'more_da': False, 'drvo': 'drvo', 'vrh': 45, 'snijeg': None, 'x': 600}),
  'HN': ('Honduras', AM, '#63AFC1', '#D7EAF0', '#F6F5EF', 'tropi', {'vrh': 75}),
  'NI': ('Nikaragva', AM, '#5285B6', '#DCE8F2', '#F5F4EE', 'vulkan', {'drvo': 'palma', 'vrh': 50, 'snijeg': None}),
  'PA': ('Panama', AM, '#4F7AA8', '#C05C64', '#F6F4EF', 'prasuma', {'vrh': 95}),
  'AG': ('Antigva i Barbuda', AM, '#C15D63', '#5A89B8', '#D7AE49', 'tropi', {'vrh': 115}),
  'BS': ('Bahami', AM, '#54A9B6', '#D9C253', '#41474B', 'tropi', {'vrh': 140, 'otoci': [(620, 90, 8), (800, 140, 10), (990, 70, 6)]}),
  'BB': ('Barbados', AM, '#4C70A8', '#D8B547', '#3F444B', 'tropi', {'vrh': 125, 'otoci': []}),
  'CU': ('Kuba', AM, '#527EAF', '#C25C62', '#F6F3EF', 'ravnica', {'motiv': 'grad', 'drvo': 'palma'}),
  'DM': ('Dominika', AM, '#5A956F', '#D6B848', '#BB6465', 'prasuma', {'vrh': 60}),
  'DO': ('Dominikanska Republika', AM, '#426D9C', '#C15B61', '#F4F2EF', 'tropi', {'vrh': 70}),
  'GD': ('Grenada', AM, '#60946E', '#D7B84F', '#C15E64', 'tropi', {'vrh': 80, 'otoci': [(820, 90, 10)]}),
  'HT': ('Haiti', AM, '#4A70A5', '#B95661', '#F0ECE6', 'tropi', {'vrh': 65}),
  'JM': ('Jamajka', AM, '#5B936F', '#D8B948', '#41484C', 'tropi', {'vrh': 58, 'otoci': []}),
  'KN': ('Sveti Kristofor i Nevis', AM, '#5A936E', '#BE5D62', '#D3B04D', 'tropi', {'vulkan': True, 'otoci': [(850, 110, 30)]}),
  'LC': ('Sveta Lucija', AM, '#69ADD0', '#D6B84F', '#43484F', 'tropi', {'vrh': 48, 'otoci': [(800, 40, 40), (870, 40, 34)]}),
  'VC': ('Sveti Vincent i Grenadini', AM, '#5B93BA', '#D6B84D', '#639871', 'tropi', {'vrh': 90, 'otoci': [(700, 60, 8), (820, 80, 10), (950, 60, 7), (1050, 50, 6)]}),
  'TT': ('Trinidad i Tobago', AM, '#BE545D', '#41444A', '#F5F1EC', 'tropi', {'vrh': 85}),
  # Južna Amerika, Australija i Oceanija
  'AR': ('Argentina', JA, '#74AFD2', '#D8B84D', '#F6F4EF', 'pampa', {'planine': True}),
  'BO': ('Bolivija', JA, '#C45B62', '#D5B648', '#63966F', 'ande', {'jezero': True, 'kaktus': True}),
  'BR': ('Brazil', JA, '#518D69', '#D2B849', '#4F78A6', 'prasuma', {'vrh': 100}),
  'CL': ('Čile', JA, '#4B78AA', '#BE5C63', '#F5F2ED', 'pustinja', {'planine': True}),
  'EC': ('Ekvador', JA, '#D7B64A', '#4E79A9', '#BD5F65', 'vulkan', {'more_da': False, 'drvo': 'drvo', 'vrh': 42, 'snijeg': 72, 'planine_iza': True}),
  'GY': ('Gvajana', JA, '#65966E', '#D5B64D', '#BF5E62', 'prasuma', {'vrh': 120}),
  'CO': ('Kolumbija', JA, '#D7B64D', '#507BA8', '#C06065', 'ande', {'drvo': ['drvo', 'palma']}),
  'PY': ('Paragvaj', JA, '#BD5A63', '#537DAA', '#F5F2EE', 'pampa', {'rijeka': True, 'pumpa': False}),
  'PE': ('Peru', JA, '#C25C65', '#E7B8BA', '#F6F3EE', 'ande', {}),
  'SR': ('Surinam', JA, '#64996F', '#BE5D63', '#D7B74E', 'prasuma', {'vrh': 125}),
  'UY': ('Urugvaj', JA, '#639AC8', '#D6B74A', '#F6F4EF', 'obala', {'strana': 'lijevo', 'kopno': 150, 'drvo': 'drvo'}),
  'VE': ('Venezuela', JA, '#D7B84B', '#4D78A8', '#BE5B63', 'visoravan', {}),
  'AU': ('Australija', JA, '#3F6391', '#B85C63', '#F5F2EC', 'zaledje', {}),
  'NZ': ('Novi Zeland', JA, '#416B9A', '#B85961', '#F5F3EF', 'alpe', {'jezero': True, 'selo': False, 'vrh': 44}),
}

# ---------- područja aktivnih karata (prijedlog – čeka potvrdu Kresimira; šifre regija kao u obrisu karte u bazi) ----------
# BA: u obrisu više regija dijeli istu šifru (BA-BIH, BA-SRP) – zato „šifra#naziv“ (naziv točno kao u obrisu).
P = {
  'DE': {
    'sjever': (['DE-SH', 'DE-HH', 'DE-NI', 'DE-HB', 'DE-MV'], 'dine', {}),
    'alpe': (['DE-BY'], 'alpe', {}),
    'svarcvald': (['DE-BW'], 'brda', {'drvo': 'jela', 'gust': 0.08}),
    'rajna': (['DE-RP', 'DE-SL', 'DE-HE', 'DE-NW'], 'brda', {'vinograd': True, 'dunav': True, 'selo_x': 520}),
    'istok': (['DE-BB', 'DE-BE', 'DE-ST', 'DE-SN', 'DE-TH'], 'jezera', {'drvo': ['jela', 'drvo'], 'vrh': 130}),
  },
  'AT': {
    'alpe': (['AT-8', 'AT-7', 'AT-5', 'AT-2'], 'alpe', {'jezero': True}),
    'dunav': (['AT-3', 'AT-4', 'AT-9'], 'brda', {'dunav': True, 'vinograd': True}),
    'istok': (['AT-1', 'AT-6'], 'brda', {'vinograd': True, 'gust': 0.03}),
  },
  'CH': {
    'alpe': (['CH-VS', 'CH-GR', 'CH-UR', 'CH-GL', 'CH-OW', 'CH-NW'], 'alpe', {'vijadukt': True, 'vrh': 40}),
    'tesin': (['CH-TI'], 'alpe', {'jezero': True, 'vrh': 52, 'centar': 420}),
    'jura': (['CH-JU', 'CH-NE', 'CH-SO', 'CH-BL', 'CH-BS', 'CH-SH'], 'brda', {'drvo': 'jela', 'gust': 0.06}),
    'zenevsko': (['CH-GE', 'CH-VD', 'CH-FR'], 'brda', {'jezero': True, 'vinograd': True, 'planine': True, 'vrh': 55, 'snijeg': 80}),
    'srediste': (['CH-ZH', 'CH-AG', 'CH-LU', 'CH-ZG', 'CH-SZ', 'CH-SG', 'CH-TG', 'CH-AR', 'CH-AI', 'CH-BE'], 'brda',
                 {'jezero': True, 'planine': True, 'vrh': 62, 'snijeg': 88}),
  },
  'HR': {
    'istra': (['HR-IK'], 'sredozemlje', {'vinograd': True, 'vrh': 95}),
    'dalmacija': (['HR-DA'], 'jadran', {}),
    'slavonija': (['HR-SL'], 'ravnica', {'rijeka': True}),
    'zagorje': (['HR-SJ'], 'brda', {'vinograd': True, 'selo_x': 560}),
    'sredisnja': (['HR-SR'], 'brda', {'rijeka': True, 'gust': 0.05, 'planine': True, 'vrh': 80}),
  },
  'GB': {
    'skotska': (['GB-SC'], 'gorje_jezero', {}),
    'sjever': (['GB-NE'], 'gorje_jezero', {'vijadukt': True, 'vrh': 95}),
    'wales': (['GB-MW'], 'brda', {'planine': True, 'vrh': 65, 'gust': 0.02}),
    'jugozapad': (['GB-SW'], 'obala', {'strana': 'lijevo', 'kopno': 118}),
    'jugoistok': (['GB-LS'], 'obala', {'litice': True}),
    'sjeverna_irska': (['GB-NI'], 'obala', {'strana': 'desno', 'kopno': 132, 'drvo': None}),
  },
  'RS': {
    'vojvodina': (['RS-01', 'RS-02', 'RS-03', 'RS-04', 'RS-05', 'RS-06', 'RS-07'], 'ravnica', {'motiv': 'vjetrenjaca'}),
    'dunav': (['RS-00', 'RS-10', 'RS-11', 'RS-14'], 'brda', {'dunav': True, 'planine': True, 'vrh': 85}),
    'sumadija': (['RS-08', 'RS-09', 'RS-12', 'RS-13', 'RS-17', 'RS-19'], 'brda', {'gust': 0.05}),
    'zapad': (['RS-16', 'RS-18'], 'brda', {'planine': True, 'vrh': 58, 'drvo': 'jela', 'gust': 0.07}),
    'jug': (['RS-15', 'RS-20', 'RS-21', 'RS-22', 'RS-23', 'RS-24'], 'brda', {'planine': True, 'vrh': 52, 'snijeg': 80, 'rijeka': True}),
  },
  'BA': {
    'hercegovina': (['BA-BIH#Herzegovina-Neretva', 'BA-X07~#Trebinje', 'BA-BIH#West Herzegovina'], 'klanac', {}),
    'krajina': (['BA-X02~#Banja Luka', 'BA-BIH#Una-Sana', 'BA-BIH#West Bosnia'], 'brda', {'rijeka': True, 'drvo': 'jela', 'gust': 0.05}),
    'posavina': (['BA-X01~#Doboj', 'BA-SRP#Posavina', 'BA-BRC#Brčko Distrikt', 'BA-X03~#Bijeljina', 'BA-BIH#Tuzla'], 'ravnica', {'rijeka_siroka': True}),
    'planine': (['BA-BIH#Central Bosnia', 'BA-BIH#Zenica-Doboj', 'BA-BIH#Sarajevo', 'BA-X05~#Sarajevo-romanija', 'BA-X06~#Foča',
                 'BA-X04~#Vlasenica', 'BA-BIH#Bosnian Podrinje'], 'brda', {'planine': True, 'vrh': 55, 'snijeg': 82, 'drvo': 'jela', 'gust': 0.06}),
  },
  'US': {
    'sjeveroistok': (['US-ME', 'US-NH', 'US-VT', 'US-MA', 'US-RI', 'US-CT', 'US-NY', 'US-NJ', 'US-PA', 'US-DE', 'US-MD', 'US-DC'], 'obala',
                     {'strana': 'lijevo', 'kopno': 125, 'drvo': 'jela'}),
    'apalaci': (['US-WV', 'US-VA', 'US-KY', 'US-TN', 'US-NC'], 'brda', {'gust': 0.07, 'drvo': ['jela', 'drvo'], 'vijadukt': True}),
    'jug': (['US-SC', 'US-GA', 'US-FL', 'US-AL', 'US-MS', 'US-LA', 'US-AR'], 'tropi', {'vrh': 140, 'otoci': []}),
    'ravnice': (['US-ND', 'US-SD', 'US-NE', 'US-KS', 'US-OK', 'US-IA', 'US-MN', 'US-WI', 'US-MI', 'US-IL', 'US-IN', 'US-OH', 'US-MO'], 'ravnica',
                {'motiv': 'silos'}),
    'stjenjak': (['US-MT', 'US-WY', 'US-CO', 'US-ID'], 'alpe', {'jezero': True, 'selo': False}),
    'jugozapad': (['US-AZ', 'US-NM', 'US-UT', 'US-NV', 'US-TX'], 'kanjon', {}),
    'pacifik': (['US-CA', 'US-OR', 'US-WA'], 'obala', {'strana': 'desno', 'planine': True, 'vrh': 55, 'snijeg': 85, 'drvo': 'jela', 'kopno': 110}),
  },
}


def crtaj(ime, tema, o):
    l = L(ime); TEME[tema](l, o); return l.svg()


def provjeri(s):
    import re
    greske = []
    if len(s.encode()) > 15 * 1024: greske.append(f'{len(s.encode())} B')
    for zab in ('fill', 'stroke', 'style', 'opacity', '<defs', '<text', '<image', 'gradient', 'filter'):
        if zab in s: greske.append(zab)
    for c in re.findall(r'class="([^"]+)"', s):
        if c not in ('k1', 'k2', 'k3', 'k4', 'kv', 'ks'): greske.append('klasa ' + c)
    ys = []
    for sub in re.findall(r'M([^z]+)z', s):
        a, rel = sub.split('l') if 'l' in sub else (sub, '')
        nums = [float(v) for v in re.findall(r'-?\d+(?:\.\d+)?', a)]; x, y = nums[0], nums[1]; ys.append(y)
        rn = [float(v) for v in re.findall(r'-?\d+(?:\.\d+)?', rel)]
        for i in range(0, len(rn) - 1, 2): x += rn[i]; y += rn[i + 1]; ys.append(y)
    if min(ys) < 38: greske.append(f'vrh y {min(ys):.1f}')
    if max(ys) > 205: greske.append(f'dno y {max(ys):.1f}')
    return greske


if __name__ == '__main__':
    base = os.path.dirname(os.path.abspath(__file__)); popis = []; pod = {}

    def zapisi(kod, ime, tema, o, podrucje, regije):
        s = crtaj(ime, tema, o); open(os.path.join(base, kod, ime + '.svg'), 'w', encoding='utf-8').write(s)
        naziv, skup, a, b, c = Z[kod][:5]
        popis.append({'kod': kod, 'naziv': naziv, 'skupina': skup, 'boje': [a, b, c], 'datoteka': f'{kod}/{ime}.svg', 'tema': tema,
                      'podrucje': podrucje, 'regije': regije, 'greske': provjeri(s), 'kb': round(len(s.encode()) / 1024, 1), 'svg': s})

    for kod, (naziv, skup, a, b, c, tema, o) in Z.items():
        os.makedirs(os.path.join(base, kod), exist_ok=True)
        zapisi(kod, kod, tema, o, None, [])
        for p, (reg, t, op) in P.get(kod, {}).items():
            zapisi(kod, f'{kod}-{p}', t, op, p, reg); pod.setdefault(kod, {})[p] = reg
    json.dump(pod, open(os.path.join(base, 'podrucja.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    import pregled; pregled.napravi(base, popis)
    los = [(p['datoteka'], p['greske']) for p in popis if p['greske']]
    print(len(popis), 'krajolika;', 'najveći', max(p['kb'] for p in popis), 'KB;', 'greške:', los or 'nema')
