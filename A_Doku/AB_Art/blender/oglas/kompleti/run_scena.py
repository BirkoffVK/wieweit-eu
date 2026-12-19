# Pozadinska gradnja jedne scene u vlastitu datoteku:
#   blender -b --factory-startup --python run_scena.py -- sc01..sc10 [pct]   (pct 0 = samo spremi .blend, bez rendera)
import bpy, sys
arg = sys.argv[sys.argv.index("--") + 1:]
koja = arg[0]; pct = int(arg[1]) if len(arg) > 1 else 50
D = r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/kompleti/"
sys.path.insert(0, D)
for o in list(bpy.data.objects): bpy.data.objects.remove(o, do_unlink=True)
import scene_ulica as SU
ime = {"sc01": "SC_01_City_Bus_Stop", "sc03": "SC_03_Cafe_Terrace", "sc04": "SC_04_Train_Interior", "sc02": "SC_02_Bus_Interior", "sc05": "SC_05_Living_Room", "sc06": "SC_06_Cafe_Interior", "sc07": "SC_07_Park", "sc08": "SC_08_Airport", "sc09": "SC_09_Kitchen", "sc10": "SC_10_Office"}[koja]
MOD = {"sc06": "kafic_unutra", "sc07": "park", "sc08": "aerodrom", "sc09": "kuhinja", "sc10": "ured"}
if koja in MOD:
    import importlib
    r = getattr(importlib.import_module(MOD[koja]), koja)()
elif koja == "sc05":
    import dnevni as DB
    r = DB.sc05()
elif koja == "sc02":
    import bus_unutra as BU
    r = BU.sc02()
elif koja == "sc04":
    import vlak_unutra as VU
    r = VU.sc04()
else:
    SU.kitovi()
    r = getattr(SU, koja)()
bpy.ops.wm.save_as_mainfile(filepath=D + ime + ".blend")
import kitovi; kitovi.povezi()                                         # kitovi povezani iz kitovi/ (Link), ne kopija
print("REZ", r, SU.snimi_sve(bpy.context.scene, pct) if pct > 0 else "bez rendera")   # pct 0 = samo spremi
