# oglas_clean.py (20. 12. 2026., Kresimir): filmići za oglas (FILM_01-14, PROBA_*) -> samo čista scena u Video-Oglas.
# Dva koraka (oglas_clean.sh ih pokreće redom za svaku skriptu):
#   1) slozi:  blender -b SC_xx.blend --python oglas_clean.py -- slozi proba_x.py
#      pokrene skriptu filmića s trojkom likova (104 -> 127 cura, 903 -> 107 mali, 100 srednji) i spremi .blend u boji
#      u privremenu mapu Video-Oglas/_privremeno (ne ostaje).
#   2) clean:  blender -b Video-Oglas/_privremeno/FILM_xx.blend --python oglas_clean.py -- clean proba_x.py
#      isti postupak kao clean_epizoda.py (likovi + aktivni predmeti u svojim bojama, ostalo bijelo, bijela ploha,
#      jedna kamera bez rezova, lica vidljiva, obrve) -> Video-Oglas/FILM_xx_clean.blend
import bpy, sys, os, re
D = r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/kompleti/"
OGLAS = r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/Video-Oglas/"
TMP = OGLAS + "_privremeno/"
sys.path.insert(0, D); sys.path.append(r"C:/B_U_26/LKU/A_Tools/blender/AK/gradnja")
TROJKA = {104: 127, 903: 107}
# rekviziti s kojima likovi rade (kolekcija kita, koliko najbližih likovima) - za čistu scenu
REKVIZITI = {
    "proba_film.py": [("DB_Kauc", 1)], "proba_reakcije.py": [("DB_Kauc", 1)], "proba_dva.py": [("DB_Kauc", 1)],
    "proba_animacije.py": [("DB_Kauc", 1)],
    "proba_racunalo.py": [("UR_Racunalo", 3), ("UR_Stolica", 3), ("UR_RadniStol", 3)], "proba_stolica.py": [("UR_Stolica", 2)],
    "proba_stup.py": [("BU_Stup", 1)], "proba_klupa.py": [("KO_Klupa", 1)],
    "proba_kava.py": [("UL_StolCetvrtasti", 1), ("UL_Stolica", 2), ("UL_Salica", 2), ("UL_SalicaBez", 2), ("UL_Tanjuric", 2)],
    "proba_stol.py": [("UL_StolCetvrtasti", 1), ("UL_Stolica", 3), ("UL_Salica", 3), ("UL_Tanjuric", 3)],
    "proba_vlak.py": [("VL_Sjedalo2", 2), ("VL_Stup", 1)], "proba_prozor.py": [("VL_Sjedalo2", 2), ("VL_Stup", 1)],
    "proba_kofer.py": [("AE_KoferKotaci", 2)],
}

arg = sys.argv[sys.argv.index("--") + 1:]
nacin, skripta = arg[0], arg[1]
put = D + skripta

if nacin == "slozi":
    import lik3_uvezi, alati, animacije as AN
    _uvezi = lik3_uvezi.uvezi_lika
    def uvezi_trojka(broj, *a, **kw):
        return _uvezi(TROJKA.get(broj, broj), *a, **kw)
    lik3_uvezi.uvezi_lika = uvezi_trojka
    _spremi = alati.spremi_blend
    def spremi_tmp(ime, kamere=None, mapa=None):
        os.makedirs(TMP, exist_ok=True); return _spremi(ime, kamere, mapa=TMP)
    alati.spremi_blend = spremi_tmp; AN.spremi_blend = spremi_tmp
    # statist osnovne scene (SC_xx ima jednog lika za mjerilo, npr. 106 u dnevnoj sobi) - van, u filmu su samo naši likovi
    for kol in [c for c in bpy.data.collections if c.name.startswith("Lik3_")]:
        for o in list(kol.all_objects): bpy.data.objects.remove(o, do_unlink=True)
        bpy.data.collections.remove(kol)
    if "EK_Telefon" not in bpy.data.collections:                  # mobitel za A08 (vadi/spremi) - iz EK kita
        with bpy.data.libraries.load(D + "kitovi/EK_Kit.blend", link=True, relative=True) as (x_, y_): y_.collections = ["EK_Telefon"]
    sys.argv = [sys.argv[0], "--", "spremi"]
    g = {"__name__": "__main__", "__file__": put}
    exec(compile(open(put, encoding="utf-8").read(), put, "exec"), g)

elif nacin == "clean":
    ime = os.path.splitext(os.path.basename(bpy.data.filepath))[0]
    ep = re.sub(r"[^A-Za-z0-9]", "", ime)[:12]
    src = open(D + "clean_epizoda.py", encoding="utf-8").read()
    zam = [
        ('EP = sys.argv[sys.argv.index("--") + 1]', 'EP = %r' % ep),
        ('OUT = os.path.normpath(os.path.join(os.path.dirname(bpy.data.filepath), "..", "Video-Out-clean"))', 'OUT = %r' % OGLAS.rstrip("/")),
        ('skripta = glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), "ep%s_*.py" % EP[2:]))', 'skripta = [%r]' % put),
        ('if z_noge - 0.15 < z < z_noge:', 'if z < z_noge:'),          # filmići: likovi sjede (noge na kauču) - ploha pod namještaj
        ('IMENA = {', 'BLIZU[EP] = %r\nIMENA = {' % [(k, n, True) for k, n in REKVIZITI.get(skripta, [])]),
    ]
    for a, b in zam:
        if src.count(a) != 1: raise SystemExit("OGLAS_CLEAN: clean_epizoda.py se promijenio, ne nalazim: " + a[:60])
        src = src.replace(a, b, 1)
    g = {"__name__": "__main__", "__file__": D + "clean_epizoda.py"}
    exec(compile(src, D + "clean_epizoda.py", "exec"), g)
