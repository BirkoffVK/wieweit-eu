# Definicije preglednih scena (učitava pregled_animacija.py). Jedna funkcija po šifri; c = kontekst scene (C).
# Svaka funkcija složi likove, rekvizite i animaciju; petlju i spremanje radi C.spremi().

# ---------------- pomoćno ----------------
def stol_i_stolica(c, k=None, noge="auto", ruke=0.3):
    stol = c.kit("UL", "UL_StolCetvrtasti", (0, -0.62, 0))
    st = c.kit("UL", "UL_Stolica", (0, 0.0, 0), rz=0)
    k = k or c.lik(100, (0, 0.35))
    AN.A04b_odmakni_od_stola(k, st, stol, noge=noge); AN._ruke_uz_tijelo(k, naprijed=ruke)
    return stol, st, k


def na_klupi(c, k=None, mjesto=1, noge="auto"):
    kl = c.kit("KO", "KO_Klupa", (0, 0, 0))
    k = k or c.lik(100, (0, 0.6))
    AN.A04_sjedni(k, kl, mjesto, noge=noge); AN._ruke_uz_tijelo(k, naprijed=0.25)
    return kl, k


def s_mobitelom(c, k=None, uredjaj="EK_Telefon"):
    c.uredjaj(uredjaj); k = k or c.L
    AN.A06_drzi_mobitel(k, uredjaj=None if uredjaj == "EK_Telefon" else uredjaj)
    return k


def dvoje(c, b2=127, razmak=1.1):
    """dva lika licem u lice (100 lijevo gleda +x, drugi desno gleda -x), oči jedan na drugoga; kamera sprijeda"""
    k1 = c.lik(100, (-razmak / 2, 0), kut=90); k2 = c.lik(b2, (razmak / 2, 0), kut=-90)
    c.gleda[k1.name] = k2; c.gleda[k2.name] = k1
    return k1, k2


# ======================= Paket A (A01-A19) i B (A20-A37) =======================
@anim("A01")
def _(c):
    c.lik(); AN.A01_disi(c.L, 1, 8.0, seed=1)


@anim("A02")
def _(c):
    k = c.lik(100, (-1.2, 0), kut=90)
    p0, p1 = V(-1.2, 0, 0), V(1.2, 0, 0)
    f = AN.A02_hoda(k, [p0, p1], 1); f = AN.A20_okreni_se(k, p0, f + 1, trajanje=0.6)
    f = AN.A02_hoda(k, [p1, p0], f + 1); f = AN.A20_okreni_se(k, p1, f + 1, trajanje=0.6)
    c.kamera(cilj=V(0, 0, 0.55), dist=4.6)


@anim("A03")
def _(c):
    c.lik(); f = AN.A03_ceka(c.L, 6, trajanje=2.4); AN.A01_disi(c.L, 1, (f + 30) / 24.0, seed=3)


@anim("A04")
def _(c):
    kl, k = na_klupi(c); AN.A01_disi(k, 1, 6.0, seed=4)


@anim("A05a")
def _(c):
    kl = c.kit("KO", "KO_Klupa", (0, 0, 0)); k = c.lik(100, (0, -0.6))
    AN.stani_pred(k, kl, 1); f = AN.A05a_sjeda(k, kl, 1, 6, trajanje=1.2)
    f = AN.A05b_ustaje(k, f + 30, trajanje=1.2)


@anim("A05b")
def _(c):
    kl, k = na_klupi(c)
    f = AN.A05b_ustaje(k, 6, trajanje=1.2); f = AN.A05a_sjeda(k, kl, 1, f + 30, trajanje=1.2)


@anim("A06")
def _(c):
    c.lik(); s_mobitelom(c); AN.A01_disi(c.L, 1, 5.0, seed=6)


@anim("A07")
def _(c):
    c.lik(); s_mobitelom(c); AN.A01_disi(c.L, 1, 5.0, seed=7); AN.A07_tipkaj(c.L, 6, trajanje=4.0, drzi="2")


@anim("A08a")
def _(c):
    c.lik(); c.uredjaj(); f = AN.A08a_vadi_mobitel(c.L, 6); f = AN.A08b_spremi_mobitel(c.L, f + 30)


@anim("A08b")
def _(c):
    c.lik(); s_mobitelom(c); f = AN.A08b_spremi_mobitel(c.L, 6); f = AN.A08a_vadi_mobitel(c.L, f + 30)


@anim("A09")
def _(c):
    k1, k2 = dvoje(c); c.uredjaj(); AN.A06_drzi_mobitel(k1)
    AN.A01_disi(k1, 1, 4.5, seed=9); AN.A01_disi(k2, 1, 4.5, seed=19)
    AN.A09_pokazi_mobitel(k1, k2, 12, 2.2)


@anim("A10")
def _(c):
    k1, k2 = dvoje(c, razmak=1.0); c.uredjaj(); AN.A06_drzi_mobitel(k1)
    AN.A01_disi(k1, 1, 4.5, seed=10); AN.A01_disi(k2, 1, 4.5, seed=20)
    f, ekran = AN.A09_pokazi_mobitel(k1, k2, 10, 2.4); AN.A10_gledaj_tudji(k2, ekran, 18, 1.6, susjedi=[k1])


@anim("A11")
def _(c):
    c.lik(); s_mobitelom(c); AN.A01_disi(c.L, 1, 4.0, seed=11); AN.A11_razmisli(c.L, 10, 2.2)


@anim("A12")
def _(c):
    c.lik(); s_mobitelom(c); AN.A01_disi(c.L, 1, 3.5, seed=12); AN.A12_veselje(c.L, 10, 1.2)


@anim("A13")
def _(c):
    c.lik(); s_mobitelom(c); AN.A01_disi(c.L, 1, 3.5, seed=13); AN.A13_razocaranje(c.L, 10, 1.6)


@anim("A14")
def _(c):
    c.lik(); s_mobitelom(c); AN.A01_disi(c.L, 1, 3.5, seed=14); AN.A14_pobjeda(c.L, 10, 1.6)


@anim("A15")
def _(c):
    stol, st, k = stol_i_stolica(c)
    with bpy.data.libraries.load(D + "kitovi/UL_Kit.blend", link=True, relative=True) as (a, b): b.collections = ["UL_Tanjuric", "UL_SalicaBez"]
    sal = c.kit("UL", "UL_Salica", (0, -0.5, 0.75)); AN.salica_pred(k, sal, "R", stol=stol)
    AN.A01_disi(k, 1, 4.5, seed=15); AN.A15_pije_kavu(k, sal, 12, 2.5, ruka="R")
    c.kamera(dist=3.0)


@anim("A16")
def _(c):
    stup = c.kit("BU", "BU_Stup", (-0.35, 0, 0)); k = c.lik(100, (0, 0))
    AN.A16_drzi_stup(k, stup, ruka="R", smjer=0.0); AN.A01_disi(k, 1, 6.0, seed=16, treptanje=True, njihanje=1.0)


@anim("A17", "A17b")
def _(c):
    stol = c.kit("UR", "UR_RadniStol", (0, -0.4, 0)); rac = c.kit("UR", "UR_Racunalo", (0, -0.35, 0.52))
    st = c.kit("UR", "UR_Stolica", (0, 0.3, 0), rz=180); k = c.lik(100, (0, 0.5))
    AN.A17b_za_racunalo(k, rac, st); AN.A01_disi(k, 1, 5.0, seed=17); AN.A17_tipkaj_racunalo(k, 1, 5.0)
    c.kamera(dist=3.0, kut=40)


@anim("A18")
def _(c):
    c.lik(); AN.A01_disi(c.L, 1, 3.5, seed=18); AN.A18_mase(c.L, 10, 1.4)


@anim("A19")
def _(c):
    c.lik(); AN.A01_disi(c.L, 1, 7.0, seed=19); AN.A19_pogledaj_okolo(c.L, 6, 6.0, seed=2)


@anim("A20")
def _(c):
    k = c.lik(); cilj = c.kugla("PA_Cilj", 0.06, (1.2, -0.3, 0.9), (0.9, 0.4, 0.2))
    f = AN.A20_okreni_se(k, cilj.location, 8, trajanje=0.6); f = AN.A20_okreni_se(k, V(0, -2, 0), f + 24, trajanje=0.6)


@anim("A21")
def _(c):
    k = c.lik(100, (-1.4, 0), kut=90); p0, p1 = V(-1.4, 0, 0), V(1.4, 0, 0)
    f = AN.A02_hoda(k, [p0, p1], 1, brzina=1.6); f = AN.A20_okreni_se(k, p0, f + 1, trajanje=0.4)
    f = AN.A02_hoda(k, [p1, p0], f + 1, brzina=1.6); f = AN.A20_okreni_se(k, p1, f + 1, trajanje=0.4)
    c.kamera(cilj=V(0, 0, 0.55), dist=4.8)


@anim("A22")
def _(c):
    kl, k = na_klupi(c); c.kutija("PA_Prozor", (1.2, 0.04, 0.7), (0.9, -0.2, 1.0), (0.6, 0.75, 0.85))
    AN.A22_gleda_kroz_prozor(k, 6, 4.0, tocka=V(2.5, -0.5, 1.0), seed=2, vrati=True)


@anim("A23")
def _(c):
    kl, k = na_klupi(c)
    f = AN.A05b_ustaje(k, 6, trajanje=1.2); p0 = k.matrix_world.translation.copy(); p1 = p0 + V(0, -1.4, 0)
    f = AN.A02_hoda(k, [p0, p1], f + 1); f = AN.A20_okreni_se(k, p0, f + 1, trajanje=0.6)
    f = AN.A02_hoda(k, [p1, p0], f + 1); f = AN.A20_okreni_se(k, p0 + V(0, -1, 0), f + 1, trajanje=0.6)
    f = AN.A05a_sjeda(k, kl, 1, f + 1, trajanje=1.2)
    c.kamera(dist=4.4, kut=60)


def stepenice(c, n=4, h=0.12, d=0.3, x0=0.0):
    for i in range(n):
        c.kutija("PA_Stepenica_%d" % i, (0.9, d * (n - i), h * (i + 1) - 0.002), (x0, -(i * d) - d * (n - i) / 2 + 0.0, (h * (i + 1)) / 2 + 0.001), (0.75, 0.7, 0.65))
    AN._osvjezi()


def stepenice_petlja(c):
    """gore pa dolje (petlja); vrati kadar početka silaska"""
    stepenice(c); AN._osvjezi(); k = c.lik(100, (0, 0.9), kut=0)
    t = lambda x, y: V(x, y, AN.tlo(x, y))
    f = AN.A02_hoda(k, [t(0, 0.9), t(0, -1.05)], 1, po_tlu=True); f = AN.A20_okreni_se(k, t(0, 0.9), f + 1, trajanje=1.0)
    fs = f + 1; f = AN.A02_hoda(k, [t(0, -1.05), t(0, 0.9)], fs, po_tlu=True); f = AN.A20_okreni_se(k, t(0, -1.05), f + 1, trajanje=1.0)
    c.kamera(cilj=V(0, -0.1, 0.7), dist=4.4, kut=40)
    return fs


@anim("A24")
def _(c): stepenice_petlja(c)


@anim("A25")
def _(c): c.pomak = max(1, stepenice_petlja(c) - 8)


@anim("A26")
def _(c):
    stol, st, k = stol_i_stolica(c); s_mobitelom(c, k)
    f = AN.A26_odlozi_mobitel(k, stol, 8, ruka="R"); f = AN.A27_uzmi_mobitel(k, f + 30, ruka="R"); c.kamera(dist=3.0)


@anim("A27")
def _(c):
    stol, st, k = stol_i_stolica(c); s_mobitelom(c, k)
    f = AN.A26_odlozi_mobitel(k, stol, 1, trajanje=0.04, ruka="R"); f = AN.A27_uzmi_mobitel(k, f + 12, ruka="R")
    f = AN.A26_odlozi_mobitel(k, stol, f + 24, ruka="R"); c.kamera(dist=3.0)


@anim("A28")
def _(c):
    kl, k = na_klupi(c); s_mobitelom(c, k, "EK_Tablet_Lezi"); AN.A01_disi(k, 1, 5.0, seed=28); AN.A07_tipkaj(k, 8, 3.5, drzi="L")


def knjiga(c, k, f0, f1):
    """knjiga u objema rukama ispred prsa (dvije korice), drži se od f0 do f1"""
    P = c.P(k, f0, (f1 - f0) / 24.0, lice=False)
    pr = 0.0
    for t in (0.0, 0.15, 0.85, 1.0):
        P.sake(t, (-0.05, -0.32, 0.2), (0.05, -0.32, 0.2))
    return P


@anim("A29")
def _(c):
    kl, k = na_klupi(c); P = c.P(k, 6, 5.0)
    for t in (0.12, 0.88): P.sake(t, (-0.12, -0.38, 0.28), (0.12, -0.38, 0.28)); P.glava(t, kim=18)
    P.pogled(0.12, 0, -0.6); P.pogled(0.5, 0.3, -0.6); P.pogled(0.88, 0, -0.6); P.lice(0.2, "zadovoljan")
    kn = c.kutija("PA_Knjiga", (0.2, 0.03, 0.26), (0, 0, 0), (0.6, 0.15, 0.15))
    AN.A182b_u_saci(k, kn, 1, P.k1, ruka="R")


@anim("A30")
def _(c):
    kl, k = na_klupi(c); P = c.P(k, 6, 4.0)
    for t in (0.1, 0.9): P.sake(t, (-0.12, -0.38, 0.28), (0.12, -0.38, 0.28)); P.glava(t, kim=18)
    for t, x in ((0.3, 0.12), (0.4, 0.0), (0.5, -0.12), (0.62, -0.12), (0.72, 0.0), (0.82, 0.12)): P.saka(t, "R", (x, -0.42, 0.32))
    P.pogled(0.1, 0, -0.6); P.pogled(0.9, 0, -0.6)
    kn = c.kutija("PA_Knjiga_L", (0.26, 0.2, 0.02), (0, 0, 0), (0.6, 0.15, 0.15)); AN.A182b_u_saci(k, kn, 1, P.k1, ruka="L")
    st = c.kutija("PA_Stranica", (0.12, 0.19, 0.004), (0, 0, 0), (1, 1, 0.97), ishodiste=(-0.5, 0, 0)); st.parent = kn; st.location = V(0, 0, 0.013)
    for t, r in ((0.0, 0), (0.3, 0), (0.4, 90), (0.5, 178), (0.62, 178), (0.72, 90), (0.82, 0)):
        st.rotation_euler.y = rad(-r); st.keyframe_insert("rotation_euler", frame=P.f(t) if t else 1)


@anim("A31")
def _(c):
    k = c.lik(100, (-1.4, 0), kut=90); kof = c.kit("AE", "AE_KoferKotaci", (-1.6, 0.2, 0))
    p0, p1 = V(-1.4, 0, 0), V(1.4, 0, 0)
    f = AN.A02_hoda(k, [p0, p1], 1, zauzeta="L"); f = AN.A20_okreni_se(k, p0, f + 1, trajanje=1.0)
    f = AN.A02_hoda(k, [p1, p0], f + 1, zauzeta="L"); f = AN.A20_okreni_se(k, p1, f + 1, trajanje=1.0)
    AN.A31_vuci_kofer(k, kof, 1, f, ruka="L", povecanje=0.8)
    c.kamera(cilj=V(0, 0, 0.5), dist=5.6)


@anim("A32")
def _(c):
    k = c.lik(100, (-1.4, 0), kut=90); p0, p1 = V(-1.4, 0, 0), V(1.4, 0, 0)
    f = AN.A02_hoda(k, [p0, p1], 1, zauzeta="R"); f = AN.A20_okreni_se(k, p0, f + 1, trajanje=0.6)
    f = AN.A02_hoda(k, [p1, p0], f + 1, zauzeta="R"); f = AN.A20_okreni_se(k, p1, f + 1, trajanje=0.6)
    tor = c.kutija("PA_Torba", (0.28, 0.1, 0.22), (0, 0, 0), (0.35, 0.22, 0.12)); AN.A182b_u_saci(k, tor, 1, f, ruka="R", smjer=V(0, 0, -1))
    c.kamera(cilj=V(0, 0, 0.5), dist=4.8)


def vrata(c, x=0.0, y=-0.55):
    ok = c.kutija("PA_Dovratnik", (1.1, 0.1, 2.1), (x, y, 1.05), (0.85, 0.82, 0.78))
    ok.scale = (1, 1, 1)
    kr = c.kutija("PA_VrataKrilo", (0.8, 0.04, 1.9), (0, 0, 0), (0.55, 0.35, 0.2), ishodiste=(-0.5, 0, -0.5))
    kr.location = V(x - 0.4, y - 0.07, 0.003)
    kv = c.kugla("PA_Kvaka", 0.035, (0.7, -0.05, 0.95), (0.8, 0.75, 0.3)); kv.parent = kr
    c.scn.collection.objects.unlink(ok); bpy.data.objects.remove(ok)
    for xx in (x - 0.47, x + 0.47): c.kutija("PA_Stijena_%.2f" % xx, (0.06, 0.12, 2.0), (xx, y, 1.0), (0.85, 0.82, 0.78))
    return kr, kv


@anim("A33", "A34")
def _(c):
    kr, kv = vrata(c); k = c.lik(100, (0.2, 0.05))
    P = c.P(k, 8, 3.0)
    kvs = lambda: kv.matrix_world.translation.copy()
    for t in (0.2,): P.saka(t, "R", svijet=kvs()); P.pogled_u(t, kvs())
    P.tijelo(0.3, naprijed=6); P.saka(0.3, "R", svijet=kvs())
    otv = c.sifra == "A33"
    kr.rotation_euler.z = 0 if otv else rad(-70); kr.keyframe_insert("rotation_euler", frame=1); kr.keyframe_insert("rotation_euler", frame=P.f(0.3))
    kr.rotation_euler.z = rad(-70) if otv else 0; kr.keyframe_insert("rotation_euler", frame=P.f(0.6))
    c.scn.frame_set(P.f(0.6)); P.saka(0.6, "R", svijet=kvs()); P.tijelo(0.6, naprijed=10, dy=-0.15)
    kr.keyframe_insert("rotation_euler", frame=P.f(0.85))
    kr.rotation_euler.z = 0 if otv else rad(-70); kr.keyframe_insert("rotation_euler", frame=P.f(0.99))
    c.kamera(dist=3.8, kut=80)


@anim("A35")
def _(c):
    k = c.lik(); cilj = c.kugla("PA_Cilj", 0.08, (-1.9, -1.9, 1.3), (0.9, 0.4, 0.2))
    P = c.P(k, 8, 2.4)
    for t in (0.3, 0.75):
        P.saka(t, "R", (-0.55, -0.6, 0.55)); P.glava(t, okret=-25); P.tijelo(t, okret=-10, ruke=False); P.pogled_u(t, cilj.location)
    P.lice(0.3, "veseo")
    c.kamera(cilj=V(-0.8, -0.8, 0.8), dist=4.8, kut=10)


@anim("A36")
def _(c):
    c.lik(); AN.A01_disi(c.L, 1, 3.0, seed=36); AN.A36_slegne_ramenima(c.L, 10, 1.1)


@anim("A37")
def _(c):
    k = c.lik(100, (-1.4, 0), kut=90); p0, p1 = V(-1.4, 0, 0), V(0.6, 0, 0)
    f = AN.A02_hoda(k, [p0, p1], 1); f = AN.A37_zaustavi_se(k, f); f = AN.A20_okreni_se(k, p0, f + 18, trajanje=0.6)
    f = AN.A02_hoda(k, [p1, p0], f + 1); f = AN.A20_okreni_se(k, p1, f + 1, trajanje=0.6)
    c.kamera(cilj=V(-0.4, 0, 0.55), dist=4.4)


# ======================= naknadno izrađene (A174-A184) =======================
@anim("A174")
def _(c):
    k = c.lik(); kg = c.kugla("PA_Cilj", 0.06, (0.9, -1.0, 1.4), (0.9, 0.4, 0.2))
    predmet_kljucevi(kg, [(1, (0.9, -1.0, 1.4), None), (48, (-0.9, -1.0, 0.4), None), (96, (0.9, -1.0, 1.4), None)])
    AN.A01_disi(k, 1, 4.0, seed=174); AN._ocisti(c.rig(), ("glava",), 0, 200)
    for f in range(1, 97, 6):
        c.scn.frame_set(f); AN.A174_gledaj(k, kg.location.copy(), glava=0.8, kadar=f); c.rig().pose.bones["glava"].keyframe_insert("rotation_euler", frame=f)
        lik3_lice.pogled_u(c.rig(), kg.location.copy(), kadar=f)


@anim("A175")
def _(c):
    k = c.lik(107); AN.A01_disi(k, 1, 3.5, seed=175); lik3_lice.mrdni_usima(c.rig(), 12); lik3_lice.mrdni_usima(c.rig(), 50)
    c.kamera(cilj=c.oci() - V(0, 0, 0.1), dist=1.6, lens=50, kz=c.oci().z)


@anim("A176")
def _(c):
    k = c.lik(); P = c.P(k, 8, 3.2)
    P.tijelo(0.12, naprijed=-8, dz=-0.02); P.sake(0.12, (0.3, 0.1, 0.4), (-0.3, 0.1, 0.4)); P.lice(0.1, "iznenadjen")
    P.tijelo(0.3, dz=-0.72, naprijed=-60, dy=0.35); P.sake(0.3, (0.5, 0.0, 0.2), (-0.5, 0.0, 0.2))
    P.stopalo(0.3, "L", (0.05, -0.35, 0.0)); P.stopalo(0.3, "R", (-0.05, -0.4, 0.0))
    P.tijelo(0.6, dz=-0.72, naprijed=-60, dy=0.35); P.lice(0.5, "tuzan")
    P.tijelo(0.82, dz=-0.3, naprijed=30); P.stopalo(0.82, "L", (0, 0, 0)); P.stopalo(0.82, "R", (0, 0, 0))


@anim("A177")
def _(c):
    k = c.lik(100, (0, 0.6)); kut = c.kutija("PA_Kutija", (0.6, 0.6, 0.6), (0, 0.0, 0.301), (0.6, 0.45, 0.3))
    P = c.P(k, 8, 6.0)
    koraci(P, V(0, -1, 0), 0.15, 3, 0.15, 0.45, trup=False); koraci(P, V(0, 1, 0), 0.15, 3, 0.6, 0.9, trup=False, od=(0, -0.45, 0))
    for t in (0.12, 0.3, 0.45, 0.6, 0.75, 0.92): P.tijelo(t, naprijed=24, dz=-0.07, ruke=False)
    P.lice(0.3, "ljut"); P.lice(0.75, "ljut"); P.pogled_u(0.3, kut.location + V(0, -0.3, 0.3))
    rig = AN.rig_od(k); y0 = kut.location.y
    for f in range(P.f(0.12), P.f(0.92) + 1):
        c.scn.frame_set(f); AN._osvjezi(); d = k.matrix_world.translation.y - 0.6
        kut.location = V(0, y0 + d, 0.301); kut.keyframe_insert("location", frame=f)
        for x, dx in (("L", 0.15), ("R", -0.15)): AN._saka_na(rig, x, rig.matrix_world.inverted() @ V(dx, y0 + d + 0.31, 0.45), f)
    c.kamera(dist=3.8, kut=60)


@anim("A178")
def _(c):
    k = c.lik(); cilj = c.kugla("PA_Cilj", 0.06, (1.5, -1.3, 0.8), (0.9, 0.4, 0.2))
    AN.A01_disi(k, 1, 3.0, seed=178); AN.A178_odmjeri(k, cilj.location, 10, trajanje=0.9, namig=True); c.kamera(cilj=V(0.7, -0.6, 0.8), dist=4.2, kut=-10)


@anim("A179")
def _(c):
    stol, st, k = stol_i_stolica(c); c.uredjaj("EK_Telefon")
    x0, x1, y0, y1, vrh = AN._ploca_stola(stol)
    tel = c.kit("EK", "EK_Telefon", ((x0 + x1) / 2 - 0.05, y0 + 0.08, vrh + 0.001)); tel.scale = (1.6, 1.6, 1.6)
    AN.A01_disi(k, 1, 4.0, seed=179); AN.A179_posegni(k, tel.location, 10, ploca=vrh)
    c.kamera(dist=3.0, kut=70)


@anim("A180")
def _(c):
    stup = c.kit("BU", "BU_Stup", (-0.35, 0, 0)); k = c.lik(100, (0, 0))
    AN.A16_drzi_stup(k, stup, ruka="R", smjer=0.0); AN.A01_disi(k, 1, 1.0, seed=180, njihanje=1.0)
    f = AN.A180_pusti_stup(k, 24, kut=8.0); AN.A01_disi(k, f, 1.5, seed=181, njihanje=1.0)


@anim("A181")
def _(c):
    fo = c.kit("DB", "DB_Fotelja", (0, 0, 0)); k = c.lik(100, (0, -0.6))
    AN.A04_sjedni(k, fo, 1); AN._ruke_uz_tijelo(k, naprijed=0.25)
    c.kutija("PA_Prepreka", (0.3, 0.3, 1.25), (0.0, -1.3, 0.626), (0.5, 0.55, 0.6))
    ek = c.kutija("PA_Ekran", (0.9, 0.05, 0.55), (0.0, -2.6, 1.0), (0.15, 0.15, 0.18))
    f = AN.A181_nagni_se_u_stranu(k, 12, strana="L", cilj=ek.location, kut=22.0)
    c.kamera(cilj=V(0, -1.4, 0.8), dist=4.2, kut=75)


@anim("A182", "A182b")
def _(c):
    k = c.lik(); kos = c.valjak("PA_Kos", 0.14, 0.32, (0.25, -1.6, 0.16), (0.4, 0.45, 0.5))
    kug = c.kugla("PA_Kuglica", 0.03, (0, 0, 0), (0.95, 0.95, 0.9))
    AN.A01_disi(k, 1, 4.0, seed=182)
    AN.A182_baci(k, kug, V(0.25, -1.6, 0.33), 10, ruka="R")
    c.kamera(dist=3.8, kut=60)


@anim("A183")
def _(c):
    V_ = 0.8 * MJ; Y0, D_ = -1.6, 3.2; SEG = 0.16
    segs = []
    for i in range(round(D_ / SEG)):
        segs.append(c.kutija("PA_Segment_%02d" % i, (0.8, SEG - 0.012, 0.006), (0, 0, 0.027), (0.2, 0.21, 0.24)))
    c.kutija("PA_Podloga", (0.82, D_ + 0.2, 0.02), (0, Y0 + D_ / 2, 0.012), (0.1, 0.1, 0.11))
    k = c.lik(100, (0, 0.2)); k.location.z = 0.034
    kraj = c.s(6.0)
    for f in range(1, kraj + 1):
        for i, o in enumerate(segs):
            o.location.y = Y0 + SEG / 2 + (i * SEG + V_ * (f - 1) / 24.0) % D_; o.keyframe_insert("location", index=1, frame=f)
    for o in segs:
        for fc in AN._fcurves(o):
            for kp in fc.keyframe_points: kp.interpolation = "LINEAR"
    y0_ = k.location.y; kr = AN.A183_hoda_na_traci(k, 1, 5.0, V_ - 0.274 * 24 / 132, (0, -1)); c.scn.frame_set(kr); dy = k.matrix_world.translation.y - y0_
    # traka za lika malo sporija (hod ima ubrzanje i kočenje) -> lik na kraju ondje gdje je počeo
    c.kamera(dist=3.4, kut=55)


@anim("A184", "A184b")
def _(c):
    k = c.lik(); rig = c.rig()
    kuk = (rig.matrix_world @ rig.pose.bones["natkoljenica_L"].head).z; rame = (rig.matrix_world @ rig.pose.bones["nadlaktica_L"].head).z
    H = c.oci().z; trbuh = rig.matrix_world @ V(0, k["m_sprijeda"] + rig.pose.bones["tijelo"].head.y, 0)
    sir, dub, vis, deb = 0.62 * H, 0.38 * H, 0.13 * H, 0.03 * H; yp = trbuh.y - 0.03; vp = kuk + 0.4 * (rame - kuk) - vis - deb
    c.kutija("PA_Postolje", (sir * 0.9, dub * 0.9, vp - 0.002), (0, yp - dub / 2, 0.002), (0.55, 0.45, 0.35), (0, 0, -0.5))
    c.kutija("PA_Kofer", (sir, dub, vis), (0, yp - dub / 2, vp + 0.004), (0.62, 0.18, 0.16), (0, 0, -0.5))
    pok = c.kutija("PA_Poklopac", (sir, dub, deb), (0, yp - dub, vp + 0.004 + vis + 0.003), (0.62, 0.18, 0.16), (0, -0.5, -0.5))
    pok.rotation_euler.x = rad(50); pok.keyframe_insert("rotation_euler", frame=1)
    f = AN.A184_pritisni_poklopac(k, pok, 10); f = AN.A184b_odskoci_poklopac(k, pok, f + 12)
    c.kamera(dist=2.8, kut=40)


# ======================= pomoćno za nove animacije =======================
def koraci(P, smjer, dul, n, t0, t1, vis=0.05, trup=True, od=(0, 0, 0)):
    """n koraka u smjeru (svijet) duljine dul; stopala ne klize (stopalo na tlu stoji u svijetu). Zadnji korak
    privuče drugo stopalo. Korijen ide sredinom stopala."""
    smjer = Vector(smjer).normalized()
    od = Vector(od); w = {x: P.stopalo_svijet0(x) + od for x in "LR"}; poz = {"L": 0.0, "R": 0.0}
    koraci_ = []
    for i in range(n):
        x = "R" if i % 2 == 0 else "L"; koraci_.append((x, (i + 1) * dul))
    koraci_.append(("L" if koraci_[-1][0] == "R" else "R", n * dul))
    m = len(koraci_); T = [t0 + (t1 - t0) * i / m for i in range(m + 1)]
    # korijen: sredina stopala nakon svakog koraka
    stanja = []
    for i, (x, d) in enumerate(koraci_):
        stanja.append(dict(poz)); poz[x] = d
    stanja.append(dict(poz))
    for i in range(m + 1):
        sr = (stanja[i]["L"] + stanja[i]["R"]) / 2
        P.korijen(T[i], tuple(od + smjer * sr))
        if trup and 0 < i < m + 1: P.tijelo(T[i], dz=-0.015)
    for i, (x, d) in enumerate(koraci_):
        a, b = T[i], T[i + 1]; o = "L" if x == "R" else "R"
        staro = stanja[i][x]; novo = d
        P.stopalo_svijet(a, x, w[x] + smjer * staro); P.stopalo_svijet(a, o, w[o] + smjer * stanja[i][o])
        mid = w[x] + smjer * (staro + novo) / 2 + V(0, 0, vis)
        P.stopalo_svijet((a + b) / 2, x, mid); P.stopalo_svijet((a + b) / 2, o, w[o] + smjer * stanja[i][o])
        P.stopalo_svijet(b, x, w[x] + smjer * novo); P.stopalo_svijet(b, o, w[o] + smjer * stanja[i][o])


def govor(rig, f0, f1, takt=5, seed=0):
    r = random.Random(seed); f = f0
    while f < f1:
        lik3_lice.usta(rig, r.choice(("otvorena", "o", "mala")), r.uniform(0.6, 1.0), kadar=f); f += takt + r.randint(0, 3)
        lik3_lice.usta(rig, "mala", 0.5, kadar=f); f += takt
    lik3_lice.usta(rig, "osmijeh", 1.0, kadar=f1)


def drzi_ispred(c, k, f0, f1, offL, offR):
    """šake drže predmet ispred trupa (i dok lik hoda): ključ na svakom 2. kadru"""
    rig = AN.rig_od(k); pbs = rig.pose.bones; b = rig.data.bones; a = k["ruka"]
    Mr = b["tijelo"].matrix_local
    for f in list(range(f0, f1 + 1, 2)) + [f1]:
        c.scn.frame_set(f); AN._osvjezi(); M = pbs["tijelo"].matrix @ Mr.inverted()
        for x, off in (("L", offL), ("R", offR)):
            AN._saka_na(rig, x, M @ (b["IK_saka_" + x].head_local + Vector(off) * a), f)


def predmet_u_rukama(c, k, o, f0, f1, dz=0.0):
    """predmet o između šaka od f0 do f1 (ključ na svakom kadru)"""
    rig = AN.rig_od(k)
    for f in range(f0, f1 + 1):
        c.scn.frame_set(f); AN._osvjezi()
        p = (rig.matrix_world @ rig.pose.bones["IK_saka_L"].head + rig.matrix_world @ rig.pose.bones["IK_saka_R"].head) / 2
        o.location = p + V(0, 0, dz); o.keyframe_insert("location", frame=f)


def lik_izraz(rig, f, ime): lik3_lice.izraz(rig, ime, kadar=f)


# ======================= Paket C - kretanje i položaji tijela =======================
@anim("A38")
def _(c):
    k = c.lik(100, (-1.6, 0), kut=90); p0, p1 = V(-1.6, 0, 0), V(0.8, 0, 0)
    f = AN.A02_hoda(k, [p0, p1], 1, brzina=2.2); f = AN.A37_zaustavi_se(k, f, trajanje=0.7, intenzitet=1.8)
    f = AN.A20_okreni_se(k, p0, f + 14, trajanje=0.6); f = AN.A02_hoda(k, [p1, p0], f + 1); f = AN.A20_okreni_se(k, p1, f + 1, trajanje=0.6)
    c.kamera(cilj=V(-0.3, 0, 0.55), dist=4.8)


@anim("A39")
def _(c):
    k = c.lik(); f = AN.A20_okreni_se(k, V(2, 0, 0), 10, trajanje=0.6); f = AN.A20_okreni_se(k, V(0, -2, 0), f + 24, trajanje=0.6)


@anim("A40")
def _(c):
    k = c.lik(); f = AN.A20_okreni_se(k, V(0.01, 2, 0), 10, trajanje=0.9); f = AN.A20_okreni_se(k, V(0, -2, 0), f + 24, trajanje=0.9)


@anim("A41")
def _(c):
    k = c.lik(); P = c.P(k, 6, 6.5)
    koraci(P, V(0, 1, 0), 0.26, 4, 0.04, 0.46)
    koraci(P, V(0, -1, 0), 0.26, 4, 0.54, 0.96, od=(0, 1.04, 0))
    P.tijelo(0.25, naprijed=6, dz=-0.015); P.glava(0.25, kim=6); P.lice(0.1, "iznenadjen"); P.lice(0.5, "neutralan")
    c.kamera(cilj=V(0, 0.5, 0.55), dist=4.2, kut=50)


@anim("A42")
def _(c):
    k = c.lik(); P = c.P(k, 6, 6.0)
    koraci(P, V(1, 0, 0), 0.22, 4, 0.04, 0.46)
    koraci(P, V(-1, 0, 0), 0.22, 4, 0.54, 0.96, od=(0.88, 0, 0))
    P.glava(0.25, okret=10); P.glava(0.75, okret=-10)
    c.kamera(cilj=V(0.45, 0, 0.55), dist=4.2, kut=20)


@anim("A43")
def _(c):
    k = c.lik(); kut = c.kutija("PA_Predmet", (0.12, 0.12, 0.12), (0.1, -0.45, 0.061), (0.9, 0.4, 0.2))
    P = c.P(k, 8, 3.0); P.pogled_u(0.2, kut.location)
    for t in (0.35, 0.65):
        P.tijelo(t, naprijed=55, dz=-0.18); P.saka(t, "R", svijet=kut.location + V(0, 0, 0.1)); P.glava(t, kim=20); P.pogled_u(t, kut.location)


@anim("A44")
def _(c):
    k = c.lik(); P = c.P(k, 8, 3.0)
    for t in (0.35, 0.7): P.tijelo(t, dz=-0.5, naprijed=18, dy=0.05); P.sake(t, (0.05, -0.35, 0.15), (-0.05, -0.35, 0.15))
    P.glava(0.35, kim=-10); P.glava(0.7, kim=-10)


@anim("A45", "A45b")
def _(c):
    k = c.lik(); f = AN.A45_skok_zamah(k, 8, trajanje=0.9)
    P = c.P(k, f, 0.6, lice=False)
    P.korijen(0.5, (0, -0.2, 0.32)); P.korijen(0.99, (0, -0.4, 0.0)); P.tijelo(0.5, dz=0.02, naprijed=-6)
    P.sake(0.5, (0.25, -0.2, 0.9), (-0.25, -0.2, 0.9))
    k.location = P.loc0 + V(0, -0.4, 0); k.keyframe_insert("location", frame=P.k1)
    f = AN.A45b_skok_doskok(k, P.k1, trajanje=1.0)
    P2 = c.P(k, f + 6, 1.6, lice=False)                  # natrag na početak koracima (petlja bez klizanja)
    koraci(P2, V(0, 1, 0), 0.2, 2, 0.1, 0.85); P2.korijen(1.0, (0, 0.4, 0))


@anim("A46")
def _(c):
    k = c.lik(100, (0, 0.7)); c.kutija("PA_Prepreka", (0.8, 0.12, 0.28), (0, 0, 0.141), (0.75, 0.55, 0.3))
    P = c.P(k, 8, 5.0)
    for (a, b, kut, y0, y1) in ((0.08, 0.36, 0, 0, -1.4), (0.52, 0.8, 180, -1.4, 0)):
        m = (a + b) / 2
        P.tijelo(a, dz=-0.18, naprijed=20); P.sake(a, (0.1, 0.3, 0.1), (-0.1, 0.3, 0.1)); P.korijen(a, (0, y0, 0), kut=kut)
        P.korijen(m, (0, (y0 + y1) / 2, 0.42), kut=kut); P.tijelo(m, dz=-0.05, naprijed=8); P.sake(m, (0.3, -0.2, 0.7), (-0.3, -0.2, 0.7))
        P.stopalo(m, "L", (0, -0.1, 0.25)); P.stopalo(m, "R", (0, 0.1, 0.2)); P.korijen(b, (0, y1, 0), kut=kut)
        P.stopalo(b, "L", (0, 0, 0)); P.stopalo(b, "R", (0, 0, 0)); P.tijelo(b, dz=-0.15, naprijed=12); P.sake(b, (0, 0, 0), (0, 0, 0))
    P.korijen(0.42, (0, -1.4, 0), kut=0); P.tijelo(0.42); P.korijen(0.5, (0, -1.4, 0), kut=180); P.lice(0.4, "veseo")
    P.korijen(0.86, (0, 0, 0), kut=180); P.tijelo(0.86); P.korijen(0.97, (0, 0, 0), kut=0)
    c.kamera(cilj=V(0, -0.35, 0.5), dist=4.4, kut=75)


@anim("A47")
def _(c):
    k = c.lik(); P = c.P(k, 8, 3.0)
    P.tijelo(0.2, naprijed=28, dy=-0.12); P.sake(0.2, (0.45, -0.2, 0.45), (-0.45, -0.25, 0.35)); P.lice(0.15, "iznenadjen")
    P.korijen(0.35, (0, -0.25, 0)); P.stopalo(0.3, "R", (0, -0.35, 0.12)); P.stopalo(0.4, "R", (0, -0.55, 0))
    P.tijelo(0.4, naprijed=18, dz=-0.08); P.tijelo(0.55, naprijed=-6); P.sake(0.55, (0.35, -0.1, 0.25), (-0.35, -0.1, 0.25))
    P.tijelo(0.7, naprijed=2); P.lice(0.7, "zadovoljan"); P.glava(0.7, kim=-6)
    P.korijen(0.85, (0, -0.25, 0)); P.stopalo(0.85, "R", (0, -0.55, 0)); P.korijen(0.99, (0, 0, 0)); P.stopalo(0.99, "R", (0, 0, 0))


@anim("A48")
def _(c):
    c.kutija("PA_Zid", (0.12, 2.5, 2.0), (-0.55, 0.3, 1.0), (0.85, 0.82, 0.78)); k = c.lik()
    P = c.P(k, 8, 4.0)
    for t in (0.3, 0.75): P.tijelo(t, strana=-14, dx=0.0, okret=8); P.saka(t, "L", svijet=V(-0.49, -0.05, 1.0)); P.saka(t, "R", (0.15, -0.05, 0.1))
    P.stopalo(0.3, "R", (0.12, -0.05, 0)); P.stopalo(0.75, "R", (0.12, -0.05, 0)); P.lice(0.35, "zadovoljan")


@anim("A49")
def _(c):
    k = c.lik(); P = c.P(k, 8, 4.0)
    for t in (0.25, 0.8): P.sake(t, (-0.22, -0.28, 0.42), (0.22, -0.3, 0.38)); P.glava(t, kim=-6, nagni=4)
    P.lice(0.3, "zadovoljan")


@anim("A50")
def _(c):
    kl, k = na_klupi(c); P = c.P(k, 8, 4.0)
    for t in (0.3, 0.75): P.stopalo(t, "L", (-0.14, -0.05, 0.28)); P.tijelo(t, naprijed=-4)
    P.lice(0.35, "zadovoljan")


@anim("A51")
def _(c):
    k = c.lik(); P = c.P(k, 8, 3.0)
    P.tijelo(0.35, naprijed=-12, dz=0.03); P.sake(0.35, (0.15, 0.05, 1.05), (-0.15, 0.05, 1.05)); P.glava(0.35, kim=-15)
    P.tijelo(0.55, naprijed=-14, dz=0.035, strana=6); P.sake(0.55, (0.2, 0.05, 1.05), (-0.1, 0.05, 1.08))
    P.lice(0.3, "pospan"); lik3_lice.usta(P.rig, "o", 1.0, kadar=P.f(0.4)); lik3_lice.treptaj(P.rig, 0.9, kadar=P.f(0.4))


@anim("A52")
def _(c):
    c.kutija("PA_Prostirka", (0.9, 1.8, 0.02), (0, 0.5, 0.01), (0.3, 0.5, 0.6)); k = c.lik()
    P = c.P(k, 8, 5.0)
    P.tijelo(0.15, dz=-0.45, naprijed=20); P.korijen(0.15, (0, 0, 0))
    P.korijen(0.35, (0, 0.55, 0.16), kut_x=-90); P.tijelo(0.35, naprijed=0); P.sake(0.35, (0.25, 0.0, -0.1), (-0.25, 0.0, -0.1))
    P.korijen(0.7, (0, 0.55, 0.16), kut_x=-90); P.lice(0.45, "pospan"); P.lice(0.7, "pospan")
    P.tijelo(0.85, dz=-0.45, naprijed=20); P.korijen(0.85, (0, 0, 0))
    c.kamera(cilj=V(0, 0.4, 0.4), dist=3.6, kut=70)


@anim("A53")
def _(c):
    c.kutija("PA_Prostirka", (0.9, 1.8, 0.02), (0, 0.5, 0.01), (0.3, 0.5, 0.6)); k = c.lik()
    k.location = V(0, 0.55, 0.16); k.rotation_euler.x = rad(-90); AN._osvjezi()
    P = c.P(k, 1, 5.0)
    P.korijen(0.2, (0, 0, 0)); P.lice(0.1, "pospan")
    P.korijen(0.45, (0, -0.55, -0.16), kut_x=90); P.tijelo(0.45, dz=-0.45, naprijed=20)
    P.korijen(0.6, (0, -0.55, -0.16), kut_x=90); P.tijelo(0.6, dz=0.0); P.lice(0.6, "veseo")
    P.korijen(0.75, (0, -0.55, -0.16), kut_x=90); P.tijelo(0.82, dz=-0.45, naprijed=20); P.korijen(0.82, (0, -0.55, -0.16), kut_x=90)
    c.kamera(cilj=V(0, 0.4, 0.4), dist=3.6, kut=70)


@anim("A173")
def _(c):
    k = c.lik(100, (-1.8, 0), kut=90); p0, p1 = V(-1.8, 0, 0), V(1.8, 0, 0)
    f = AN.A02_hoda(k, [p0, p1], 1, brzina=2.3, njihanje_ruku=1.8); f = AN.A20_okreni_se(k, p0, f + 1, trajanje=0.4)
    f = AN.A02_hoda(k, [p1, p0], f + 1, brzina=2.3, njihanje_ruku=1.8); f = AN.A20_okreni_se(k, p1, f + 1, trajanje=0.4)
    c.kamera(cilj=V(0, 0, 0.55), dist=5.2)


# ======================= Paket D - društvene interakcije =======================
def gesta_govora(P, t0, t1, ruka="R", seed=0, okret=0.0):
    r = random.Random(seed); sx = 1 if ruka == "L" else -1; t = t0
    while t < t1 - 0.05:
        P.saka(t, ruka, (sx * r.uniform(0.05, 0.2), -r.uniform(0.25, 0.45), r.uniform(0.25, 0.45)))
        P.glava(t, kim=r.uniform(-6, 6), okret=okret, nagni=r.uniform(-5, 5)); t += r.uniform(0.1, 0.16)


@anim("A54")
def _(c):
    k1, k2 = dvoje(c); P1 = c.P(k1, 6, 6.0); P2 = c.P(k2, 6, 6.0)
    gesta_govora(P1, 0.08, 0.45, "R", 1); govor(P1.rig, P1.f(0.08), P1.f(0.45), seed=1)
    gesta_govora(P2, 0.52, 0.92, "L", 2); govor(P2.rig, P2.f(0.52), P2.f(0.92), seed=2)
    P2.glava(0.25, kim=5); P2.glava(0.35, kim=-2); P1.glava(0.7, kim=5); P1.lice(0.6, "veseo"); P2.lice(0.3, "zadovoljan")


@anim("A55")
def _(c):
    kl = c.kit("KO", "KO_Klupa", (0, 0, 0)); k1 = c.lik(100, (-0.5, -0.6)); k2 = c.lik(127, (0.5, -0.6))
    AN.A04_sjedni(k1, kl, 1); AN.A04_sjedni(k2, kl, 2)
    for k in (k1, k2): AN._ruke_uz_tijelo(k, naprijed=0.25)
    c.gleda[k1.name] = k2; c.gleda[k2.name] = k1
    P1 = c.P(k1, 6, 6.0); P2 = c.P(k2, 6, 6.0)
    for P, a_, b_ in ((P1, k1, k2), (P2, k2, k1)):
        lijevo = (a_.matrix_world.to_3x3() @ V(1, 0, 0)).dot(b_.matrix_world.translation - a_.matrix_world.translation) > 0
        P.s_ = 1 if lijevo else -1
    gesta_govora(P1, 0.1, 0.45, "R", 3, okret=P1.s_ * 35); govor(P1.rig, P1.f(0.1), P1.f(0.45), seed=3)
    gesta_govora(P2, 0.52, 0.9, "L", 4, okret=P2.s_ * 35); govor(P2.rig, P2.f(0.52), P2.f(0.9), seed=4)
    for P in (P1, P2):
        for t in (0.05, 0.47, 0.5, 0.95): P.glava(t, okret=P.s_ * 35)
        P.tijelo(0.1, okret=P.s_ * 12); P.tijelo(0.9, okret=P.s_ * 12)
    for t in (0.5, 0.7, 0.9): P1.glava(t, okret=P1.s_ * 35, kim=5 if t == 0.7 else 0)
    for t in (0.1, 0.3, 0.45): P2.glava(t, okret=P2.s_ * 35, kim=5 if t == 0.3 else 0)


@anim("A56")
def _(c):
    k1, k2 = dvoje(c); P1 = c.P(k1, 6, 6.0); P2 = c.P(k2, 6, 6.0)
    gesta_govora(P2, 0.08, 0.9, "L", 5); govor(P2.rig, P2.f(0.08), P2.f(0.9), seed=5)
    for t, kim, n in ((0.2, 6, 6), (0.3, 0, 6), (0.5, 8, -5), (0.6, 0, -5), (0.8, 7, 4)): P1.glava(t, kim=kim, nagni=n)
    P1.lice(0.3, "zadovoljan"); P1.sake(0.2, (0.1, -0.15, 0.05), (-0.1, -0.15, 0.05)); P1.sake(0.85, (0.1, -0.15, 0.05), (-0.1, -0.15, 0.05))


@anim("A57")
def _(c):
    k = c.lik(); AN.A01_disi(k, 1, 3.0, seed=57); AN.A57_kimni(k, 12, trajanje=0.4, puta=3)


@anim("A58")
def _(c):
    k = c.lik(); P = c.P(k, 8, 2.0)
    for t, o in ((0.15, 22), (0.3, -22), (0.45, 20), (0.6, -18), (0.75, 10)): P.glava(t, okret=o, kim=4)
    P.lice(0.15, "neutralan"); P.lice(0.75, "neutralan")


def sredina(c, k1, k2, dz): return (k1.matrix_world.translation + k2.matrix_world.translation) / 2 + V(0, -0.05, dz)


@anim("A59")
def _(c):
    k1, k2 = dvoje(c, razmak=0.8); m = sredina(c, k1, k2, 0.55)
    P1 = c.P(k1, 6, 3.0); P2 = c.P(k2, 6, 3.0)
    for P, ruka in ((P1, "R"), (P2, "R")):
        for t, dz in ((0.3, 0), (0.4, 0.05), (0.5, -0.03), (0.6, 0.05), (0.7, 0)): P.saka(t, ruka, svijet=m + V(0, 0, dz))
        P.lice(0.3, "veseo"); P.tijelo(0.4, naprijed=6)


@anim("A60")
def _(c):
    k1, k2 = dvoje(c, razmak=1.0); P1 = c.P(k1, 6, 4.0); P2 = c.P(k2, 6, 4.0)
    for P, s_ in ((P1, 1), (P2, -1)):
        P.korijen(0.25, (s_ * 0.16, 0, 0)); P.korijen(0.7, (s_ * 0.16, 0, 0)); P.korijen(0.95, (0, 0, 0))
        P.tijelo(0.35, naprijed=12); P.tijelo(0.65, naprijed=12, strana=5)
        for t in (0.35, 0.65): P.sake(t, (0.45, -0.75, 0.42), (-0.45, -0.75, 0.42))
        P.lice(0.3, "veseo"); lik3_lice.treptaj(P.rig, 0.9, kadar=P.f(0.45)); lik3_lice.treptaj(P.rig, 0.0, kadar=P.f(0.65))


@anim("A61")
def _(c):
    k1, k2 = dvoje(c, razmak=0.85); m = sredina(c, k1, k2, 1.05)
    P1 = c.P(k1, 6, 2.5); P2 = c.P(k2, 6, 2.5)
    for P in (P1, P2):
        P.saka(0.3, "R", svijet=m + V(0, 0, 0.1)); P.saka(0.42, "R", svijet=m); P.saka(0.55, "R", svijet=m + V(0, 0, 0.08))
        P.tijelo(0.42, naprijed=-6); P.lice(0.3, "smijeh"); P.lice(0.8, "veseo")


def preda(c, daje, prima):
    """daje drži paket ispred sebe, preda ga, primatelj ga pogleda i vrati (petlja bez skoka paketa)"""
    m = sredina(c, daje, prima, 0.48)
    kut = c.kutija("PA_Paket", (0.16, 0.12, 0.1), (0, 0, 0), (0.85, 0.6, 0.2))
    drzi_ispred(c, daje, 1, 1, (-0.15, -0.35, 0.22), (0.15, -0.35, 0.22))
    Pd = c.P(daje, 6, 5.0); Pp = c.P(prima, 6, 5.0)
    for P, ts in ((Pd, (0.32, 0.4, 0.7, 0.78)), (Pp, (0.3, 0.38, 0.68, 0.76))):
        for t in ts: P.saka(t, "R", svijet=m); P.saka(t, "L", svijet=m)
    Pd.sake(0.55, (0.12, 0.3, -0.2), (-0.12, 0.3, -0.2)); Pp.sake(0.55, (-0.15, -0.35, 0.22), (0.15, -0.35, 0.22))
    Pp.pogled_u(0.55, m); Pp.glava(0.55, kim=12); Pd.lice(0.3, "veseo"); Pp.lice(0.5, "zadovoljan")
    predmet_u_rukama(c, daje, kut, 1, Pd.f(0.36)); predmet_u_rukama(c, prima, kut, Pd.f(0.36) + 1, Pd.f(0.73))
    predmet_u_rukama(c, daje, kut, Pd.f(0.73) + 1, Pd.k1)


@anim("A62")
def _(c):
    k1, k2 = dvoje(c, razmak=0.85); preda(c, k1, k2)


@anim("A63")
def _(c):
    k1, k2 = dvoje(c, razmak=0.85); preda(c, k2, k1)


@anim("A64")
def _(c):
    k1, k2 = dvoje(c); P1 = c.P(k1, 6, 3.0); P2 = c.P(k2, 6, 3.0)
    for P in (P1, P2):
        for i, t in enumerate((0.15, 0.25, 0.35, 0.45, 0.55, 0.65, 0.75)):
            P.tijelo(t, naprijed=-8 if i % 2 else 4, dz=0.0 if i % 2 else -0.02)
        P.sake(0.3, (0.1, -0.25, 0.2), (-0.1, -0.25, 0.2)); P.lice(0.12, "smijeh"); P.lice(0.8, "smijeh")


@anim("A65")
def _(c):
    k1, k2 = dvoje(c, razmak=0.8); P1 = c.P(k1, 6, 3.5); P2 = c.P(k2, 6, 3.5)
    P1.saka(0.25, "R", svijet=k2.matrix_world.translation + V(-0.12, -0.05, 0.6)); P1.tijelo(0.25, naprijed=8, strana=-8)
    P1.saka(0.35, "R", (0, -0.1, 0.1)); P1.lice(0.2, "smijeh"); P1.lice(0.7, "veseo")
    P2.tijelo(0.3, strana=10, dx=0.03); P2.lice(0.3, "iznenadjen"); P2.lice(0.55, "ljut"); P2.glava(0.55, okret=-15, kim=-5)
    P2.sake(0.6, (0.2, -0.15, 0.3), (-0.2, -0.15, 0.3)); P2.lice(0.85, "veseo")


@anim("A66")
def _(c):
    k = c.lik(100, (0, 0), kut=-63); k2 = c.lik(127, (-1.6, -0.8), kut=117)
    c.gleda[k.name] = k2; c.gleda[k2.name] = k
    P = c.P(k, 8, 3.0)
    for t, dy in ((0.2, -0.55), (0.3, -0.25), (0.4, -0.55), (0.5, -0.25), (0.6, -0.55), (0.7, -0.25)): P.saka(t, "R", (-0.12, dy, 0.6))
    P.lice(0.2, "veseo"); P.glava(0.2, nagni=-8)
    P2 = c.P(k2, 8, 3.0); P2.lice(0.45, "veseo"); P2.glava(0.5, kim=10); P2.glava(0.6, kim=-2); P2.glava(0.7, kim=8)
    P2.saka(0.55, "L", (0.1, -0.2, 0.7)); P2.saka(0.75, "L", (0.1, -0.2, 0.7))
    c.kamera(cilj=V(-0.8, -0.4, 0.6), dist=4.6, kut=28)


@anim("A67")
def _(c):
    k = c.lik(); P = c.P(k, 8, 2.5)
    for i, t in enumerate([0.15 + 0.08 * j for j in range(8)]):
        d = 0.02 if i % 2 else 0.18
        P.sake(t, (-0.18 + d, -0.38, 0.4), (0.18 - d, -0.38, 0.4))
    P.lice(0.15, "veseo")


@anim("A68")
def _(c):
    k = c.lik(); P = c.P(k, 8, 2.0)
    for t in (0.3, 0.7): P.saka(t, "R", (-0.1, -0.5, 0.45)); P.tijelo(t, naprijed=-4)
    P.glava(0.4, kim=12); P.glava(0.5, kim=0); P.lice(0.3, "zadovoljan")


@anim("A69")
def _(c):
    k1, k2 = c.lik(100, (-0.45, 0), kut=20), c.lik(127, (0.45, 0), kut=-20); c.uredjaj()
    AN.A06_drzi_mobitel(k1); AN.A06_drzi_mobitel(k2)
    for k, sd in ((k1, 1), (k2, 2)): AN.A01_disi(k, 1, 5.5, seed=sd); AN.A07_tipkaj(k, 6, 3.0, drzi="2", seed=sd)
    AN.A12_veselje(k1, c.s(3.6), 1.2); AN.A13_razocaranje(k2, c.s(3.6), 1.5)
    for a_, b_ in ((k1, k2), (k2, k1)): lik3_lice.pogled(AN.rig_od(a_), 0, -0.6, kadar=c.s(4.6)); lik3_lice.pogled_u(AN.rig_od(a_), c.oci(b_), kadar=c.s(5.0))


@anim("A70")
def _(c):
    for i, (b, x) in enumerate(((107, -0.8), (100, 0.0), (127, 0.85))):
        k = c.lik(b, (x, 0)); P = c.P(k, 6 + i * 3, 3.0)
        for j, t in enumerate((0.2, 0.32, 0.44, 0.56, 0.68)):
            P.korijen(t, (0, 0, 0.1 if j % 2 == 0 else 0)); P.sake(t, (0.25, -0.1, 0.85), (-0.25, -0.1, 0.85))
        P.korijen(0.8, (0, 0, 0)); P.lice(0.15, "smijeh"); P.lice(0.8, "veseo")
    c.kamera(dist=4.0)


# ======================= Paket E - emocije i komične reakcije =======================
def emocija(c, traj, izraz, poze, glava=(), lice2=None):
    k = c.lik(); P = c.P(k, 8, traj)
    for t, kw in poze:
        sk = kw.pop("sake", None); P.tijelo(t, **kw)
        if sk: P.sake(t, *sk)
        for st, pom in kw.pop("stopala", {}).items() if False else []: pass
    for t, kw in glava: P.glava(t, **kw)
    P.lice(0.12, izraz); P.lice(0.85, izraz)
    return P


@anim("A71")
def _(c):
    emocija(c, 2.0, "iznenadjen", [(0.2, dict(naprijed=-10, dz=0.01, sake=((0.25, -0.15, 0.45), (-0.25, -0.15, 0.45)))),
                                     (0.75, dict(naprijed=-8, sake=((0.22, -0.15, 0.4), (-0.22, -0.15, 0.4))))], [(0.2, dict(kim=-8))])


@anim("A72")
def _(c):
    P = emocija(c, 3.0, "iznenadjen", [(0.15, dict(naprijed=-22, dy=0.12, dz=-0.04, sake=((0.12, -0.3, 0.75), (-0.12, -0.3, 0.75)))),
                                         (0.75, dict(naprijed=-20, dy=0.12, dz=-0.04, sake=((0.12, -0.3, 0.75), (-0.12, -0.3, 0.75))))], [(0.15, dict(kim=-14))])
    P.korijen(0.15, (0, 0.18, 0)); P.korijen(0.75, (0, 0.18, 0)); P.stopalo(0.12, "R", (0, 0.3, 0.1)); P.stopalo(0.2, "R", (0, 0.35, 0))


@anim("A73")
def _(c):
    emocija(c, 3.0, "neutralan", [(0.3, dict(strana=4, sake=((0.12, -0.2, 0.2), (-0.3, -0.25, 0.3)))),
                                    (0.7, dict(strana=-4, sake=((0.3, -0.25, 0.3), (-0.12, -0.2, 0.2))))],
            [(0.3, dict(nagni=14, okret=-10)), (0.7, dict(nagni=-14, okret=10))])
    lik3_lice.obrve(c.rig(), 0.6, 0.3, strana="L", kadar=c.s(1.0)); lik3_lice.obrve(c.rig(), -0.3, 0.0, strana="R", kadar=c.s(1.0))


@anim("A74")
def _(c):
    k = c.lik(); P = c.P(k, 8, 2.6); a = P.a
    oko = P.rig.matrix_world @ P.pbs["glava"].tail
    for i, t in enumerate((0.25, 0.35, 0.45, 0.55, 0.65, 0.75)):
        P.saka(t, "R", svijet=oko + V(-0.06 + (0.03 if i % 2 else 0), 0.0, 0.02), najvise=1.0)
    P.glava(0.3, nagni=-10, kim=6); P.glava(0.75, nagni=-10, kim=6); P.lice(0.3, "neutralan")
    lik3_lice.obrve(P.rig, 0.4, 0.4, kadar=P.f(0.35))


@anim("A75")
def _(c):
    k = c.lik(); P = c.P(k, 8, 4.0)
    for i in range(8):
        t = 0.1 + i * 0.1; P.stopalo(t, "R", (0, -0.08, 0.06 if i % 2 == 0 else 0))
    P.sake(0.3, (0.25, -0.05, 0.15), (-0.25, -0.05, 0.15)); P.sake(0.8, (0.25, -0.05, 0.15), (-0.25, -0.05, 0.15))
    P.glava(0.3, okret=20); P.glava(0.55, okret=-20); P.glava(0.8, okret=15); P.lice(0.2, "ljut")


@anim("A76")
def _(c):
    k = c.lik(); P = c.P(k, 8, 3.0)
    for i in range(7):
        t = 0.12 + i * 0.1; P.tijelo(t, naprijed=-14 if i % 2 else -4, dz=0.01 if i % 2 else -0.02)
        P.sake(t, (0.12, -0.28, 0.12), (-0.12, -0.28, 0.12))
    P.glava(0.3, kim=-15); P.lice(0.1, "smijeh"); P.lice(0.85, "smijeh")


@anim("A77")
def _(c):
    k = c.lik(); P = c.P(k, 8, 3.0)
    for t in (0.2, 0.75): P.tijelo(t, naprijed=10, dz=-0.03); P.sake(t, (0.12, -0.05, 0.12), (-0.12, -0.05, 0.12))
    P.stopalo(0.4, "R", (0, -0.05, 0.12)); P.stopalo(0.48, "R", (0, -0.05, 0)); P.glava(0.2, kim=8); P.lice(0.15, "ljut"); P.lice(0.85, "ljut")


@anim("A78")
def _(c):
    emocija(c, 4.0, "tuzan", [(0.3, dict(naprijed=12, dz=-0.03, sake=((0.0, 0.02, -0.04), (0.0, 0.02, -0.04)))),
                                (0.8, dict(naprijed=12, dz=-0.03, sake=((0.0, 0.02, -0.04), (0.0, 0.02, -0.04))))], [(0.3, dict(kim=25)), (0.8, dict(kim=25))])


@anim("A79")
def _(c):
    P = emocija(c, 3.0, "iznenadjen", [(0.2, dict(naprijed=-6, dz=-0.12, dy=0.1, sake=((0.05, -0.4, 0.62), (-0.05, -0.4, 0.62)))),
                                         (0.75, dict(naprijed=-4, dz=-0.12, dy=0.1, sake=((0.05, -0.4, 0.6), (-0.05, -0.4, 0.6))))], [(0.2, dict(kim=10, okret=-12))])
    lik3_lice.obrve(P.rig, 0.9, 0.9, kadar=P.f(0.25)); lik3_lice.usta(P.rig, "siroki", 1.0, kadar=P.f(0.25))
    for i in range(6): P.tijelo(0.3 + i * 0.07, naprijed=-6, dz=-0.12, dy=0.1, strana=2 if i % 2 else -2)


@anim("A80")
def _(c):
    k = c.lik(); P = c.P(k, 8, 3.0)
    for i, t in enumerate([0.12 + j * 0.1 for j in range(8)]):
        gore = i % 2 == 0
        P.korijen(t, (0, 0, 0.14 if gore else 0)); P.tijelo(t, dz=0 if gore else -0.08)
        P.sake(t, (0.25, -0.1, 0.85 if gore else 0.6), (-0.25, -0.1, 0.85 if gore else 0.6))
    P.korijen(0.9, (0, 0, 0)); P.lice(0.1, "smijeh"); P.lice(0.85, "veseo")


@anim("A81")
def _(c):
    P = emocija(c, 4.0, "pospan", [(0.3, dict(naprijed=16, dz=-0.05, sake=((0.0, 0.03, -0.05), (0.0, 0.03, -0.05)))),
                                     (0.8, dict(naprijed=18, dz=-0.06, sake=((0.0, 0.03, -0.05), (0.0, 0.03, -0.05))))], [(0.3, dict(kim=18, nagni=8))])
    lik3_lice.usta(P.rig, "o", 0.8, kadar=P.f(0.55)); lik3_lice.usta(P.rig, "mala", 1.0, kadar=P.f(0.7))


@anim("A82")
def _(c):
    k = c.lik(); P = c.P(k, 8, 3.0)
    P.tijelo(0.4, naprijed=-10, dz=0.02); P.saka(0.4, "R", (0.05, -0.3, 0.72)); P.saka(0.4, "L", (0.2, -0.05, 0.6))
    P.glava(0.4, kim=-14); P.tijelo(0.7, naprijed=2); P.lice(0.1, "pospan")
    lik3_lice.usta(P.rig, "o", 1.0, kadar=P.f(0.4)); lik3_lice.treptaj(P.rig, 1.0, kadar=P.f(0.4))
    lik3_lice.usta(P.rig, "mala", 1.0, kadar=P.f(0.7)); lik3_lice.treptaj(P.rig, 0.6, kadar=P.f(0.7))


@anim("A83")
def _(c):
    k = c.lik(); P = c.P(k, 8, 5.0)
    P.tijelo(0.2, strana=6, naprijed=6, dz=-0.03); P.tijelo(0.8, strana=6, naprijed=6, dz=-0.03)
    P.glava(0.3, okret=25, kim=8); P.glava(0.55, okret=-25, kim=8); P.glava(0.8, kim=12)
    P.lice(0.15, "pospan"); P.lice(0.85, "pospan"); P.tijelo(0.5, strana=6, naprijed=6, dz=0.0)


@anim("A84")
def _(c):
    k = c.lik(); P = c.P(k, 8, 3.0)
    P.tijelo(0.25, dz=0.03, naprijed=-6); P.tijelo(0.5, dz=-0.04, naprijed=8)
    P.saka(0.5, "R", (0.1, -0.3, 0.42)); P.saka(0.75, "R", (0.1, -0.3, 0.42)); P.glava(0.5, kim=12)
    P.lice(0.2, "iznenadjen"); P.lice(0.5, "zadovoljan"); P.lice(0.85, "veseo")


@anim("A85")
def _(c):
    emocija(c, 3.5, "zadovoljan", [(0.25, dict(naprijed=-8, dz=0.02, sake=((0.18, 0.1, 0.2), (-0.18, 0.1, 0.2)))),
                                     (0.8, dict(naprijed=-8, dz=0.02, sake=((0.18, 0.1, 0.2), (-0.18, 0.1, 0.2))))], [(0.25, dict(kim=-12)), (0.8, dict(kim=-12))])


@anim("A86")
def _(c):
    k = c.lik(); P = c.P(k, 8, 3.5)
    for t in (0.25, 0.8): P.tijelo(t, naprijed=8, okret=15); P.sake(t, (-0.05, -0.2, 0.08), (0.05, -0.2, 0.08)); P.glava(t, kim=18, okret=12)
    P.lice(0.2, "tuzan"); lik3_lice.pogled(P.rig, 0.5, -0.5, kadar=P.f(0.3))


@anim("A87")
def _(c):
    k = c.lik(); P = c.P(k, 8, 5.0)
    P.tijelo(0.15, naprijed=-10); P.sake(0.15, (0.25, -0.1, 0.9), (-0.25, -0.1, 0.9)); P.glava(0.15, kim=-20); P.lice(0.1, "tuzan")
    P.tijelo(0.35, dz=-0.55, naprijed=10); P.sake(0.35, (0.3, -0.2, 0.8), (-0.3, -0.2, 0.8))
    P.tijelo(0.55, dz=-0.55, naprijed=50); P.sake(0.55, (0.2, -0.55, -0.3), (-0.2, -0.55, -0.3)); P.glava(0.55, kim=25)
    for i in range(4): P.tijelo(0.6 + i * 0.05, dz=-0.55, naprijed=48 + (4 if i % 2 else -4))
    P.tijelo(0.85, dz=-0.2, naprijed=10); P.lice(0.85, "tuzan")


# ======================= Paket F - hrana, kafić i kuhinja =======================
def za_stolom(c):
    stol, st, k = stol_i_stolica(c); x0, x1, y0, y1, vrh = AN._ploca_stola(stol)
    return stol, k, vrh, ((x0 + x1) / 2, (y0 + y1) / 2)


def usta_k(P, t, k_pr):
    """predmet k ustima: točka ispred usta u svijetu"""
    c_ = P.c; c_.scn.frame_set(P.f(t)); AN._osvjezi()
    return c_.oci(P.k) + V(0, -0.1, -0.12)


def podigni_do_usta(c, k, pr, f0, traj, ruka="R", tocka_stol=None, nagib=0, ponovi=1):
    P = c.P(k, f0, traj); usta = c.oci(k) + V(0, -0.12, -0.13)
    P.saka(0.15, ruka, svijet=tocka_stol + V(0, 0, 0.05))
    for i in range(ponovi):
        a = 0.3 + i * 0.5 / ponovi; b = a + 0.25 / ponovi
        P.saka(a, ruka, svijet=usta); P.saka(b, ruka, svijet=usta + V(0, -0.03, -0.03)); P.glava(a, kim=-6 - nagib * 0.3)
    P.saka(0.85, ruka, svijet=tocka_stol + V(0, 0, 0.05)); P.lice(0.5, "zadovoljan")
    drzi_predmet(c, k, pr, P.f(0.15), P.f(0.85), ruka, smjer=V(0, 0, 1)); P.pogled_u(0.15, tocka_stol); P.pogled_u(0.85, tocka_stol)
    return P


def na_stolu(c, ime, dim, boja, xy, vrh, valjak=False):
    if valjak: o = c.valjak(ime, dim[0], dim[1], (xy[0], xy[1], vrh + dim[1] / 2 + 0.001), boja)
    else: o = c.kutija(ime, dim, (xy[0], xy[1], vrh + dim[2] / 2 + 0.001), boja)
    o.keyframe_insert("location", frame=1); return o


@anim("A88", "A89")
def _(c):
    stol, k, vrh, sr = za_stolom(c); xy = (sr[0] - 0.12, sr[1] + 0.1)
    sal = na_stolu(c, "PA_Salica", (0.045, 0.09), (0.95, 0.95, 0.92), xy, vrh, True)
    P = c.P(k, 8, 4.0); ispred_ = c.oci(k) + V(0, -0.25, -0.35); dolje = sal.location + V(0, 0, 0.03)
    P.saka(0.2, "R", svijet=dolje); P.saka(0.45, "R", svijet=ispred_); P.saka(0.75, "R", svijet=ispred_); P.saka(0.92, "R", svijet=dolje)
    P.pogled_u(0.2, sal.location); P.pogled_u(0.5, ispred_); P.pogled_u(0.92, sal.location); P.glava(0.45, kim=10); P.lice(0.5, "zadovoljan")
    drzi_predmet(c, k, sal, P.f(0.2), P.f(0.92), "R", smjer=V(0, 0, 1))
    if c.sifra == "A89": c.pomak = P.f(0.55)                    # počinje sa šalicom u ruci, odloži je
    c.kamera(dist=2.8, kut=50)


@anim("A90")
def _(c):
    stol, k, vrh, sr = za_stolom(c); xy = (sr[0] - 0.05, sr[1] + 0.12)
    sal = na_stolu(c, "PA_Salica", (0.045, 0.09), (0.95, 0.95, 0.92), xy, vrh, True)
    zl = c.kutija("PA_Zlicica", (0.008, 0.008, 0.13), (0, 0, 0), (0.75, 0.75, 0.78))
    P = c.P(k, 8, 4.0); s0 = sal.location + V(0, 0, 0.09)
    for i in range(10):
        a = i * 0.9; P.saka(0.15 + i * 0.07, "R", svijet=s0 + V(0.025 * math.cos(a), 0.025 * math.sin(a), 0))
    P.saka(0.15, "L", svijet=sal.location + V(0.06, 0, 0.02)); P.saka(0.85, "L", svijet=sal.location + V(0.06, 0, 0.02))
    P.glava(0.2, kim=18); P.glava(0.85, kim=18); AN.A182b_u_saci(k, zl, 1, P.k1, ruka="R", smjer=V(0, 0, -1)); c.kamera(dist=2.6, kut=50)


@anim("A91")
def _(c):
    stol, k, vrh, sr = za_stolom(c); xy = (sr[0] - 0.1, sr[1] + 0.12)
    ca = na_stolu(c, "PA_Casa", (0.035, 0.12), (0.7, 0.85, 0.95), xy, vrh, True); podigni_do_usta(c, k, ca, 8, 3.5, tocka_stol=ca.location); c.kamera(dist=2.8, kut=50)


@anim("A92")
def _(c):
    k = c.lik(); bo = c.valjak("PA_Boca", 0.035, 0.24, (0, 0, 0), (0.3, 0.6, 0.35))
    P = c.P(k, 8, 3.5); usta = c.oci(k) + V(0, -0.1, -0.12)
    P.saka(0.1, "R", (0, -0.25, 0.25)); P.saka(0.35, "R", svijet=usta + V(0, -0.05, 0.05)); P.saka(0.65, "R", svijet=usta + V(0, -0.05, 0.08))
    P.glava(0.35, kim=-25); P.glava(0.65, kim=-28); P.tijelo(0.5, naprijed=-8); P.saka(0.85, "R", (0, -0.25, 0.25))
    AN.A182b_u_saci(k, bo, 1, P.k1, ruka="R", smjer=V(0, -0.3, 1))


@anim("A93")
def _(c):
    stol, k, vrh, sr = za_stolom(c); xy = (sr[0], sr[1] + 0.12)
    na_stolu(c, "PA_Tanjur", (0.11, 0.015), (0.95, 0.95, 0.95), xy, vrh, True)
    se = na_stolu(c, "PA_Sendvic", (0.12, 0.07, 0.05), (0.85, 0.65, 0.35), xy, vrh + 0.015)
    P = podigni_do_usta(c, k, se, 8, 4.5, tocka_stol=se.location, ponovi=3)
    for i in range(3): lik3_lice.usta(P.rig, "otvorena", 1.0, kadar=P.f(0.3 + i * 0.17)); lik3_lice.usta(P.rig, "mala", 1.0, kadar=P.f(0.38 + i * 0.17))
    c.kamera(dist=2.8, kut=50)


@anim("A94")
def _(c):
    stol, k, vrh, sr = za_stolom(c); xy = (sr[0], sr[1] + 0.12)
    ta = na_stolu(c, "PA_Tanjur", (0.11, 0.015), (0.95, 0.95, 0.95), xy, vrh, True)
    vi = c.kutija("PA_Vilica", (0.01, 0.01, 0.15), (0, 0, 0), (0.75, 0.75, 0.78)); no = c.kutija("PA_Noz", (0.01, 0.01, 0.16), (0, 0, 0), (0.75, 0.75, 0.78))
    P = c.P(k, 8, 5.0); usta = c.oci(k) + V(0, -0.12, -0.13); tp = ta.location + V(0, 0, 0.05)
    for i in range(2):
        a = 0.12 + i * 0.4
        P.saka(a, "L", svijet=tp + V(0.03, 0, 0)); P.saka(a, "R", svijet=tp + V(-0.05, 0, 0))
        P.saka(a + 0.08, "R", svijet=tp + V(-0.02, 0, 0)); P.saka(a + 0.16, "L", svijet=usta); P.saka(a + 0.26, "L", svijet=tp + V(0.03, 0, 0))
        lik3_lice.usta(P.rig, "otvorena", 1.0, kadar=P.f(a + 0.16)); lik3_lice.usta(P.rig, "mala", 1.0, kadar=P.f(a + 0.22))
    AN.A182b_u_saci(k, vi, 1, P.k1, ruka="L", smjer=V(0, -1, 0.3)); AN.A182b_u_saci(k, no, 1, P.k1, ruka="R", smjer=V(0, -1, 0.3))
    c.kamera(dist=2.8, kut=50)


@anim("A95")
def _(c):
    stol, k, vrh, sr = za_stolom(c)
    sal = na_stolu(c, "PA_Salica", (0.045, 0.09), (0.95, 0.95, 0.92), (sr[0] + 0.05, sr[1] + 0.12), vrh, True)
    vr = na_stolu(c, "PA_Vrc", (0.05, 0.18), (0.85, 0.85, 0.9), (sr[0] - 0.15, sr[1] + 0.12), vrh, True)
    P = c.P(k, 8, 4.0)
    P.saka(0.15, "R", svijet=vr.location + V(0, 0, 0.05)); P.saka(0.35, "R", svijet=sal.location + V(-0.07, 0, 0.25))
    P.saka(0.65, "R", svijet=sal.location + V(-0.06, 0, 0.23)); P.saka(0.85, "R", svijet=vr.location + V(0, 0, 0.05)); P.glava(0.4, kim=15)
    drzi_predmet(c, k, vr, P.f(0.15), P.f(0.85), "R", smjer=V(0, 0, 1)); P.pogled_u(0.35, sal.location)
    vr.rotation_euler = (0, 0, 0); vr.keyframe_insert("rotation_euler", frame=P.f(0.35))
    vr.rotation_euler = (0, rad(-55), 0); vr.keyframe_insert("rotation_euler", frame=P.f(0.45)); vr.keyframe_insert("rotation_euler", frame=P.f(0.6))
    vr.rotation_euler = (0, 0, 0); vr.keyframe_insert("rotation_euler", frame=P.f(0.7)); c.kamera(dist=2.6, kut=50)


def nosi_pladanj(c, k, f0, f1):
    pl = c.kutija("PA_Pladanj", (0.42, 0.3, 0.015), (0, 0, 0), (0.55, 0.4, 0.25))
    for i, x in enumerate((-0.1, 0.1)): c.valjak("PA_Casa_%d" % i, 0.03, 0.1, (0, 0, 0), (0.7, 0.85, 0.95)).parent = pl
    for i, o in enumerate([o for o in pl.children]): o.location = V(-0.1 + 0.2 * i, 0, 0.06)
    drzi_ispred(c, k, f0, f1, (-0.15, -0.38, 0.28), (0.15, -0.38, 0.28)); predmet_u_rukama(c, k, pl, f0, f1, dz=0.03)
    return pl


@anim("A96")
def _(c):
    k = c.lik(100, (-1.3, 0), kut=90); p0, p1 = V(-1.3, 0, 0), V(1.3, 0, 0)
    f = AN.A02_hoda(k, [p0, p1], 1, brzina=0.9, njihanje_ruku=0.0); f = AN.A20_okreni_se(k, p0, f + 1, trajanje=0.6)
    f = AN.A02_hoda(k, [p1, p0], f + 1, brzina=0.9, njihanje_ruku=0.0); f = AN.A20_okreni_se(k, p1, f + 1, trajanje=0.6)
    nosi_pladanj(c, k, 1, f); c.kamera(cilj=V(0, 0, 0.55), dist=4.6)


@anim("A97")
def _(c):
    stol = c.kit("UL", "UL_StolCetvrtasti", (0.9, 0, 0)); x0, x1, y0, y1, vrh = AN._ploca_stola(stol)
    k = c.lik(100, (-1.2, 0), kut=90); p0, p1 = V(-1.2, 0, 0), V(0.9 - 0.55, 0, 0)
    f = AN.A02_hoda(k, [p0, p1], 1, njihanje_ruku=0.0); pl_do = f
    P = c.P(k, f + 1, 2.0, lice=False)
    P.tijelo(0.5, naprijed=18, dz=-0.03); P.lice(0.5, "veseo")
    nosi = nosi_pladanj(c, k, 1, f)
    drzi_ispred(c, k, f + 1, P.k1, (-0.15, -0.48, 0.24), (0.15, -0.48, 0.24)); predmet_u_rukama(c, k, nosi, f + 1, P.k1, dz=0.03)
    f = AN.A20_okreni_se(k, p0, P.k1 + 1, trajanje=0.6); f = AN.A02_hoda(k, [p1, p0], f + 1, njihanje_ruku=0.0)
    drzi_ispred(c, k, P.k1 + 1, f, (-0.15, -0.38, 0.28), (0.15, -0.38, 0.28)); predmet_u_rukama(c, k, nosi, P.k1 + 1, f, dz=0.03)
    f = AN.A20_okreni_se(k, p1, f + 1, trajanje=0.6); c.kamera(cilj=V(0, 0, 0.55), dist=4.4)


def hladnjak(c, x=0.0, y=-0.6):
    """šuplji hladnjak (stražnja, bočne, gornja, donja stijenka, polica); vrata se otvaraju prema van (rot z +100)"""
    b = (0.93, 0.92, 0.88); yc = y - 0.3
    c.kutija("PA_Hladnjak_Straga", (0.54, 0.03, 1.5), (x, y - 0.585, 0.75), b)
    for s in (-1, 1): c.kutija("PA_Hladnjak_Bok_%d" % (s + 1), (0.03, 0.6, 1.5), (x + s * 0.285, yc, 0.75), b)
    c.kutija("PA_Hladnjak_Gore", (0.54, 0.57, 0.03), (x, y - 0.285, 1.485), b)
    c.kutija("PA_Hladnjak_Dolje", (0.54, 0.57, 0.03), (x, y - 0.285, 0.017), b)
    c.kutija("PA_Polica", (0.53, 0.55, 0.01), (x, y - 0.29, 0.9), (0.85, 0.9, 0.95))
    vr = c.kutija("PA_HladnjakVrata", (0.6, 0.04, 1.48), (0, 0, 0), (0.95, 0.94, 0.9), ishodiste=(-0.5, 0, -0.5))
    vr.location = V(x - 0.3, y + 0.027, 0.01)
    c.kutija("PA_Rucka", (0.03, 0.04, 0.3), (0.53, 0.042, 0.9), (0.6, 0.6, 0.62)).parent = vr
    return vr


def vrata_kljucevi(vr, kad, kut_otv=-100, otvori=True):
    for f, z in kad: vr.rotation_euler.z = rad(z); vr.keyframe_insert("rotation_euler", frame=f)


@anim("A98", "A99", "A100")
def _(c):
    vr = hladnjak(c); k = c.lik(100, (0.15, -0.12)); P = c.P(k, 8, 5.0); ruc = bpy.data.objects["PA_Rucka"]
    vrata_kljucevi(vr, [(1, 0), (P.f(0.2), 0), (P.f(0.42), 100), (P.f(0.78), 100), (P.f(0.95), 0)])
    rk = lambda t: (c.scn.frame_set(P.f(t)), AN._osvjezi(), ruc.matrix_world.translation.copy())[2]
    for t in (0.2, 0.31, 0.42, 0.78, 0.87, 0.95): P.saka(t, "R", svijet=rk(t))
    P.saka(0.52, "R", (0, 0, 0)); P.saka(0.68, "R", (0, 0, 0))
    P.pogled_u(0.2, rk(0.2)); P.tijelo(0.5, naprijed=10); P.tijelo(0.7, naprijed=10); P.pogled_u(0.5, V(0, -0.85, 0.95)); P.pogled_u(0.7, V(0, -0.85, 0.95))
    if c.sifra == "A100":
        hr = c.kutija("PA_Hrana", (0.12, 0.08, 0.08), (0.0, -0.8, 0.946), (0.9, 0.85, 0.3))
        P.saka(0.5, "L", svijet=hr.location); P.tijelo(0.5, naprijed=15); P.saka(0.6, "L", (0.0, -0.3, 0.3)); P.lice(0.6, "veseo")
        P.pogled_u(0.6, ispred(c, k, 0.3, -0.25)); P.saka(0.7, "L", svijet=hr.location); drzi_predmet(c, k, hr, P.f(0.5), P.f(0.7), "L", smjer=V(0, 0, 1))
    if c.sifra == "A99": c.pomak = P.f(0.6)                     # počinje s otvorenim vratima, zatvori
    c.kamera(cilj=V(0.0, -0.4, 0.8), dist=3.6, kut=80, vis=1.5)


def pult(c, y=-0.45, h=0.6):
    return c.kutija("PA_Pult", (1.2, 0.5, h), (0, y - 0.25, h / 2), (0.75, 0.68, 0.6)), h


@anim("A101")
def _(c):
    pu, h = pult(c); k = c.lik(100, (0, 0.05))
    c.kutija("PA_Daska", (0.35, 0.22, 0.02), (0, -0.62, h + 0.011), (0.7, 0.5, 0.3)); hr = c.kutija("PA_Mrkva", (0.2, 0.04, 0.04), (0.02, -0.62, h + 0.04), (0.95, 0.5, 0.1))
    nz = c.kutija("PA_Noz", (0.012, 0.15, 0.03), (0, 0, 0), (0.75, 0.75, 0.78))
    P = c.P(k, 8, 4.0); tp = V(-0.05, -0.62, h + 0.08)
    P.tijelo(0.1, naprijed=12); P.tijelo(0.9, naprijed=12)
    P.saka(0.1, "L", svijet=V(0.08, -0.62, h + 0.07)); P.saka(0.9, "L", svijet=V(0.08, -0.62, h + 0.07))
    for i in range(10): P.saka(0.12 + i * 0.075, "R", svijet=tp + V(-0.01 * i, 0, 0.05 if i % 2 == 0 else 0.0))
    P.glava(0.15, kim=20); P.glava(0.85, kim=20); AN.A182b_u_saci(k, nz, 1, P.k1, ruka="R", smjer=V(0, -1, -0.5))
    c.kamera(dist=2.8, kut=40)


def krug_rukom(P, ruka, centar, r, t0, t1, n=10, dz=0.0):
    for i in range(n + 1):
        a = i * 2 * math.pi * 2 / n; P.saka(t0 + (t1 - t0) * i / n, ruka, svijet=centar + V(r * math.cos(a), r * math.sin(a), dz))


@anim("A102")
def _(c):
    pu, h = pult(c); k = c.lik(100, (0, 0.05)); zd = c.valjak("PA_Zdjela", 0.12, 0.09, (0, -0.6, h + 0.046), (0.85, 0.9, 0.95), r2=0.15)
    ku = c.kutija("PA_Kuhaca", (0.015, 0.015, 0.25), (0, 0, 0), (0.7, 0.5, 0.3))
    P = c.P(k, 8, 4.0); P.tijelo(0.1, naprijed=10); P.tijelo(0.9, naprijed=10)
    P.saka(0.1, "L", svijet=zd.location + V(0.15, 0, 0.03)); P.saka(0.9, "L", svijet=zd.location + V(0.15, 0, 0.03))
    krug_rukom(P, "R", zd.location + V(0, 0, 0.17), 0.05, 0.12, 0.88, 12); P.glava(0.2, kim=18)
    AN.A182b_u_saci(k, ku, 1, P.k1, ruka="R", smjer=V(0, 0, -1)); c.kamera(dist=2.8, kut=40)


@anim("A103")
def _(c):
    pu, h = pult(c, h=0.55); k = c.lik(100, (0, 0.05)); lo = c.valjak("PA_Lonac", 0.13, 0.15, (0, -0.6, h + 0.076), (0.6, 0.6, 0.65))
    c.valjak("PA_Ploca", 0.15, 0.01, (0, -0.6, h + 0.005), (0.15, 0.15, 0.15))
    ku = c.kutija("PA_Kuhaca", (0.015, 0.015, 0.28), (0, 0, 0), (0.7, 0.5, 0.3))
    P = c.P(k, 8, 5.0); P.tijelo(0.1, naprijed=8)
    krug_rukom(P, "R", lo.location + V(0, 0, 0.22), 0.05, 0.1, 0.55, 8)
    P.saka(0.7, "R", svijet=c.oci(k) + V(0, -0.12, -0.12)); P.glava(0.7, kim=-5); P.lice(0.72, "zadovoljan")
    lik3_lice.usta(P.rig, "o", 1.0, kadar=P.f(0.7)); P.saka(0.85, "R", svijet=lo.location + V(0, 0, 0.22))
    AN.A182b_u_saci(k, ku, 1, P.k1, ruka="R", smjer=V(0, 0, -1)); c.kamera(dist=2.8, kut=40)


@anim("A104")
def _(c):
    pu, h = pult(c); k = c.lik(100, (0, 0.05)); c.kutija("PA_Sudoper", (0.45, 0.35, 0.02), (0, -0.62, h + 0.011), (0.7, 0.75, 0.8))
    ta = c.valjak("PA_Tanjur", 0.1, 0.015, (0, 0, 0), (0.95, 0.95, 0.95))
    P = c.P(k, 8, 4.0); P.tijelo(0.1, naprijed=14); P.tijelo(0.9, naprijed=14); s0 = V(0, -0.6, h + 0.12)
    for i in range(9):
        t = 0.12 + i * 0.085; P.saka(t, "L", svijet=s0 + V(0.06, 0, 0)); P.saka(t, "R", svijet=s0 + V(-0.05 + 0.04 * (i % 2), 0.03 * (i % 2), 0.02))
    P.glava(0.2, kim=20); AN.A182b_u_saci(k, ta, 1, P.k1, ruka="L"); c.kamera(dist=2.8, kut=40)


@anim("A105")
def _(c):
    stol = c.kit("UL", "UL_StolCetvrtasti", (0, -0.55, 0)); x0, x1, y0, y1, vrh = AN._ploca_stola(stol)
    k = c.lik(100, (0, 0.05)); kr = c.kutija("PA_Krpa", (0.12, 0.08, 0.01), (0, 0, 0), (0.3, 0.6, 0.85))
    P = c.P(k, 8, 4.0); P.tijelo(0.1, naprijed=25, dz=-0.05); P.tijelo(0.9, naprijed=25, dz=-0.05)
    for i in range(9): P.saka(0.12 + i * 0.085, "R", svijet=V(-0.2 + 0.05 * i, (y0 + y1) / 2 + (0.06 if i % 2 else -0.06), vrh + 0.02))
    P.saka(0.1, "L", svijet=V(0.25, (y0 + y1) / 2 + 0.1, vrh + 0.02)); P.saka(0.9, "L", svijet=V(0.25, (y0 + y1) / 2 + 0.1, vrh + 0.02))
    AN.A182b_u_saci(k, kr, 1, P.k1, ruka="R", smjer=V(0, 0, -1)); c.kamera(dist=2.8, kut=40)


@anim("A106")
def _(c):
    stol = c.kit("UL", "UL_StolCetvrtasti", (0, -0.55, 0)); x0, x1, y0, y1, vrh = AN._ploca_stola(stol)
    k = c.lik(100, (0, 0.05)); P = c.P(k, 8, 5.0); P.tijelo(0.1, naprijed=18); P.tijelo(0.9, naprijed=18)
    hrpa = V(0.25, (y0 + y1) / 2 + 0.1, vrh)
    for i, x in enumerate((-0.18, 0.0)):
        ta = c.valjak("PA_Tanjur_%d" % i, 0.09, 0.012, hrpa + V(0, 0, 0.007 + 0.013 * (1 - i)), (0.95, 0.95, 0.95)); ta.keyframe_insert("location", frame=1)
        a, b = 0.12 + i * 0.4, 0.32 + i * 0.4
        P.saka(a, "R", svijet=ta.location + V(0, 0, 0.03)); P.saka(b, "R", svijet=V(x, (y0 + y1) / 2 + 0.05, vrh + 0.04))
        drzi_predmet(c, k, ta, P.f(a), P.f(b), "R", smjer=V(0, 0, -1), kamo=V(x, (y0 + y1) / 2 + 0.05, vrh + 0.007), od1=(i == 0))
    P.glava(0.2, kim=18); c.kamera(dist=3.0, kut=40)


@anim("A107")
def _(c):
    pu, h = pult(c); k = c.lik(100, (0, 0.05)); c.kit("KU", "KU_Aparat", (0, -0.65, h))
    sal = c.valjak("PA_Salica", 0.045, 0.09, (0.25, -0.6, h + 0.046), (0.95, 0.95, 0.92)); poc = sal.location.copy()
    P = c.P(k, 8, 6.0); ispod = V(0.0, -0.55, h + 0.046)
    P.saka(0.1, "R", svijet=poc + V(0, 0, 0.03)); P.saka(0.22, "R", svijet=ispod + V(0, 0, 0.03))
    P.saka(0.32, "R", svijet=V(0.12, -0.6, h + 0.35)); P.saka(0.38, "R", svijet=V(0.12, -0.58, h + 0.35)); P.saka(0.46, "R", (0, 0, 0))
    P.glava(0.5, kim=12); P.pogled_u(0.1, poc); P.pogled_u(0.5, ispod); P.lice(0.6, "zadovoljan"); P.tijelo(0.3, naprijed=8)
    P.saka(0.66, "R", svijet=ispod + V(0, 0, 0.03)); P.saka(0.8, "R", svijet=poc + V(0, 0, 0.03))
    drzi_predmet(c, k, sal, P.f(0.1), P.f(0.22), "R", smjer=V(0, 0, 1), kamo=ispod)
    drzi_predmet(c, k, sal, P.f(0.66), P.f(0.8), "R", smjer=V(0, 0, 1), kamo=poc, od1=False)
    c.kamera(dist=2.8, kut=40)


# ======================= Paket G - putovanja i promet =======================
def stuba_vozila(c, h, x=0.0):
    c.kutija("PA_Vozilo_Pod", (2.0, 1.2, h), (x, -1.2, h / 2), (0.85, 0.85, 0.82))
    for xx in (x - 0.5, x + 0.5): c.kutija("PA_Okvir_%.1f" % xx, (0.08, 0.1, 1.9), (xx, -0.62, h + 0.95), (0.4, 0.45, 0.5))
    c.kutija("PA_Okvir_Gore", (1.08, 0.1, 0.08), (x, -0.62, h + 1.9), (0.4, 0.45, 0.5)); AN._osvjezi()


def ulaz_izlaz(c, h, ulaz=True):
    stuba_vozila(c, h); k = c.lik(100, (0, 0.6), kut=0)
    p_van, p_unutra = V(0, 0.6, 0), V(0, -1.1, 0)
    a, b = (p_van, p_unutra) if ulaz else (p_unutra, p_van)
    if not ulaz: k.location = V(0, -1.1, AN.tlo(0, -1.1)); k.rotation_euler.z = rad(180); AN._osvjezi()
    f = AN.A02_hoda(k, [V(a.x, a.y, AN.tlo(a.x, a.y)), V(b.x, b.y, AN.tlo(b.x, b.y))], 1, po_tlu=True)
    f = AN.A20_okreni_se(k, V(a.x, a.y, 0), f + 1, trajanje=0.7)
    f = AN.A02_hoda(k, [V(b.x, b.y, AN.tlo(b.x, b.y)), V(a.x, a.y, AN.tlo(a.x, a.y))], f + 1, po_tlu=True)
    f = AN.A20_okreni_se(k, V(b.x, b.y, 0), f + 1, trajanje=0.7)
    c.kamera(cilj=V(0, -0.3, 0.8), dist=3.8, kut=70)


@anim("A108")
def _(c): ulaz_izlaz(c, 0.28, True)


@anim("A109")
def _(c): ulaz_izlaz(c, 0.28, False)


@anim("A110")
def _(c): ulaz_izlaz(c, 0.4, True)


@anim("A111")
def _(c): ulaz_izlaz(c, 0.4, False)


def auto_proxy(c):
    c.kutija("PA_Auto_Pod", (1.6, 1.2, 0.3), (0.2, 0, 0.15), (0.75, 0.15, 0.15))
    c.kutija("PA_Auto_Bok", (1.6, 0.06, 0.35), (0.2, 0.6, 0.47), (0.75, 0.15, 0.15))
    se = c.kit("IN", "IN_StolicaDrv", (0.2, 0.0, 0.0), rz=0); se.scale = (1, 1, 1)
    vo = c.valjak("PA_Volan", 0.14, 0.03, (0.2, -0.45, 0.75), (0.15, 0.15, 0.15), os_="Y"); vo.rotation_euler.x = rad(60)
    return se, vo


def sjedi_auto(c):
    se, vo = auto_proxy(c); k = c.lik(100, (0.2, -0.3)); AN.A04_sjedni(k, se, 1); return se, vo, k


@anim("A112", "A113")
def _(c):
    se, vo = auto_proxy(c); k = c.lik(100, (0.2, -0.3))
    pred, kut = AN.tocka_pred(k, se); van = V(1.5, -0.3, 0)
    ulaz = c.sifra == "A112"
    if ulaz:
        k.location = van; k.rotation_euler.z = rad(-90); AN._osvjezi()
        f = AN.A02_hoda(k, [van, pred], 1); f = AN.A20_okreni_se(k, pred + Matrix.Rotation(kut, 3, "Z") @ V(0, -1, 0), f + 1, trajanje=0.4)
        f = AN.korijen_na_sjedalo(k, se, f + 1); f = AN.A05a_sjeda(k, se, 1, f, trajanje=1.2)
        f = AN.A05b_ustaje(k, f + 24, trajanje=1.2); f = AN.A20_okreni_se(k, van, f + 1, trajanje=0.5); f = AN.A02_hoda(k, [pred, van], f + 1); f = AN.A20_okreni_se(k, pred, f + 1, trajanje=0.8)
    else:
        AN.A04_sjedni(k, se, 1); AN._ruke_uz_tijelo(k, naprijed=0.3)
        f = AN.A05b_ustaje(k, 8, trajanje=1.2); p = k.matrix_world.translation.copy(); f = AN.A20_okreni_se(k, van, f + 1, trajanje=0.5)
        f = AN.A02_hoda(k, [p, van], f + 1); f = AN.A20_okreni_se(k, p, f + 12, trajanje=0.5); f = AN.A02_hoda(k, [van, p], f + 1)
        f = AN.A20_okreni_se(k, p + V(0, -1, 0), f + 1, trajanje=0.4); f = AN.A05a_sjeda(k, se, 1, f, trajanje=1.2)
    c.kamera(cilj=V(0.6, -0.2, 0.6), dist=4.4, kut=35)


def volan_voznja(c, k, vo, traj=5.0, kut=35):
    P = c.P(k, 6, traj); vc = vo.location.copy()
    for i, (t, a) in enumerate(((0.1, 0), (0.3, kut), (0.5, kut), (0.7, -kut), (0.9, 0))):
        ra = rad(a); P.saka(t, "L", svijet=vc + V(0.12 * math.cos(ra), 0, 0.12 * math.sin(ra) * 0.5 + 0.02))
        P.saka(t, "R", svijet=vc + V(-0.12 * math.cos(ra), 0, -0.12 * math.sin(ra) * 0.5 + 0.02))
        vo.rotation_euler.y = rad(a); vo.keyframe_insert("rotation_euler", frame=P.f(t)); P.glava(t, okret=-a * 0.3)
    P.lice(0.2, "zadovoljan"); return P


@anim("A114", "A129")
def _(c):
    se, vo, k = sjedi_auto(c)
    if c.sifra == "A114": volan_voznja(c, k, vo)
    else:
        P = c.P(k, 6, 4.0)
        for t in (0.1, 0.9): P.saka(t, "L", svijet=vo.location + V(0.12, 0, 0.02)); P.saka(t, "R", svijet=vo.location + V(-0.12, 0, 0.02))
        P.glava(0.4, okret=15); P.glava(0.7, okret=-10); AN.A01_disi(k, 1, 5.0, seed=129)
    c.kamera(cilj=V(0.2, -0.2, 0.7), dist=3.2, kut=40)


@anim("A115", "A116")
def _(c):
    se, vo, k = sjedi_auto(c); vo.scale = (1.6, 1.6, 1.6) if c.sifra == "A115" else (0.6, 0.6, 0.6)
    if c.sifra == "A115": volan_voznja(c, k, vo, kut=25)
    else:
        ru = c.kutija("PA_Rucica", (0.03, 0.03, 0.2), (0.0, -0.45, 0.7), (0.2, 0.2, 0.2)); P = c.P(k, 6, 5.0)
        for t, dy in ((0.2, 0), (0.45, -0.12), (0.7, 0.0)):
            P.saka(t, "R", svijet=V(0.0, -0.45 + dy, 0.82)); ru.rotation_euler.x = rad(-40 * dy / 0.12); ru.keyframe_insert("rotation_euler", frame=P.f(t))
        P.glava(0.5, okret=10); P.lice(0.3, "zadovoljan")
    c.kamera(cilj=V(0.2, -0.2, 0.7), dist=3.2, kut=40)


def bicikl_proxy(c):
    b = bpy.data.objects.new("PA_Bicikl", None); c.scn.collection.objects.link(b)
    for i, y in enumerate((-0.42, 0.42)):
        w = c.valjak("PA_Kotac_%d" % i, 0.3, 0.04, (0, y, 0.3), (0.1, 0.1, 0.1), os_="X"); w.parent = b
    c.kutija("PA_Okvir", (0.04, 0.85, 0.04), (0, 0, 0.42), (0.2, 0.45, 0.75)).parent = b
    c.kutija("PA_Sjedalo", (0.12, 0.2, 0.04), (0, 0.22, 0.62), (0.1, 0.1, 0.1)).parent = b
    c.kutija("PA_Upravljac", (0.5, 0.04, 0.04), (0, -0.38, 0.78), (0.15, 0.15, 0.15)).parent = b
    return b


@anim("A117")
def _(c):
    b = bicikl_proxy(c); k = c.lik(100, (0, 0.2)); k.location.z = 0.36; AN._osvjezi()
    P = c.P(k, 1, 4.0, lice=True); P.tijelo(0.05, naprijed=25, dz=-0.05); P.tijelo(0.95, naprijed=25, dz=-0.05)
    for t in (0.05, 0.95):
        P.saka(t, "L", svijet=V(0.2, -0.38, 0.8)); P.saka(t, "R", svijet=V(-0.2, -0.38, 0.8))
    for i in range(13):
        t = 0.05 + i * 0.07; a = i * math.pi / 3
        P.stopalo_svijet(t, "L", V(0.1, 0.05 + 0.12 * math.cos(a), 0.3 + 0.12 * math.sin(a)))
        P.stopalo_svijet(t, "R", V(-0.1, 0.05 - 0.12 * math.cos(a), 0.3 - 0.12 * math.sin(a)))
    P.lice(0.2, "veseo"); c.kamera(cilj=V(0, 0, 0.6), dist=3.4, kut=80)


@anim("A118")
def _(c):
    b = bicikl_proxy(c); k = c.lik(100, (-1.3, 0), kut=90); p0, p1 = V(-1.3, 0, 0), V(1.0, 0, 0)
    f = AN.A02_hoda(k, [p0, p1], 1, zauzeta="L"); f = AN.A20_okreni_se(k, p0, f + 1, trajanje=1.2)
    f = AN.A02_hoda(k, [p1, p0], f + 1, zauzeta="L"); f = AN.A20_okreni_se(k, p1, f + 1, trajanje=1.2)
    vozi_uz(c, k, b, 1, f, Matrix.Translation(V(0.38, 0, 0)), ruke=[("L", (-0.2, -0.38, 0.78))])
    c.kamera(cilj=V(-0.15, 0, 0.55), dist=5.2)


@anim("A119")
def _(c):
    c.kutija("PA_Sipka", (2.0, 0.03, 0.03), (0, 0, 1.75), (0.6, 0.6, 0.62)); ru = c.kutija("PA_Rucka", (0.06, 0.02, 0.2), (0, 0, 0), (0.95, 0.85, 0.2))
    ru.location = V(-0.12, -0.02, 1.6); k = c.lik(); P = c.P(k, 1, 5.0)
    for i in range(6):
        t = 0.05 + i * 0.18; a = 5 * (1 if i % 2 else -1)
        ru.rotation_euler.x = rad(a); ru.keyframe_insert("rotation_euler", frame=P.f(t))
        P.saka(t, "R", svijet=V(-0.12, -0.02 - 0.1 * math.sin(rad(a)), 1.5), najvise=1.0); P.tijelo(t, strana=a * 0.4, ruke=False)
    c.kamera(dist=3.4)


def kovceg(c, loc):
    return c.kutija("PA_Kovceg", (0.42, 0.18, 0.55), loc, (0.2, 0.35, 0.6))


@anim("A120", "A121")
def _(c):
    k = c.lik(); kv = kovceg(c, (-0.32, -0.15, 0.275)); kv.keyframe_insert("location", frame=1)
    P = c.P(k, 8, 4.0); ruc = kv.location + V(0, 0, 0.3)
    P.tijelo(0.3, naprijed=35, dz=-0.18, strana=-8); P.saka(0.3, "R", svijet=ruc)
    P.tijelo(0.55, naprijed=0, strana=6); P.saka(0.55, "R", (-0.05, 0.0, -0.02))
    P.tijelo(0.8, naprijed=35, dz=-0.18, strana=-8); P.saka(0.8, "R", svijet=ruc)
    drzi_predmet(c, k, kv, P.f(0.3), P.f(0.8), "R", smjer=V(0, 0, -1)); P.pogled_u(0.3, ruc)
    P.lice(0.35, "ljut"); P.lice(0.6, "zadovoljan")


def polica(c, h=1.55):
    c.kutija("PA_Polica", (1.2, 0.45, 0.03), (0, -0.45, h), (0.6, 0.6, 0.62))
    for x in (-0.55, 0.55): c.kutija("PA_Nosac_%.2f" % x, (0.03, 0.03, h), (x, -0.65, h / 2), (0.5, 0.5, 0.52))
    return h


@anim("A122", "A123")
def _(c):
    h = polica(c); k = c.lik(100, (0, 0.15)); tb = c.kutija("PA_Torba", (0.32, 0.18, 0.18), (0, 0, 0), (0.55, 0.3, 0.15))
    gore = V(0, -0.45, h + 0.1); P = c.P(k, 1, 5.0)
    st = c.sifra == "A122"
    P.sake(0.1, (0.15, -0.35, 0.3), (-0.15, -0.35, 0.3)); P.saka(0.45, "L", svijet=gore + V(0.12, 0.05, 0)); P.saka(0.45, "R", svijet=gore + V(-0.12, 0.05, 0))
    P.tijelo(0.45, naprijed=-6, dz=0.02); P.glava(0.45, kim=-20); P.saka(0.6, "L", (0, 0, 0)); P.saka(0.6, "R", (0, 0, 0))
    P.saka(0.75, "L", svijet=gore + V(0.12, 0.05, 0)); P.saka(0.75, "R", svijet=gore + V(-0.12, 0.05, 0))
    P.sake(0.92, (0.15, -0.35, 0.3), (-0.15, -0.35, 0.3))
    if st:
        predmet_u_rukama(c, k, tb, 1, P.f(0.45), dz=0.05); tb.location = gore + V(0, 0, 0.0); tb.keyframe_insert("location", frame=P.f(0.46)); tb.keyframe_insert("location", frame=P.f(0.75))
        predmet_u_rukama(c, k, tb, P.f(0.76), P.k1, dz=0.05)
    else:
        tb.location = gore; tb.keyframe_insert("location", frame=1); tb.keyframe_insert("location", frame=P.f(0.45))
        predmet_u_rukama(c, k, tb, P.f(0.46), P.f(0.75), dz=0.05); tb.location = gore; tb.keyframe_insert("location", frame=P.f(0.76))
    c.kamera(cilj=V(0, -0.2, 0.9), dist=3.4, kut=35)


def karta(c, daje, prima, gleda=False):
    """karta iz desne ruke u lijevu ruku drugoga; gleda: primatelj je pogleda i kimne; karta se vrati (petlja)"""
    m = sredina(c, daje, prima, 0.55); kt = c.kutija("PA_Karta", (0.12, 0.005, 0.07), (0, 0, 0), (0.95, 0.85, 0.3))
    drzi_ispred(c, daje, 1, 1, (0, 0, 0), (0.1, -0.3, 0.25))
    Pd = c.P(daje, 6, 5.0); Pp = c.P(prima, 6, 5.0)
    for t in (0.3, 0.38, 0.75, 0.82): Pd.saka(t, "R", svijet=m)
    for t in (0.28, 0.36, 0.73, 0.8): Pp.saka(t, "L", svijet=m)
    Pd.saka(0.55, "R", (-0.05, 0.25, -0.2))
    if gleda:
        oko = ispred(c, prima, 0.28, -0.2)
        for t in (0.5, 0.6): Pp.saka(t, "L", svijet=oko); Pp.pogled_u(t, oko)
        Pp.glava(0.5, kim=15); Pp.glava(0.6, kim=15); Pp.glava(0.65, kim=4)
    else: Pp.saka(0.55, "L", (-0.05, -0.25, 0.2)); Pp.pogled_u(0.55, m)
    Pd.lice(0.3, "veseo"); Pp.lice(0.5, "zadovoljan")
    AN.A182b_u_saci(daje, kt, 1, Pd.f(0.34), ruka="R"); AN.A182b_u_saci(prima, kt, Pd.f(0.34) + 1, Pd.f(0.78), ruka="L")
    AN.A182b_u_saci(daje, kt, Pd.f(0.78) + 1, Pd.k1, ruka="R")


@anim("A124")
def _(c):
    k1, k2 = dvoje(c, razmak=0.85); karta(c, k1, k2)


@anim("A125")
def _(c):
    k1, k2 = dvoje(c, razmak=0.85); karta(c, k2, k1, gleda=True)


@anim("A126")
def _(c):
    ks = [c.lik(b, (0, -0.7 + i * 0.6), kut=0) for i, b in enumerate((127, 100, 107))]
    for i, k in enumerate(ks):
        P = c.P(k, 1, 8.0)
        if i > 0:
            koraci(P, V(0, -1, 0), 0.2, 2, 0.15, 0.32); koraci(P, V(0, 1, 0), 0.2, 2, 0.7, 0.88, od=(0, -0.4, 0))
        else:
            koraci(P, V(0, -1, 0), 0.2, 2, 0.12, 0.3); koraci(P, V(0, 1, 0), 0.2, 2, 0.72, 0.9, od=(0, -0.4, 0))
        if k == ks[1]: P.glava(0.45, okret=25); P.glava(0.6, okret=-10); P.lice(0.5, "pospan")
    c.kamera(cilj=V(0, -0.2, 0.6), dist=4.2, kut=70)


@anim("A127")
def _(c):
    ko = bpy.data.objects.new("PA_Kolica", None); c.scn.collection.objects.link(ko)
    c.kutija("PA_Kolica_Dno", (0.5, 0.8, 0.04), (0, -0.45, 0.15), (0.6, 0.6, 0.62)).parent = ko
    c.kutija("PA_Kolica_Rucka", (0.55, 0.04, 0.04), (0, 0.0, 0.9), (0.3, 0.3, 0.32)).parent = ko
    kovceg(c, (0, -0.45, 0.45)).parent = ko
    k = c.lik(100, (0, 0.6), kut=0); t = lambda y: V(0, y, 0)
    f = AN.A02_hoda(k, [t(0.6), t(-1.0)], 1, njihanje_ruku=0.0, brzina=0.9); f = AN.A20_okreni_se(k, t(0.6), f + 1, trajanje=1.4)
    f = AN.A02_hoda(k, [t(-1.0), t(0.6)], f + 1, njihanje_ruku=0.0, brzina=0.9); f = AN.A20_okreni_se(k, t(-1.0), f + 1, trajanje=1.4)
    vozi_uz(c, k, ko, 1, f, Matrix.Translation(V(0, -0.3, 0)), ruke=[("L", (0.2, 0, 0.9)), ("R", (-0.2, 0, 0.9))])
    c.kamera(cilj=V(0, -0.3, 0.55), dist=5.0, kut=65)


@anim("A128")
def _(c):
    c.kutija("PA_Rampa", (1.0, 2.4, 0.02), (0, -1.0, 0.2), (0.85, 0.85, 0.85)).rotation_euler.x = rad(-9.5)
    for xx in (-0.55, 0.55): c.kutija("PA_Rukohvat_%.2f" % xx, (0.04, 2.4, 0.04), (xx, -1.0, 1.1), (0.6, 0.6, 0.62))
    c.kutija("PA_Avion_Vrata", (1.2, 0.2, 2.2), (0, -2.4, 1.5), (0.9, 0.9, 0.92)); AN._osvjezi()
    k = c.lik(100, (0, 0.6), kut=0); kof = c.kit("AE", "AE_KoferKotaci", (0.2, 0.8, 0))
    t = lambda y: V(0, y, AN.tlo(0, y))
    f = AN.A02_hoda(k, [t(0.6), t(0.2), t(-1.9)], 1, zauzeta="L", po_tlu=True); f = AN.A20_okreni_se(k, t(0.6), f + 1, trajanje=1.2)
    f = AN.A02_hoda(k, [t(-1.9), t(0.2), t(0.6)], f + 1, zauzeta="L", po_tlu=True); f = AN.A20_okreni_se(k, t(-1.9), f + 1, trajanje=1.2)
    AN.A31_vuci_kofer(k, kof, 1, f, ruka="L", povecanje=0.8)
    c.kamera(cilj=V(0, -0.8, 0.7), dist=5.0, kut=65)


# ======================= Paket H - tehnologija i ured =======================
def ured(c):
    stol = c.kit("UR", "UR_RadniStol", (0, -0.4, 0)); st = c.kit("UR", "UR_Stolica", (0, 0.3, 0), rz=180)
    k = c.lik(100, (0, 0.5)); AN._osvjezi()
    vrh = max((stol.matrix_world @ V(b)).z for b in stol.instance_collection.all_objects[0].bound_box) if False else None
    return stol, st, k


def sjedi_za_stolom_ured(c):
    stol, st, k = ured(c); rac = c.kit("UR", "UR_Racunalo", (0, -0.35, 0.52)); AN.A17b_za_racunalo(k, rac, st); return stol, st, k, rac


def vrh_stola(c, k):
    rig = AN.rig_od(k); c.scn.frame_set(1); AN._osvjezi()
    return (rig.matrix_world @ rig.pose.bones["IK_saka_R"].head).z - 0.03


@anim("A130")
def _(c):
    stol, st, k, rac = sjedi_za_stolom_ured(c); h = vrh_stola(c, k)
    mi = c.kutija("PA_Mis", (0.06, 0.1, 0.03), (-0.28, -0.25, h + 0.016), (0.2, 0.2, 0.2))
    P = c.P(k, 6, 4.0); m0 = mi.location.copy()
    for i, (dx, dy) in enumerate(((0, 0), (0.05, 0.03), (-0.03, 0.05), (0.04, -0.03), (0, 0))):
        t = 0.1 + i * 0.2; P.saka(t, "R", svijet=m0 + V(dx, dy, 0.03)); mi.location = m0 + V(dx, dy, 0); mi.keyframe_insert("location", frame=P.f(t))
    P.glava(0.3, kim=8); c.kamera(dist=2.8, kut=40)


def olovka_papir(c, k, h, xy=(0.05, -0.25)):
    pa = c.kutija("PA_Papir", (0.21, 0.29, 0.002), (xy[0], xy[1], h + 0.002), (1, 1, 0.97))
    ol = c.kutija("PA_Olovka", (0.008, 0.008, 0.14), (0, 0, 0), (0.95, 0.8, 0.1)); return pa, ol


@anim("A131")
def _(c):
    stol, k, vrh, sr = za_stolom(c); pa, ol = olovka_papir(c, k, vrh, (sr[0] - 0.05, sr[1] + 0.1))
    P = c.P(k, 6, 4.0); p0 = pa.location
    for i in range(12): P.saka(0.1 + i * 0.065, "R", svijet=p0 + V(-0.08 + 0.012 * i, 0.02 * math.sin(i * 1.7), 0.03 + (0.008 if i % 3 == 0 else 0)))
    P.saka(0.1, "L", svijet=p0 + V(0.09, -0.02, 0.02)); P.saka(0.9, "L", svijet=p0 + V(0.09, -0.02, 0.02)); P.glava(0.15, kim=22); P.glava(0.85, kim=22)
    AN.A182b_u_saci(k, ol, 1, P.k1, ruka="R", smjer=V(0, 0.4, 1)); c.kamera(dist=2.8, kut=45)


def papiri_u_rukama(c, k, f0, f1, n=1):
    pa = c.kutija("PA_Dokument", (0.21, 0.005, 0.29), (0, 0, 0), (1, 1, 0.97)); AN.A182b_u_saci(k, pa, f0, f1, ruka="L")
    return pa


@anim("A132")
def _(c):
    stol, k, vrh, sr = za_stolom(c); P = c.P(k, 6, 5.0)
    for t in (0.1, 0.9): P.sake(t, (-0.12, -0.32, 0.35), (0.12, -0.32, 0.35))
    P.glava(0.1, kim=14); P.glava(0.4, kim=18, okret=5); P.glava(0.7, kim=14, okret=-5); P.glava(0.9, kim=14)
    lik3_lice.obrve(P.rig, 0.4, 0.2, kadar=P.f(0.5)); lik3_lice.pogled(P.rig, 0, -0.5, kadar=P.f(0.2))
    pa = c.kutija("PA_Dokument", (0.21, 0.29, 0.005), (0, 0, 0), (1, 1, 0.97)); AN.A182b_u_saci(k, pa, 1, P.k1, ruka="L"); c.kamera(dist=2.8, kut=45)


@anim("A133")
def _(c):
    stol, k, vrh, sr = za_stolom(c); P = c.P(k, 6, 4.0); p0 = V(sr[0], sr[1] + 0.12, vrh + 0.02)
    for i in range(3):
        a = 0.12 + i * 0.26; P.saka(a, "R", svijet=p0 + V(0.09, 0, 0.0)); P.saka(a + 0.1, "R", svijet=p0 + V(0.0, 0, 0.12)); P.saka(a + 0.2, "R", svijet=p0 + V(-0.09, 0, 0.0))
        st = c.kutija("PA_List_%d" % i, (0.2, 0.28, 0.002), (0, 0, 0), (1, 1, 0.97), ishodiste=(-0.5, 0, 0)); st.location = p0 + V(0, 0, -0.012 + 0.002 * i)
        for f, r in ((1, 0), (P.f(a), 0), (P.f(a + 0.1), 90), (P.f(a + 0.2), 178), (P.f(0.98), 178)): st.rotation_euler.y = rad(-r); st.keyframe_insert("rotation_euler", frame=f)
    P.glava(0.1, kim=22); P.glava(0.9, kim=22); c.kamera(dist=2.8, kut=50)


@anim("A134")
def _(c):
    k = c.lik(); c.uredjaj(); P = c.P(k, 6, 5.0); uho = c.oci(k) + V(0.1, 0.05, -0.05)
    P.saka(0.15, "L", svijet=uho); P.saka(0.85, "L", svijet=uho); P.glava(0.2, nagni=-8)
    gesta_govora(P, 0.25, 0.8, "R", 34); govor(P.rig, P.f(0.25), P.f(0.8), seed=34)
    tel = bpy.data.objects.get("EK_Telefon") or [o for o in c.scn.objects if o.instance_collection and "Telefon" in o.instance_collection.name][0]
    AN.A182b_u_saci(k, tel, 1, P.k1, ruka="L")


def mobitel_horiz(c, k, f0, f1, kut=90):
    s_mobitelom(c, k); P = c.P(k, f0, (f1 - f0) / 24.0)
    for t in (0.15, 0.85): P.sake(t, (0.08, -0.45, 0.6), (-0.08, -0.45, 0.6))
    P.glava(0.15, kim=-4); P.glava(0.85, kim=-4); return P


@anim("A135")
def _(c):
    k = c.lik(); P = mobitel_horiz(c, k, 6, c.s(4.0)); P.saka(0.5, "R", (-0.06, -0.45, 0.62)); P.saka(0.55, "R", (-0.08, -0.45, 0.6))
    lik3_lice.namigni(P.rig, P.f(0.48), strana="L", trajanje=0.3, osmijeh=False); P.lice(0.6, "veseo")


@anim("A136")
def _(c):
    k = c.lik(); P = mobitel_horiz(c, k, 6, c.s(6.0))
    for t, o in ((0.3, 25), (0.55, -25), (0.75, 0)): P.tijelo(t, okret=o); P.glava(t, kim=-4)


@anim("A137")
def _(c):
    c.lik(); s_mobitelom(c); AN.A01_disi(c.L, 1, 4.0, seed=137); P = c.P(c.L, 8, 3.0, lice=False)
    rig = c.rig(); c.scn.frame_set(8); AN._osvjezi(); s0 = rig.pose.bones["IK_saka_R"].head.copy()
    for i in range(4):
        a = 0.12 + i * 0.2; P.saka(a, "R", svijet=rig.matrix_world @ (s0 + V(0, 0, 0.0))); P.saka(a + 0.1, "R", svijet=rig.matrix_world @ (s0 + V(0, 0, 0.06)))


@anim("A138")
def _(c):
    k = c.lik(); s_mobitelom(c); P = c.P(k, 8, 3.0)
    P.sake(0.35, (0.08, -0.4, 0.55), (-0.08, -0.4, 0.55)); P.sake(0.7, (0.08, -0.4, 0.55), (-0.08, -0.4, 0.55)); P.lice(0.5, "veseo")


@anim("A139")
def _(c):
    c.lik(); c.uredjaj(); f = AN.A08a_vadi_mobitel(c.L, 6); f = AN.A08b_spremi_mobitel(c.L, f + 20)


def laptop(c, xy, vrh):
    """baza 32x22 cm; ekran (šarka na strani dalje od korisnika, korisnik je na +y strani): rot x 0 = uspravno,
    +15 = otvoren, -90 = zatvoren"""
    lp = bpy.data.objects.new("PA_Laptop", None); c.scn.collection.objects.link(lp); lp.location = V(xy[0], xy[1], vrh + 0.001)
    c.kutija("PA_Laptop_Baza", (0.32, 0.22, 0.015), (0, 0, 0.008), (0.6, 0.62, 0.66)).parent = lp
    po = c.kutija("PA_Laptop_Ekran", (0.32, 0.012, 0.21), (0, 0, 0), (0.6, 0.62, 0.66), ishodiste=(0, 0, -0.5)); po.parent = lp; po.location = V(0, -0.105, 0.017)
    c.kutija("PA_Laptop_Slika", (0.29, 0.002, 0.18), (0, 0.008, 0.105), (0.3, 0.6, 0.9)).parent = po
    return lp, po


@anim("A140", "A141")
def _(c):
    stol, k, vrh, sr = za_stolom(c); lp, po = laptop(c, (sr[0], sr[1] + 0.12), vrh); P = c.P(k, 6, 4.0)
    otv = c.sifra == "A140"
    a, b = (-90, 15) if otv else (15, -90)
    for f, r in ((1, a), (P.f(0.25), a), (P.f(0.55), b), (P.f(0.8), b), (P.k1 - 2, a)): po.rotation_euler.x = rad(r); po.keyframe_insert("rotation_euler", frame=f)
    c.scn.frame_set(P.f(0.25)); AN._osvjezi(); vr = po.matrix_world @ V(0, 0, 0.21)
    c.scn.frame_set(P.f(0.55)); AN._osvjezi(); vr2 = po.matrix_world @ V(0, 0, 0.21)
    P.saka(0.25, "R", svijet=vr + V(-0.05, 0, 0.01)); P.saka(0.25, "L", svijet=vr + V(0.05, 0, 0.01))
    P.saka(0.55, "R", svijet=vr2 + V(-0.05, 0, 0.01)); P.saka(0.55, "L", svijet=vr2 + V(0.05, 0, 0.01)); P.glava(0.4, kim=15); c.kamera(dist=2.8, kut=45)


@anim("A142")
def _(c):
    kl = c.kit("KO", "KO_Klupa", (0, 0, 0)); k1 = c.lik(100, (-0.5, -0.6)); k2 = c.lik(127, (0.5, -0.6))
    AN.A04_sjedni(k1, kl, 1); AN.A04_sjedni(k2, kl, 2)
    for k in (k1, k2): AN._ruke_uz_tijelo(k, naprijed=0.25)
    lp, po = laptop(c, (0, 0, 0), 0); po.rotation_euler.x = rad(15)
    s_ = 1 if (k1.matrix_world.to_3x3() @ V(1, 0, 0)).dot(k2.matrix_world.translation - k1.matrix_world.translation) > 0 else -1
    P1 = c.P(k1, 6, 5.0); P2 = c.P(k2, 6, 5.0)
    for t in (0.05, 0.95): P1.sake(t, (-0.12, -0.3, 0.2), (0.12, -0.3, 0.2))
    for t in (0.35, 0.7): P1.tijelo(t, okret=s_ * 25); P1.sake(t, (-0.12, -0.3, 0.2), (0.12, -0.3, 0.2)); P1.glava(t, okret=s_ * 30)
    P1.pogled_u(0.1, ispred(c, k1, 0.3, -0.35)); P1.pogled_u(0.4, c.oci(k2)); P1.lice(0.4, "veseo")
    for t in (0.35, 0.7): P2.glava(t, okret=-s_ * 30, kim=15)
    P2.tijelo(0.4, strana=-s_ * 6); P2.lice(0.5, "iznenadjen")
    rig = AN.rig_od(k1); b = rig.data.bones["tijelo"]
    for f in range(1, P1.k1 + 1):
        c.scn.frame_set(f); AN._osvjezi()
        sL = rig.matrix_world @ rig.pose.bones["IK_saka_L"].head; sR = rig.matrix_world @ rig.pose.bones["IK_saka_R"].head
        M = rig.matrix_world @ rig.pose.bones["tijelo"].matrix @ b.matrix_local.inverted()
        fwd = M.to_3x3() @ V(0, -1, 0)
        lp.location = (sL + sR) / 2 + V(0, 0, 0.01); lp.rotation_euler = (0, 0, math.atan2(fwd.x, -fwd.y))
        lp.keyframe_insert("location", frame=f); lp.keyframe_insert("rotation_euler", frame=f)
    c.kamera(dist=3.0)


def ploca(c, x=0.6, y=-0.3):
    c.kutija("PA_Ploca", (1.6, 0.04, 0.9), (x, y, 1.35), (0.97, 0.97, 0.97))
    for xx in (x - 0.8, x + 0.8): c.kutija("PA_PlocaNoga_%.1f" % xx, (0.04, 0.04, 0.9), (xx, y + 0.03, 0.45), (0.5, 0.5, 0.52))


@anim("A143")
def _(c):
    ploca(c, x=0.0, y=0.75); k = c.lik(100, (0.75, 0.2), kut=0)
    publ = [c.lik(b, (x, -2.0), kut=180) for b, x in ((127, -0.2), (107, 0.8))]
    c.gleda[k.name] = (publ[0].matrix_world.translation + publ[1].matrix_world.translation) / 2 + V(0, 0, 0.85)
    P = c.P(k, 6, 6.0); tocka = V(0.1, 0.72, 1.45)
    for t in (0.22, 0.34):
        P.tijelo(t, okret=-35, ruke=False); P.saka(t, "R", svijet=tocka); P.glava(t, okret=-70); P.pogled_u(t, tocka)
    gesta_govora(P, 0.45, 0.88, "R", 43); govor(P.rig, P.f(0.1), P.f(0.88), seed=43); P.pogled_u(0.45, c.gleda[k.name])
    for i, pk in enumerate(publ):
        AN.A01_disi(pk, 1, 7.0, seed=430 + i); lik3_lice.pogled_u(AN.rig_od(pk), c.oci(k), kadar=1); AN.A57_kimni(pk, c.s(4.0 + i * 0.6), puta=2)
    c.kamera(cilj=V(0.3, -0.9, 0.9), dist=5.8, kut=-65, vis=1.4)


@anim("A144")
def _(c):
    ploca(c, x=0.3, y=-0.35); k = c.lik(100, (0.3, 0.2), kut=0); P = c.P(k, 6, 5.0)
    ma = c.kutija("PA_Marker", (0.015, 0.015, 0.11), (0, 0, 0), (0.15, 0.3, 0.8))
    for i in range(10): P.saka(0.15 + i * 0.07, "R", svijet=V(0.05 + 0.04 * i, -0.31, 1.45 + 0.05 * math.sin(i * 1.9)))
    P.pogled_u(0.15, V(0.1, -0.33, 1.45)); P.pogled_u(0.85, V(0.4, -0.33, 1.45))
    P.tijelo(0.15, naprijed=4); P.tijelo(0.85, naprijed=4); P.glava(0.3, kim=-5)
    AN.A182b_u_saci(k, ma, 1, P.k1, ruka="R", smjer=V(0, -1, 0)); c.kamera(cilj=V(0.3, -0.05, 1.0), dist=3.6, kut=75)


@anim("A145")
def _(c):
    k = c.lik(); P = c.P(k, 6, 5.0); gl = c.oci(k)
    lu = c.kutija("PA_Slusalice_Luk", (0.36, 0.03, 0.03), (0, 0, 0), (0.15, 0.15, 0.15))
    P.saka(0.15, "R", (0, -0.2, 0.2)); P.saka(0.3, "R", svijet=gl + V(-0.14, 0.05, 0.03)); P.saka(0.3, "L", svijet=gl + V(0.14, 0.05, 0.03))
    P.saka(0.45, "R", (0, 0, 0)); P.saka(0.45, "L", (0, 0, 0))
    for t in (0.5, 0.58, 0.66, 0.74): P.glava(t, kim=6 if t in (0.5, 0.66) else -2, nagni=4)
    P.lice(0.55, "veseo"); P.saka(0.8, "R", svijet=gl + V(-0.14, 0.05, 0.03)); P.saka(0.8, "L", svijet=gl + V(0.14, 0.05, 0.03))
    rig = AN.rig_od(k)
    for f in range(1, P.k1 + 1, 2):
        c.scn.frame_set(f); AN._osvjezi()
        if P.f(0.3) <= f <= P.f(0.8): lu.location = rig.matrix_world @ (rig.pose.bones["glava"].tail) + V(0, 0.02, 0.0)
        else:
            s_ = rig.matrix_world @ rig.pose.bones["IK_saka_R"].head; lu.location = s_ + V(0.12, 0, 0)
        lu.keyframe_insert("location", frame=f)


# ======================= Paket I - rad i fizičke aktivnosti =======================
def kutija_nosi(c, k, f0, f1, kt):
    drzi_ispred(c, k, f0, f1, (-0.2, -0.4, 0.22), (0.2, -0.4, 0.22)); predmet_u_rukama(c, k, kt, f0, f1, dz=0.0)


@anim("A146")
def _(c):
    kt = c.kutija("PA_Kutija", (0.36, 0.28, 0.26), (0, 0, 0), (0.7, 0.55, 0.35))
    k = c.lik(100, (-1.3, 0), kut=90); p0, p1 = V(-1.3, 0, 0), V(1.3, 0, 0)
    f = AN.A02_hoda(k, [p0, p1], 1, njihanje_ruku=0.0, brzina=0.85); f = AN.A20_okreni_se(k, p0, f + 1, trajanje=0.6)
    f = AN.A02_hoda(k, [p1, p0], f + 1, njihanje_ruku=0.0, brzina=0.85); f = AN.A20_okreni_se(k, p1, f + 1, trajanje=0.6)
    kutija_nosi(c, k, 1, f, kt); c.kamera(cilj=V(0, 0, 0.55), dist=4.6)


@anim("A147", "A148")
def _(c):
    k = c.lik(); kt = c.kutija("PA_Kutija", (0.36, 0.28, 0.26), (0, -0.42, 0.131), (0.7, 0.55, 0.35))
    P = c.P(k, 6, 6.0); pod = kt.location.copy()
    for t in (0.2, 0.8):
        P.tijelo(t, dz=-0.35, naprijed=35); P.saka(t, "L", svijet=pod + V(0.19, 0, 0.02)); P.saka(t, "R", svijet=pod + V(-0.19, 0, 0.02)); P.pogled_u(t, pod)
    for t in (0.4, 0.6): P.tijelo(t, naprijed=4); P.sake(t, (-0.2, -0.4, 0.22), (0.2, -0.4, 0.22))
    P.lice(0.25, "ljut"); P.lice(0.45, "zadovoljan")
    kt.keyframe_insert("location", frame=1); kt.keyframe_insert("location", frame=P.f(0.2))
    predmet_u_rukama(c, k, kt, P.f(0.2) + 1, P.f(0.8) - 1); kt.location = pod; kt.keyframe_insert("location", frame=P.f(0.8))
    if c.sifra == "A148": c.pomak = P.f(0.5)                    # počinje s kutijom u rukama, odloži je
    c.kamera(dist=3.4, kut=55)


@anim("A149", "A150")
def _(c):
    h = polica(c, 1.25); k = c.lik(100, (0, 0.1)); pr = c.kutija("PA_Predmet", (0.12, 0.1, 0.16), (0.15, -0.45, h + 0.096), (0.3, 0.6, 0.4))
    P = c.P(k, 6, 4.0); gore = pr.location.copy()
    for t in (0.3, 0.8): P.saka(t, "R", svijet=gore); P.tijelo(t, naprijed=-4); P.glava(t, kim=-12); P.pogled_u(t, gore)
    P.saka(0.55, "R", (0.0, -0.35, 0.28)); P.pogled_u(0.55, ispred(c, k, 0.3, -0.3))
    drzi_predmet(c, k, pr, P.f(0.3), P.f(0.8), "R", smjer=V(0, 0, 1))
    if c.sifra == "A150": c.pomak = P.f(0.55)                    # počinje s predmetom u ruci, stavi ga na policu
    c.kamera(cilj=V(0, -0.2, 0.9), dist=3.4, kut=35)


def kolica_ducan(c):
    ko = bpy.data.objects.new("PA_Kolica", None); c.scn.collection.objects.link(ko)
    c.kutija("PA_Kolica_Kosara", (0.5, 0.75, 0.45), (0, -0.475, 0.55), (0.65, 0.65, 0.7)).parent = ko
    c.kutija("PA_Kolica_Rucka", (0.55, 0.04, 0.04), (0, 0.0, 0.95), (0.85, 0.2, 0.2)).parent = ko
    for i, (x, y) in enumerate(((-0.22, -0.1), (0.22, -0.1), (-0.22, -0.8), (0.22, -0.8))):
        c.valjak("PA_Kolica_Kotac_%d" % i, 0.06, 0.03, (x, y, 0.061), (0.1, 0.1, 0.1), os_="X").parent = ko
    return ko


@anim("A151", "A152")
def _(c):
    ko = kolica_ducan(c); gura = c.sifra == "A151"
    y0, y1 = (0.6, -1.0) if gura else (-0.6, 1.0)
    k = c.lik(100, (0, y0), kut=0 if gura else 180); t = lambda y: V(0, y, 0)
    f = AN.A02_hoda(k, [t(y0), t(y1)], 1, njihanje_ruku=0.0, brzina=0.85 if gura else 0.7); f = AN.A20_okreni_se(k, t(y0), f + 1, trajanje=1.4)
    f = AN.A02_hoda(k, [t(y1), t(y0)], f + 1, njihanje_ruku=0.0, brzina=0.85 if gura else 0.7); f = AN.A20_okreni_se(k, t(y1), f + 1, trajanje=1.4)
    if gura: vozi_uz(c, k, ko, 1, f, Matrix.Translation(V(0, -0.32, 0)), ruke=[("L", (0.2, 0, 0.95)), ("R", (-0.2, 0, 0.95))])
    else: vozi_uz(c, k, ko, 1, f, Matrix.Translation(V(0, 0.3, 0)) @ Matrix.Rotation(math.pi, 4, "Z"), ruke=[("R", (0.12, 0, 0.95))])
    c.kamera(cilj=V(0, -0.1, 0.55), dist=5.0, kut=75)


def alat_rad(c, sifra, alat_dim, boja, ciljevi, traj=4.0, naprijed=15, dz=-0.05, lijeva=None, smjer=V(0, 0, -1), kut_kam=None):
    k = c.lik(); P = c.P(k, 6, traj); al = c.kutija("PA_Alat", alat_dim, (0, 0, 0), boja)
    n = len(ciljevi)
    for i, w in enumerate(ciljevi): P.saka(0.12 + 0.76 * i / (n - 1), "R", svijet=w)
    P.tijelo(0.12, naprijed=naprijed, dz=dz); P.tijelo(0.88, naprijed=naprijed, dz=dz)
    if lijeva: P.saka(0.12, "L", svijet=lijeva); P.saka(0.88, "L", svijet=lijeva)
    AN.A182b_u_saci(k, al, 1, P.k1, ruka="R", smjer=smjer); P.pogled_u(0.3, ciljevi[len(ciljevi) // 3]); P.pogled_u(0.7, ciljevi[2 * len(ciljevi) // 3])
    c.kamera(dist=3.2, kut=kut_kam if kut_kam is not None else getattr(c, "kut_kam", 45)); return k, P, al


@anim("A153")
def _(c):
    w = [V(-0.25 + (0.35 if i % 2 else 0), -0.5, 0.75) for i in range(9)]
    k, P, al = alat_rad(c, "A153", (0.03, 0.03, 1.0), (0.6, 0.45, 0.25), w, naprijed=20)
    P.saka(0.12, "L", (0.1, -0.35, 0.5)); P.saka(0.88, "L", (0.1, -0.35, 0.5))
    me = c.kutija("PA_Metla", (0.3, 0.06, 0.08), (0, 0, 0), (0.8, 0.7, 0.3)); me.parent = al; me.location = V(0, 0, -0.46)


@anim("A154")
def _(c):
    pu, h = pult(c); w = [V(-0.2 + 0.05 * i, -0.62 + (0.06 if i % 2 else -0.06), h + 0.02) for i in range(9)]
    k, P, al = alat_rad(c, "A154", (0.12, 0.08, 0.01), (0.3, 0.6, 0.85), w, naprijed=22)


@anim("A155")
def _(c):
    c.kut_kam = 85; c.kutija("PA_Prozor", (1.2, 0.03, 1.0), (0, -0.55, 1.3), (0.6, 0.75, 0.85))
    w = [V(0.3 * math.cos(i * 1.2), -0.5, 1.35 + 0.25 * math.sin(i * 1.2)) for i in range(10)]
    alat_rad(c, "A155", (0.12, 0.02, 0.08), (0.95, 0.85, 0.2), w, naprijed=-4, dz=0.01, smjer=V(0, -1, 0))


@anim("A156")
def _(c):
    pu, h = pult(c); w = [V(-0.05, -0.6, h + (0.25 if i % 2 == 0 else 0.07)) for i in range(9)]
    k, P, al = alat_rad(c, "A156", (0.03, 0.03, 0.28), (0.5, 0.35, 0.2), w, naprijed=18, lijeva=V(0.12, -0.6, h + 0.05), smjer=V(0, -1, 0))
    c.kutija("PA_Daska", (0.4, 0.2, 0.03), (0, -0.62, h + 0.016), (0.75, 0.55, 0.3))


@anim("A157")
def _(c):
    pu, h = pult(c); w = [V(-0.12 + (0.2 if i % 2 else 0), -0.62, h + 0.12) for i in range(10)]
    alat_rad(c, "A157", (0.35, 0.01, 0.08), (0.75, 0.75, 0.78), w, naprijed=20, lijeva=V(0.18, -0.6, h + 0.05), smjer=V(0, -1, 0))
    c.kutija("PA_Daska", (0.6, 0.2, 0.03), (0, -0.62, h + 0.016), (0.75, 0.55, 0.3))


def zid_alat(c): c.kut_kam = 85; c.kutija("PA_Zid", (2.0, 0.1, 2.0), (0, -0.6, 1.0), (0.85, 0.82, 0.78))


@anim("A158", "A159")
def _(c):
    zid_alat(c); w = []
    for i in range(10):
        a = i * 0.9; w.append(V(-0.05 + 0.02 * math.cos(a), -0.45, 1.1 + 0.02 * math.sin(a)))
    k, P, al = alat_rad(c, c.sifra, (0.02, 0.14, 0.02) if c.sifra == "A158" else (0.03, 0.2, 0.01), (0.9, 0.3, 0.1) if c.sifra == "A158" else (0.7, 0.7, 0.72), w, naprijed=0, dz=0.0, smjer=V(0, -1, 0))
    for i in range(10):
        al.rotation_euler.y = rad(i * 60); al.keyframe_insert("rotation_euler", index=1, frame=P.f(0.12 + 0.76 * i / 9))


@anim("A160")
def _(c):
    zid_alat(c); w = [V(-0.05, -0.38 - (0.05 * min(i, 6) / 6), 1.15) for i in range(10)]
    k, P, al = alat_rad(c, "A160", (0.08, 0.22, 0.2), (0.2, 0.45, 0.8), w, naprijed=6, dz=0.0, lijeva=V(0.05, -0.4, 1.1), smjer=V(0, -1, 0))


@anim("A161", "A162")
def _(c):
    zid_alat(c); w = [V(-0.3 + 0.07 * i, -0.47, 1.4 - (0.35 if i % 2 else 0)) for i in range(10)]
    dim = (0.02, 0.02, 0.2) if c.sifra == "A161" else (0.03, 0.03, 0.35)
    k, P, al = alat_rad(c, c.sifra, dim, (0.9, 0.3, 0.3), w, naprijed=0, dz=0.0, smjer=V(0, -1, 0.3))
    if c.sifra == "A162": c.valjak("PA_Valjak", 0.03, 0.18, (0, 0, 0), (0.95, 0.9, 0.8), os_="X").parent = al


@anim("A163")
def _(c):
    pu, h = pult(c); k = c.lik(); P = c.P(k, 6, 4.0); m = c.kutija("PA_Metar", (0.06, 0.03, 0.06), (0, 0, 0), (0.95, 0.8, 0.1))
    tr = c.kutija("PA_MetarTraka", (0.02, 0.002, 1.0), (0, 0, 0), (0.95, 0.9, 0.3), ishodiste=(-0.5, 0, 0))
    P.saka(0.2, "L", svijet=V(0.25, -0.62, h + 0.03)); P.saka(0.2, "R", svijet=V(0.2, -0.62, h + 0.03))
    P.saka(0.5, "R", svijet=V(-0.3, -0.62, h + 0.03)); P.saka(0.7, "R", svijet=V(-0.3, -0.62, h + 0.03)); P.saka(0.85, "R", svijet=V(0.2, -0.62, h + 0.03))
    P.saka(0.85, "L", svijet=V(0.25, -0.62, h + 0.03)); P.tijelo(0.3, naprijed=20); P.tijelo(0.75, naprijed=20); P.glava(0.5, kim=20, okret=15)
    AN.A182b_u_saci(k, m, 1, P.k1, ruka="R")
    tr.location = V(0.25, -0.62, h + 0.03); tr.rotation_euler.y = rad(-90)
    for f, s_ in ((1, 0.01), (P.f(0.2), 0.01), (P.f(0.5), 0.55), (P.f(0.7), 0.55), (P.f(0.85), 0.01)): tr.scale.z = s_; tr.keyframe_insert("scale", frame=f)
    c.kamera(dist=2.8, kut=40)


@anim("A164")
def _(c):
    c.kutija("PA_Zemlja", (1.0, 1.0, 0.04), (0, -0.8, 0.021), (0.4, 0.28, 0.15))
    k = c.lik(); P = c.P(k, 6, 5.0); lo = c.kutija("PA_Lopata", (0.03, 0.03, 1.1), (0, 0, 0), (0.55, 0.4, 0.2))
    for i in range(2):
        a = 0.12 + i * 0.4
        P.saka(a, "R", svijet=V(-0.05, -0.55, 0.55)); P.saka(a, "L", svijet=V(-0.05, -0.45, 0.85)); P.tijelo(a, naprijed=25, dz=-0.1)
        P.stopalo(a + 0.07, "R", (0, -0.2, 0.1)); P.stopalo(a + 0.12, "R", (0, 0, 0))
        P.saka(a + 0.2, "R", svijet=V(0.25, -0.3, 0.7)); P.saka(a + 0.2, "L", svijet=V(0.05, -0.35, 0.95)); P.tijelo(a + 0.2, naprijed=10, okret=20)
        P.saka(a + 0.32, "R", svijet=V(-0.05, -0.55, 0.55)); P.saka(a + 0.32, "L", svijet=V(-0.05, -0.45, 0.85)); P.tijelo(a + 0.32, naprijed=25, dz=-0.1)
    AN.A182b_u_saci(k, lo, 1, P.k1, ruka="L", smjer=V(0, -0.4, -1)); c.kamera(dist=3.6, kut=55)


@anim("A165")
def _(c):
    bi = c.valjak("PA_Lonac", 0.13, 0.2, (0.05, -0.65, 0.1), (0.75, 0.4, 0.25)); c.kugla("PA_Biljka", 0.15, (0.05, -0.65, 0.32), (0.3, 0.65, 0.3))
    k = c.lik(); P = c.P(k, 6, 4.0); kn = c.kutija("PA_Kantica", (0.12, 0.25, 0.15), (0, 0, 0), (0.3, 0.6, 0.4))
    P.saka(0.1, "R", (0, -0.15, 0.2)); P.saka(0.35, "R", svijet=V(-0.05, -0.4, 0.62)); P.saka(0.7, "R", svijet=V(-0.05, -0.4, 0.62)); P.saka(0.88, "R", (0, -0.15, 0.2))
    P.tijelo(0.35, naprijed=20); P.tijelo(0.7, naprijed=20); P.glava(0.5, kim=25)
    AN.A182b_u_saci(k, kn, 1, P.k1, ruka="R", smjer=V(0, 0, -1))
    for f, r in ((1, 0), (P.f(0.35), 0), (P.f(0.45), 40), (P.f(0.65), 40), (P.f(0.75), 0)): kn.rotation_euler.x = rad(r); kn.keyframe_insert("rotation_euler", index=0, frame=f)


@anim("A166")
def _(c):
    c.kutija("PA_Zemlja", (1.0, 1.0, 0.04), (0, -0.6, 0.021), (0.4, 0.28, 0.15)); k = c.lik(100, (0, 0.05))
    bi = c.kugla("PA_Sadnica", 0.06, (0, 0, 0), (0.3, 0.65, 0.3)); P = c.P(k, 6, 5.0)
    P.tijelo(0.25, dz=-0.55, naprijed=35); P.sake(0.25, (0.05, -0.5, -0.1), (-0.05, -0.5, -0.1))
    for t in (0.4, 0.55): P.tijelo(t, dz=-0.55, naprijed=40); P.sake(t, (0.12, -0.55, -0.2), (-0.12, -0.55, -0.2))
    P.tijelo(0.7, dz=-0.55, naprijed=40); P.sake(0.7, (0.1, -0.5, -0.1), (-0.1, -0.5, -0.1)); P.tijelo(0.85, dz=0, naprijed=0); P.lice(0.75, "zadovoljan")
    predmet_u_rukama(c, k, bi, 1, P.f(0.55), dz=0.04); P.pogled_u(0.4, V(0, -0.5, 0)); c.kamera(dist=3.2, kut=45)


@anim("A167")
def _(c):
    c.valjak("PA_Deblo", 0.08, 1.4, (0.3, -0.7, 0.7), (0.45, 0.3, 0.2)); c.kugla("PA_Krosnja", 0.55, (0.3, -0.7, 1.75), (0.3, 0.6, 0.3))
    pl = c.kugla("PA_Plod", 0.04, (0.05, -0.4, 1.55), (0.9, 0.2, 0.15)); pl.keyframe_insert("location", frame=1)
    ko = c.kutija("PA_Kosara", (0.3, 0.22, 0.18), (-0.35, -0.2, 0.09), (0.7, 0.55, 0.3))
    k = c.lik(); P = c.P(k, 6, 4.0)
    P.saka(0.3, "R", svijet=pl.location); P.tijelo(0.3, naprijed=-6, dz=0.03); P.glava(0.3, kim=-25); P.stopalo(0.3, "L", (0, 0, 0.03)); P.stopalo(0.3, "R", (0, 0, 0.03))
    P.saka(0.6, "R", svijet=ko.location + V(0, 0, 0.2)); P.tijelo(0.6, naprijed=30, dz=-0.1, okret=-15); P.lice(0.65, "veseo")
    pl.keyframe_insert("location", frame=P.f(0.3)); AN.A182b_u_saci(k, pl, P.f(0.3) + 1, P.f(0.6), ruka="R")
    pl.location = ko.location + V(0, 0, 0.1); pl.keyframe_insert("location", frame=P.f(0.6) + 1)
    P.pogled_u(0.25, V(0.05, -0.4, 1.55)); P.pogled_u(0.6, ko.location); c.kamera(dist=3.6, kut=60)


@anim("A168")
def _(c):
    stol, st, k, rac = sjedi_za_stolom_ured(c); AN.A01_disi(k, 1, 6.0, seed=168); AN.A17_tipkaj_racunalo(k, 1, 2.5)
    pa = c.kutija("PA_Papir", (0.21, 0.29, 0.002), (0.3, -0.25, vrh_stola(c, k) + 0.004), (1, 1, 0.97))
    P = c.P(k, c.s(3.0), 2.5, lice=False); P.saka(0.4, "L", svijet=pa.location + V(0, 0, 0.03)); P.glava(0.4, okret=25, kim=15)
    c.kamera(dist=2.8, kut=40)


def blagajna(c):
    pu = c.kutija("PA_Pult", (1.2, 0.6, 0.95), (0, -0.3, 0.475), (0.7, 0.6, 0.5))
    c.kutija("PA_Blagajna", (0.3, 0.25, 0.15), (-0.25, -0.15, 1.03), (0.3, 0.3, 0.32))
    return 0.95


@anim("A169", "A170", "A171", "A172")
def _(c):
    h = blagajna(c); k1 = c.lik(100, (0, -0.95), kut=180); k2 = c.lik(127, (0, 0.55), kut=0)
    c.gleda[k1.name] = k2; c.gleda[k2.name] = k1
    P1 = c.P(k1, 6, 5.0); P2 = c.P(k2, 6, 5.0); s = c.sifra
    pr = c.kutija("PA_Proizvod", (0.12, 0.08, 0.15), (0.2, -0.1, h + 0.076), (0.3, 0.6, 0.85)); poc = pr.location.copy()
    m = V(0, -0.15, h + 0.25); citac = V(-0.25, -0.12, h + 0.17)
    if s == "A169":
        sk = V(-0.05, -0.2, h + 0.14)
        P1.saka(0.2, "L", svijet=poc); P1.saka(0.4, "L", svijet=sk); P1.saka(0.6, "L", svijet=sk); P1.saka(0.8, "L", svijet=poc)
        P1.saka(0.45, "R", svijet=citac + V(0, 0, 0.05)); P1.saka(0.52, "R", svijet=citac); P1.saka(0.62, "R", (0, 0, 0))
        P1.pogled_u(0.2, poc); P1.pogled_u(0.45, citac); P1.glava(0.4, kim=18); P1.pogled_u(0.8, poc)
        drzi_predmet(c, k1, pr, P1.f(0.2), P1.f(0.8), "L")
    elif s == "A170":
        vr = c.kutija("PA_Vrecica", (0.3, 0.15, 0.3), (-0.3, -0.1, h + 0.151), (0.95, 0.95, 0.9))
        P1.saka(0.2, "L", svijet=poc); P1.saka(0.45, "L", svijet=vr.location + V(0, 0, 0.22)); P1.saka(0.45, "R", svijet=vr.location + V(-0.16, 0, 0.12))
        P1.saka(0.6, "L", svijet=vr.location + V(0, 0, 0.1)); P1.glava(0.4, kim=20); P1.pogled_u(0.2, poc); P1.pogled_u(0.45, vr.location)
        drzi_predmet(c, k1, pr, P1.f(0.2), P1.f(0.6), "L", kamo=vr.location)
    elif s == "A171":
        P1.saka(0.15, "R", svijet=poc); P1.pogled_u(0.15, poc); P1.saka(0.33, "R", svijet=m); P1.saka(0.42, "R", svijet=m); P1.saka(0.6, "R", (0, 0, 0))
        P2.saka(0.36, "L", svijet=m); P2.saka(0.45, "L", svijet=m); P2.saka(0.7, "L", (0, -0.1, 0.15)); P2.pogled_u(0.5, m)
        P1.lice(0.3, "veseo"); P2.lice(0.5, "zadovoljan")
        drzi_predmet(c, k1, pr, P1.f(0.15), P1.f(0.39), "R"); AN.A182b_u_saci(k2, pr, P1.f(0.39) + 1, P2.k1, ruka="L")
    else:
        kar = c.kutija("PA_Kartica", (0.085, 0.054, 0.003), (0, 0, 0), (0.2, 0.4, 0.85))
        for t in (0.32, 0.4, 0.78, 0.84): P2.saka(t, "R", svijet=m)
        for t in (0.35, 0.42, 0.76, 0.82): P1.saka(t, "L", svijet=m)
        P1.saka(0.58, "L", svijet=citac); P1.saka(0.65, "L", svijet=citac); P1.pogled_u(0.6, citac); P2.saka(0.6, "R", (0, 0, 0))
        P1.lice(0.3, "veseo"); P2.lice(0.5, "zadovoljan")
        AN.A182b_u_saci(k2, kar, 1, P2.f(0.38), ruka="R"); AN.A182b_u_saci(k1, kar, P2.f(0.38) + 1, P2.f(0.81), ruka="L"); AN.A182b_u_saci(k2, kar, P2.f(0.81) + 1, P2.k1, ruka="R")
    c.kamera(cilj=V(0, -0.2, 0.8), dist=4.0, kut=-80)


# ======================= Facijalni F01-F20 (krupni plan lica) =======================
def lice_plan(c, traj=3.0):
    k = c.lik(); AN.A01_disi(k, 1, traj + 0.6, seed=7)
    c.kamera(cilj=c.oci() - V(0, 0, 0.12), dist=1.5, lens=50, kz=c.oci().z)
    return k, c.P(k, 8, traj, lice=True)


def LI(P, t, usta=None, jac=1.0, obrve=None, kapci=None, pogled=None, glava=None):
    f = P.f(t); r = P.rig
    if usta: lik3_lice.usta(r, usta, jac, kadar=f)
    if obrve is not None: lik3_lice.obrve(r, obrve[0], obrve[1], kadar=f)
    if kapci is not None: lik3_lice.treptaj(r, kapci, kadar=f)
    if pogled is not None: lik3_lice.pogled(r, pogled[0], pogled[1], kadar=f)
    if glava: P.glava(t, **glava)


def izraz_drzi(c, ime, glava=None, traj=3.0):
    k, P = lice_plan(c, traj); P.lice(0.2, ime); P.lice(0.8, ime)
    if glava: P.glava(0.2, **glava); P.glava(0.8, **glava)
    lik3_lice.trepni(P.rig, P.f(0.5)) if hasattr(lik3_lice, "trepni") else None
    return P


@anim("F01")
def _(c):
    k, P = lice_plan(c, 3.0); P.lice(0.2, "neutralan"); P.lice(0.8, "neutralan"); LI(P, 0.4, pogled=(0.4, 0)); LI(P, 0.6, pogled=(-0.4, 0)); LI(P, 0.8, pogled=(0, 0))


@anim("F02")
def _(c): izraz_drzi(c, "veseo", dict(nagni=5))


@anim("F03")
def _(c): izraz_drzi(c, "zadovoljan", dict(kim=-5))


@anim("F04")
def _(c):
    P = izraz_drzi(c, "smijeh", dict(kim=-10))
    for i in range(5): P.glava(0.3 + i * 0.1, kim=-12 if i % 2 else -4)


@anim("F05")
def _(c): izraz_drzi(c, "tuzan", dict(kim=12))


@anim("F06")
def _(c): izraz_drzi(c, "iznenadjen", dict(kim=-8), traj=2.5)


@anim("F07")
def _(c): izraz_drzi(c, "ljut", dict(kim=6))


@anim("F08")
def _(c): izraz_drzi(c, "pospan", dict(kim=10, nagni=6), traj=3.5)


@anim("F09")
def _(c):
    k, P = lice_plan(c, 3.5); LI(P, 0.2, usta="ravna", jac=0.8, obrve=(0.3, -0.2), pogled=(0.6, 0.7), glava=dict(nagni=8, okret=8))
    LI(P, 0.8, usta="ravna", jac=0.8, obrve=(0.3, -0.2), pogled=(0.6, 0.7), glava=dict(nagni=8, okret=8))


@anim("F10")
def _(c):
    k, P = lice_plan(c, 3.0)
    lik3_lice.obrve(P.rig, 0.8, 0.0, strana="L", kadar=P.f(0.2)); lik3_lice.obrve(P.rig, -0.4, -0.3, strana="R", kadar=P.f(0.2))
    lik3_lice.obrve(P.rig, 0.8, 0.0, strana="L", kadar=P.f(0.8)); lik3_lice.obrve(P.rig, -0.4, -0.3, strana="R", kadar=P.f(0.8))
    LI(P, 0.2, usta="mala", glava=dict(nagni=12)); LI(P, 0.8, usta="mala", glava=dict(nagni=12)); LI(P, 0.5, pogled=(-0.4, 0.2))


@anim("F11")
def _(c):
    k, P = lice_plan(c, 3.0); P.lice(0.15, "iznenadjen"); LI(P, 0.35, usta="tuzna", jac=0.8, obrve=(-0.2, 0.6), kapci=0.3, glava=dict(kim=10))
    LI(P, 0.8, usta="tuzna", jac=0.8, obrve=(-0.2, 0.6), kapci=0.3, glava=dict(kim=12))


@anim("F12")
def _(c):
    k, P = lice_plan(c, 2.5); P.lice(0.15, "veseo"); lik3_lice.namigni(P.rig, P.f(0.4), strana="L", trajanje=14, osmijeh=0.8); P.glava(0.45, nagni=6)


@anim("F13")
def _(c):
    k, P = lice_plan(c, 3.0)
    for t in (0.2, 0.5, 0.62): lik3_lice.trepni(P.rig, P.f(t))


@anim("F14")
def _(c):
    k, P = lice_plan(c, 3.0); LI(P, 0.3, usta="o", jac=1.0, kapci=0.85, obrve=(0.5, 0.0), glava=dict(kim=-15)); LI(P, 0.55, usta="o", jac=1.0, kapci=0.9, glava=dict(kim=-12))
    LI(P, 0.75, usta="mala", kapci=0.4, glava=dict(kim=4))


@anim("F15")
def _(c):
    k, P = lice_plan(c, 2.5); P.lice(0.15, "neutralan")
    LI(P, 0.35, obrve=(1.0, 0.0)); LI(P, 0.65, obrve=(1.0, 0.0)); LI(P, 0.8, obrve=(0.0, 0.0))


@anim("F16")
def _(c):
    k, P = lice_plan(c, 2.5); LI(P, 0.2, usta="siroki", jac=0.8, obrve=(0.8, 0.9), kapci=-0.8, glava=dict(kim=-6)); P.tijelo(0.2, naprijed=-8, dy=0.06)
    for i in range(5): P.tijelo(0.3 + i * 0.1, naprijed=-8, dy=0.06, strana=1.5 if i % 2 else -1.5)
    LI(P, 0.8, usta="siroki", jac=0.8, obrve=(0.8, 0.9), kapci=-0.8)


@anim("F17")
def _(c): P = izraz_drzi(c, "zadovoljan", dict(kim=-14)); P.tijelo(0.2, naprijed=-6, dz=0.01); P.tijelo(0.8, naprijed=-6, dz=0.01)


@anim("F18")
def _(c):
    k, P = lice_plan(c, 4.0); LI(P, 0.2, usta="ravna", jac=1.0, kapci=0.45, obrve=(-0.2, 0.0), pogled=(0.5, -0.3), glava=dict(nagni=10))
    LI(P, 0.5, pogled=(-0.5, -0.3)); LI(P, 0.8, usta="ravna", jac=1.0, kapci=0.45, pogled=(0.0, -0.3), glava=dict(nagni=10))


@anim("F19")
def _(c):
    k, P = lice_plan(c, 3.0); LI(P, 0.2, usta="mala", jac=1.0, obrve=(-0.4, -0.5), kapci=0.25, pogled=(0, -0.4), glava=dict(kim=8))
    LI(P, 0.8, usta="mala", jac=1.0, obrve=(-0.4, -0.5), kapci=0.25, pogled=(0, -0.4), glava=dict(kim=8))


@anim("F20")
def _(c):
    k, P = lice_plan(c, 3.0); LI(P, 0.15, usta="tuzna", jac=0.5, obrve=(0.2, 0.6))
    P.tijelo(0.4, dz=0.02, naprijed=-6); LI(P, 0.4, usta="o", jac=0.6, kapci=0.9); P.tijelo(0.6, dz=-0.02, naprijed=4)
    P.lice(0.65, "zadovoljan"); P.lice(0.85, "zadovoljan")



# ======================= pomoćno za usklađivanje s Primjedbama (20. 12.) =======================
def drzi_predmet(c, k, o, fa, fb, ruka="R", smjer=None, kamo=None, od1=True):
    """predmet miruje do hvata (fa), u šaci je do fb, zatim stoji na kamo (ili na mjestu odakle je uzet)"""
    rest = o.location.copy()
    if od1: o.keyframe_insert("location", frame=1)
    if fa - 1 > 1: o.location = rest; o.keyframe_insert("location", frame=fa - 1)
    AN.A182b_u_saci(k, o, fa, fb, ruka=ruka, smjer=smjer)
    o.location = Vector(kamo) if kamo is not None else rest; o.keyframe_insert("location", frame=fb + 1)


def ispred(c, k, d=0.25, dz=-0.2):
    """točka ispred lica lika (d m naprijed, dz m ispod očiju)"""
    return c.oci(k) + (k.matrix_world.to_3x3() @ V(0, -1, 0)).normalized() * d + V(0, 0, dz)


def vozi_uz(c, k, o, f0, f1, M_off, ruke=()):
    """predmet o prati lika (okret samo oko z): o = lik @ M_off; ruke [(strana, točka u prostoru predmeta)]"""
    rig = AN.rig_od(k); prev = None
    for f in range(f0, f1 + 1):
        c.scn.frame_set(f); AN._osvjezi()
        Mw = k.matrix_world; t_ = Mw.translation
        fw = Mw.to_3x3() @ V(0, -1, 0); yaw = math.atan2(fw.x, -fw.y)
        M = Matrix.Translation(V(t_.x, t_.y, 0)) @ Matrix.Rotation(yaw, 4, "Z") @ M_off
        eu = M.to_euler("XYZ", prev) if prev is not None else M.to_euler(); prev = eu
        o.location = M.translation; o.rotation_euler = (0, 0, eu.z)
        o.keyframe_insert("location", frame=f); o.keyframe_insert("rotation_euler", frame=f)
        for x, p in ruke: AN._saka_na(rig, x, rig.matrix_world.inverted() @ (M @ Vector(p)), f)


# ---------------- 20. 12.: kutija i penjanje (EP14) ----------------
def kutije_penjanje(c, dvije=False):
    """903 donese kutiju (A147, A146, A148), popne se (A185), propne se (A187), siđe (A186); dvije=True: druga kutija
    na prednju polovicu prve, penje se dvaput. Petlja: kutije i lik se na kraju vrate na početak."""
    k = c.lik(903, (0.6, 0.4), kut=90); AN._mjere(k)
    K1 = c.kutija("PA_Kutija_1", (0.52, 0.40, 0.19), (-0.6, 0.4, 0.0), (0.62, 0.45, 0.28), ishodiste=(0, 0, -0.5))
    K2 = c.kutija("PA_Kutija_2", (0.26, 0.38, 0.20), (-0.6, -0.4, 0.0), (0.62, 0.45, 0.28), ishodiste=(0, 0, -0.5)) if dvije else None
    AN._osvjezi()
    for o in (K1, K2):
        if o: o.keyframe_insert("location", frame=1)
    B = V(0.0, 0.0, 0.0); S = V(-0.5, 0.0, 0.0)
    f = AN.A20_okreni_se(k, V(-0.6, 0.4, 0), 4, trajanje=0.4)
    f = AN.A02_hoda(k, [V(0.6, 0.4, 0), V(-0.1, 0.4, 0)], f + 1, brzina=1.2); f = AN.A20_okreni_se(k, K1.location, f + 1, trajanje=0.3)
    f = AN.A147_podigni_predmet(k, K1, f + 2); f0 = f
    f = AN.A20_okreni_se(k, S, f + 1, trajanje=0.5); f = AN.A02_hoda(k, [V(-0.1, 0.4, 0), S], f + 1, brzina=0.9, njihanje_ruku=0.0)
    f = AN.A20_okreni_se(k, V(1, 0, 0), f + 1, trajanje=0.4); AN.A146_nosi_predmet(k, K1, f0, f)
    f = AN.A148_spusti_predmet(k, K1, B, f + 1)
    if dvije:
        f = AN.A20_okreni_se(k, V(-0.6, -0.4, 0), f + 2, trajanje=0.5)
        f = AN.A02_hoda(k, [S, V(-0.6, -0.1, 0)], f + 1, brzina=1.0); f = AN.A20_okreni_se(k, K2.location, f + 1, trajanje=0.3)
        f = AN.A147_podigni_predmet(k, K2, f + 2); f0 = f
        f = AN.A20_okreni_se(k, S, f + 1, trajanje=0.5); f = AN.A02_hoda(k, [V(-0.6, -0.1, 0), S], f + 1, brzina=0.9, njihanje_ruku=0.0)
        f = AN.A20_okreni_se(k, V(1, 0, 0), f + 1, trajanje=0.4); AN.A146_nosi_predmet(k, K2, f0, f)
        f = AN.A148_spusti_predmet(k, K2, V(0.13, 0, 0.19), f + 1)
        f = AN.A185_penji_se_na(k, V(-0.13, 0, 0.19), f + 3, trajanje=1.4); f = AN.A185_penji_se_na(k, V(0.13, 0, 0.39), f + 2, trajanje=1.4)
    else:
        f = AN.A185_penji_se_na(k, V(0.0, 0, 0.19), f + 3)
    fs = f
    f = AN.A187_propni_se(k, f + 6, trajanje=0.35, do=f + 30)
    if not dvije: f = AN.A186_sidji_s(k, S, f + 6)
    c.pomak = None
    c.kamera(cilj=V(-0.1, 0, 0.6), dist=3.8, kut=35)
    return fs


@anim("A185")
def _(c): kutije_penjanje(c, dvije=False)



@anim("A186")
def _(c): c.pomak = max(1, kutije_penjanje(c, dvije=False) + 20)


@anim("A187")
def _(c):
    k = c.lik(903); AN._mjere(k)
    f = AN.A187_propni_se(k, 8, trajanje=0.35, do=40); f = AN.A187_propni_se(k, f + 16, trajanje=0.25, do=f + 30, udio=0.2)
    c.kamera(dist=2.6, kut=60)


# ---------------- 20. 12.: pregledi novih šifri (podšifre i A188-A191) ----------------
@anim("A04b")
def _(c):
    stol, st, k = stol_i_stolica(c); AN.A01_disi(k, 1, 4.0, seed=4)          # A04b: stolica odmaknuta pri sjedanju
    c.kamera(dist=3.0, kut=60)


@anim("A183b")
def _(c):
    V_ = 0.8 * MJ; Y0, D_ = -1.6, 3.2; SEG = 0.16
    segs = [c.kutija("PA_Segment_%02d" % i, (0.8, SEG - 0.012, 0.006), (0, 0, 0.027), (0.2, 0.21, 0.24)) for i in range(round(D_ / SEG))]
    c.kutija("PA_Podloga", (0.82, D_ + 0.2, 0.02), (0, Y0 + D_ / 2, 0.012), (0.1, 0.1, 0.11))
    k = c.lik(100, (0, 1.0)); k.location.z = 0.034
    kraj = c.s(3.5)
    for f in range(1, kraj + 1):
        for i, o in enumerate(segs):
            o.location.y = Y0 + SEG / 2 + (i * SEG - V_ * (f - 1) / 24.0) % D_; o.keyframe_insert("location", index=1, frame=f)
    for o in segs:
        for fc in AN._fcurves(o):
            for kp in fc.keyframe_points: kp.interpolation = "LINEAR"
    AN.A01_disi(k, 1, 3.5, seed=183); AN.A183b_pomakni_s_trakom(k, 1, kraj, V_, (0, -1))   # stoji, traka ga nosi
    c.kamera(cilj=V(0, -0.3, 0.55), dist=3.6, kut=60)


@anim("A188")
def _(c):
    kl, k = na_klupi(c); AN.A01_disi(k, 1, 4.0, seed=188)
    AN.A188_trzaj(k, 20, smjer="naprijed", jacina=1.2, trajanje=1.2); AN.A188_trzaj(k, 60, smjer="natrag", jacina=1.0, trajanje=1.2)
    c.kamera(dist=3.0, kut=70)


@anim("A189")
def _(c):
    k = c.lik(127); AN.A01_disi(k, 1, 3.0, seed=189); AN.A189_spori_treptaj(k, 18)
    c.kamera(dist=1.8, kut=20)


def stolica_naprijed_natrag(c):
    stol, st, k = stol_i_stolica(c); AN.A01_disi(k, 1, 4.0, seed=190)
    f = AN.A190_odmakni_se_od_stola(k, stol, 12, trajanje=0.6); f2 = AN.A191_primakni_se_stolu(k, stol, f + 24, trajanje=0.6)
    c.kamera(dist=3.0, kut=70)
    return f


@anim("A190")
def _(c): stolica_naprijed_natrag(c)


@anim("A191")
def _(c): c.pomak = stolica_naprijed_natrag(c) + 12
