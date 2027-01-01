# spoji_zvuk.py (29. 12. 2026.) - odobreni zvuk hrvatskog oglasa stavi u sve ostale jezike istog oglasa
#   python spoji_zvuk.py 24                -> svi jezici oglasa EP24 koji još nemaju zvuk (gotove preskače)
#   python spoji_zvuk.py 24 de en fr       -> samo ti jezici, i ako već postoje (npr. nakon novog zvuka)
#   python spoji_zvuk.py 24 --sve          -> svi jezici ponovno
# Zvuk uzima iz A_Video_Zvuk/E24-Oglas-24/EP24-Oglas_hr_1080_zvuk.mp4, slike iz Video-MPEG-proba/E24-Oglas-24, sprema pokraj hrvatskog.
# Slika se ne kodira ponovno: sličice i zvuk samo se prepišu u novu datoteku, zato traje kratko i kvaliteta ostaje ista. Izvornici se ne diraju.
# Ako video nema jednako sličica i jednako trajanje kao hrvatski, preskoči ga i to javi. Ne treba nikakav dodatni paket.
import glob, os, re, struct, sys, time
try: sys.stdout.reconfigure(encoding="utf-8")
except Exception: pass

ART = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
IZVORI, CILJ = os.path.join(ART, "Video-MPEG-proba"), os.path.join(ART, "A_Video_Zvuk")
u32 = lambda b, i: struct.unpack_from(">I", b, i)[0]


# ---------------- čitanje MP4 ----------------
def kutije(b, s, e):
    """popis (vrsta, početak, početak sadržaja, kraj)"""
    van = []
    while s + 8 <= e:
        n, v, h = u32(b, s), bytes(b[s + 4:s + 8]), 8
        if n == 1: n, h = struct.unpack_from(">Q", b, s + 8)[0], 16
        elif n == 0: n = e - s
        if n < h or s + n > e: raise ValueError("oštećena MP4 datoteka")
        van.append((v, s, s + h, s + n)); s += n
    return van


def nadji(b, s, e, *put):
    for v in put:
        k = [x for x in kutije(b, s, e) if x[0] == v]
        if not k: return None
        _, _, s, e = k[0]
    return s, e


def staza(b, trak):
    """sve o jednoj stazi (slika ili zvuk): vrsta, sličice/paketi po komadima, trajanje"""
    s, e = trak[2], trak[3]; mdia = nadji(b, s, e, b"mdia"); stbl = nadji(b, *mdia, b"minf", b"stbl")
    vrsta = bytes(b[nadji(b, *mdia, b"hdlr")[0] + 8:][:4]).decode(); m = nadji(b, *mdia, b"mdhd")[0]
    if b[m] != 0 or nadji(b, *stbl, b"co64"): raise ValueError("nepoznat oblik MP4 datoteke")
    takt, traje = u32(b, m + 12), u32(b, m + 16)
    z = nadji(b, *stbl, b"stsz")[0]; jednako, n = u32(b, z + 4), u32(b, z + 8); vel = [jednako] * n if jednako else list(struct.unpack_from(">%dI" % n, b, z + 12))
    z = nadji(b, *stbl, b"stco")[0]; mj = list(struct.unpack_from(">%dI" % u32(b, z + 4), b, z + 8))
    z = nadji(b, *stbl, b"stsc")[0]; sc = [struct.unpack_from(">II", b, z + 8 + 12 * i) for i in range(u32(b, z + 4))]
    z = nadji(b, *stbl, b"stts")[0]; vr = []; t = 0
    for i in range(u32(b, z + 4)):
        k, d = struct.unpack_from(">II", b, z + 8 + 8 * i)
        for _ in range(k): vr.append(t); t += d
    kom, p = [], 0                                                        # komadi: (vrijeme u sekundama, početak, duljina)
    for i, o in enumerate(mj, 1):
        k = [x for x in sc if x[0] <= i][-1][1]; kom.append((vr[p] / takt, o, sum(vel[p:p + k]))); p += k
    if p != n: raise ValueError("nepotpun popis sličica")
    return dict(vrsta=vrsta, trak=bytes(b[trak[1]:trak[3]]), kom=kom, n=n, sek=traje / takt)


def procitaj(put):
    b = open(put, "rb").read(); vrh = kutije(b, 0, len(b)); moov = [x for x in vrh if x[0] == b"moov"][0]
    dj = kutije(b, moov[2], moov[3]); st = [staza(b, x) for x in dj if x[0] == b"trak"]; mv = [x for x in dj if x[0] == b"mvhd"][0]
    if b[mv[2]] != 0: raise ValueError("nepoznat oblik MP4 datoteke")
    return dict(b=b, ftyp=b"".join(b[x[1]:x[3]] for x in vrh if x[0] == b"ftyp"), mvhd=bytes(b[mv[1]:mv[3]]), takt=u32(b, mv[2] + 12),
                ostalo=b"".join(b[x[1]:x[3]] for x in dj if x[0] not in (b"mvhd", b"trak")), slika=[s for s in st if s["vrsta"] == "vide"], zvuk=[s for s in st if s["vrsta"] == "soun"])


# ---------------- pisanje ----------------
def u_trak(trak, mjesta, broj):
    """staza s novim mjestima komada u datoteci i novim rednim brojem"""
    t = bytearray(trak); tk = nadji(t, 8, len(t), b"tkhd")[0]; struct.pack_into(">I", t, tk + (12 if t[tk] == 0 else 20), broj)
    z = nadji(t, 8, len(t), b"mdia", b"minf", b"stbl", b"stco")[0]; struct.pack_into(">%dI" % len(mjesta), t, z + 8, *mjesta); return bytes(t)


def spoji(video, zv, izlaz):
    """slika iz video + zvuk iz zv; moov na početku, slika i zvuk isprepleteni po vremenu"""
    sl, zu = video["slika"][0], zv["zvuk"][0]; red = sorted([(k[0], 0, i) for i, k in enumerate(sl["kom"])] + [(k[0], 1, i) for i, k in enumerate(zu["kom"])])
    def moov(ms, mz):
        mv = bytearray(video["mvhd"]); struct.pack_into(">I", mv, 8 + 16, max(u32(video["mvhd"], 24), u32(zv["mvhd"], 24))); struct.pack_into(">I", mv, len(mv) - 4, 3)
        t = bytes(mv) + u_trak(sl["trak"], ms, 1) + u_trak(zu["trak"], mz, 2) + video["ostalo"]; return struct.pack(">I4s", len(t) + 8, b"moov") + t
    prazno = moov([0] * len(sl["kom"]), [0] * len(zu["kom"])); p = len(video["ftyp"]) + len(prazno) + 8; m = ([0] * len(sl["kom"]), [0] * len(zu["kom"])); dio = []
    for _, koji, i in red:
        _, o, n = (sl, zu)[koji]["kom"][i]; m[koji][i] = p; dio.append((video, zv)[koji]["b"][o:o + n]); p += n
    podaci = b"".join(dio); pr = izlaz + ".tmp"
    with open(pr, "wb") as f: f.write(video["ftyp"] + moov(*m) + struct.pack(">I4s", len(podaci) + 8, b"mdat") + podaci)
    provjeri(pr, video, zv); os.replace(pr, izlaz)                        # na pravo mjesto dolazi tek provjerena datoteka


def provjeri(put, video, zv):
    """nova datoteka mora imati iste sličice i isti zvuk, bajt po bajt"""
    n = procitaj(put); sadrzaj = lambda d, s: b"".join(d["b"][o:o + v] for _, o, v in s["kom"])
    if len(n["slika"]) != 1 or len(n["zvuk"]) != 1 or sadrzaj(n, n["slika"][0]) != sadrzaj(video, video["slika"][0]) or sadrzaj(n, n["zvuk"][0]) != sadrzaj(zv, zv["zvuk"][0]):
        os.remove(put); raise ValueError("provjera gotove datoteke nije prošla")


# ---------------- posao ----------------
def main():
    a = sys.argv[1:]; proba = a.pop(a.index("--u") + 1) if "--u" in a else None; sve = "--sve" in a; a = [x for x in a if x not in ("--sve", "--u")]
    if not a or not re.fullmatch(r"(?i)(ep?)?\d+", a[0]): sys.exit("Napiši broj oglasa, npr.:  python spoji_zvuk.py 24")
    nn = "%02d" % int(re.sub(r"\D", "", a[0])); mapa = "E%s-Oglas-%s" % (nn, nn); ime = "EP%s-Oglas_%%s_1080" % nn
    izv, cilj = os.path.join(IZVORI, mapa), proba or os.path.join(CILJ, mapa); uzor = os.path.join(CILJ, mapa, ime % "hr" + "_zvuk.mp4")
    if not os.path.exists(uzor): sys.exit("Nema hrvatskog oglasa sa zvukom: %s\nNajprije treba složiti zvuk za hrvatski." % uzor)
    zv = procitaj(uzor)
    if not zv["zvuk"]: sys.exit("U hrvatskom videu nema zvuka: " + uzor)
    lijevo, desno = (ime % "\0").split("\0"); svi = sorted(os.path.basename(f)[len(lijevo):-len(desno + ".mp4")] for f in glob.glob(os.path.join(izv, ime % "*" + ".mp4")))
    svi = [j for j in svi if j != "hr"]; trazeni = [j for j in a[1:] if j != "hr"]; krivi = [j for j in trazeni if j not in svi]
    if krivi: sys.exit("Nema videa za: %s\nPostoje: %s" % (" ".join(krivi), " ".join(svi)))
    put = lambda j: os.path.join(cilj, ime % j + "_zvuk.mp4"); posao = trazeni if a[1:] else [j for j in svi if sve or not os.path.exists(put(j))]
    os.makedirs(cilj, exist_ok=True); lose = []; t0 = time.time(); hr = zv["slika"][0]
    print("Oglas EP%s: spajam %d od %d jezika (hrvatski je uzor i ne dira se)" % (nn, len(posao), len(svi)), flush=True)
    for i, j in enumerate(posao, 1):
        try:
            v = procitaj(os.path.join(izv, ime % j + ".mp4")); s = v["slika"][0]
            if s["n"] != hr["n"] or abs(s["sek"] - hr["sek"]) > 0.001: raise ValueError("ima %d sličica i %.3f s, a hrvatski %d i %.3f s" % (s["n"], s["sek"], hr["n"], hr["sek"]))
            if v["takt"] != zv["takt"]: raise ValueError("drukčije mjeri vrijeme nego hrvatski")
            spoji(v, zv, put(j)); print("[%2d/%d] %-6s gotovo" % (i, len(posao), j), flush=True)
        except Exception as e: lose.append(j); print("[%2d/%d] %-6s PRESKOČENO: %s" % (i, len(posao), j, e), flush=True)
    print("\nGotovo za %.0f s. Sa zvukom je %d od %d jezika: %s" % (time.time() - t0, sum(os.path.exists(put(j)) for j in svi) + (proba is None), len(svi) + 1, cilj))
    if lose: sys.exit("Nije uspjelo: " + " ".join(lose))


if __name__ == "__main__":
    try: main()
    except KeyboardInterrupt: print("\nPrekinuto. Ponovno pokretanje nastavlja gdje je stalo.")
