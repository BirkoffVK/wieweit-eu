# Z-fight na karti (19. 12.) - za scena1_karta_vlak.blend i scena_oglas_sve.blend (karta ×100 preko Karta_Mjerilo:
# pomaci se dijele mjerilom, pa su u svijetu uvijek nekoliko mm). Pokreće se jednom (svojstvo "zf_popravljeno").
#  - ploče AT/CH/DE imale su vrh na istoj visini - na granicama se zaobljeni rubovi preklapaju: AT +2, CH +4,
#    jezera +3, susjedi -2 mm (dno ne u ravnini s DE)
#  - dna stanica, pragova i kuća sva u istoj ravnini: malo utonu u ploču, svaka grupa na svojoj visini
#  - (scena_oglas_sve) stare kopije vozila dobiju popravljene mreže iz vozila/*.blend; dna brežuljaka i oblaka
#    jedne boje; zračna luka i pribadača: dna na različitim visinama; oblaci iz kita PR
#  - (nakon kompleti/primijeni_mjerilo.py) stajanka zračne luke cijela 2 mm više
# blender -b <datoteka>.blend --python s1_zfight_popravak.py
import bpy, bmesh
OG = r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/"
scn = bpy.context.scene
km = bpy.data.objects.get("Karta_Mjerilo")
K = km.scale.x if km else 1.0
mm = 0.001 / K                                                        # 1 mm u svijetu, u jedinicama karte

def pomakni(o, dz):
    o.location.z += dz

if scn.get("zf_popravljeno", 0) < 2:
    for o in bpy.data.objects:
        if o.name == "Zemlja_AT": pomakni(o, 2 * mm)
        elif o.name == "Zemlja_CH": pomakni(o, 4 * mm)
        elif o.name.startswith("Jezero_"): pomakni(o, 3 * mm)
        elif o.name.startswith("Susjed_"): pomakni(o, -2 * mm)
    for n, dz in (("Stanice", -1), ("Pragovi", -2), ("Kuce_0", -3), ("Kuce_1", -1.5), ("Kuce_2", -4), ("Kuce_3", -2.5)):
        o = bpy.data.objects.get(n)
        if o: pomakni(o, dz * mm)
    scn["zf_popravljeno"] = 2

def dno_jedna_boja(me):
    """plohe na samom dnu mreže (npr. spljoštene ikosfere) dobiju materijal 0 - dno se ne vidi, a bez z-fighta"""
    bm = bmesh.new(); bm.from_mesh(me); zmin = min(v.co.z for v in bm.verts); n = 0
    for f in bm.faces:
        if f.normal.z < -0.999 and all(abs(v.co.z - zmin) < 1e-6 for v in f.verts) and f.material_index != 0:
            f.material_index = 0; n += 1
    bm.to_mesh(me); bm.free(); return n

def dna_po_materijalu(me, pomaci):
    """vrhovi na dnu mreže, u plohama zadanog materijala, podignu se za pomak (dna različitih dijelova ne u ravnini)"""
    bm = bmesh.new(); bm.from_mesh(me); zmin = min(v.co.z for v in bm.verts)
    imena = [m.name.split(".")[0] if m else "" for m in me.materials]
    for ime, dz in pomaci.items():
        if ime not in imena: continue
        mi = imena.index(ime)
        vs = {v for f in bm.faces if f.material_index == mi for v in f.verts if abs(v.co.z - zmin) < 1e-6}
        for v in vs: v.co.z += dz
    bm.to_mesh(me); bm.free()

if scn.get("zf_popravljeno", 0) < 3 and "Karta_Dopune" in bpy.data.collections:
    # popravljene mreže vozila (materijali ostaju svoji: kopija lokomotive .001 ima svoje)
    izvori = {"auto.blend": ["AU_Oprema"], "parna_lokomotiva.blend": ["PL_Okvir", "PL_Kabina", "PV_Sanduk_Vagon_1", "PV_Sanduk_Vagon_2", "PV_Sanduk_Vagon_3"],
              "raketa.blend": ["RK_Rampa"], "bicikl.blend": ["BI_Oprema"]}
    for dat, imena in izvori.items():
        with bpy.data.libraries.load(OG + "vozila/" + dat, link=False) as (a, b):
            b.objects = [n for n in imena if n in a.objects]
        for src in b.objects:
            for o in [o for o in bpy.data.objects if o is not src and o.type == "MESH" and (o.name == src.name.split(".")[0] or o.name.startswith(src.name.split(".")[0] + ".")) and o.users_collection]:
                stari = o.data; novi = src.data.copy()
                if len(novi.materials) == len(stari.materials):
                    for i, m in enumerate(stari.materials): novi.materials[i] = m
                o.data = novi; print("ZFP mreža", o.name, "<-", dat)
            bpy.data.objects.remove(src, do_unlink=True)
    for o in bpy.data.objects:
        if o.type == "MESH" and (o.name.startswith("KD_Brezuljci") or o.name.startswith("PR_Oblak")):
            print("ZFP dno", o.name, dno_jedna_boja(o.data))
    zl = bpy.data.objects.get("KD_ZracnaLuka")
    if zl: dna_po_materijalu(zl.data, {"KD_Beton": 2 * mm, "KD_Terminal": 4 * mm, "KD_Crvena": 6 * mm})
    for o in bpy.data.objects:
        if o.type == "MESH" and o.name.startswith("KD_Pribadaca"): dna_po_materijalu(o.data, {"KD_Igla": 2 * mm})
    bpy.ops.outliner.orphans_purge(do_recursive=True) if bpy.context.area else bpy.data.orphans_purge(do_recursive=True)
    scn["zf_popravljeno"] = 3
if scn.get("zf_popravljeno", 0) < 4 and "Karta_Dopune" in bpy.data.collections:
    # oblaci: stare lokalne kopije dobiju mreže iz kita PR (dna spljoštenih kugli jedne boje)
    with bpy.data.libraries.load(OG + "kompleti/kitovi/PR_Kit.blend", link=False) as (a, b):
        b.meshes = [n for n in a.meshes if n.startswith("PR_Oblak")]
    for me in b.meshes:
        o = bpy.data.objects.get(me.name.split(".")[0])
        if o and o.type == "MESH":
            stari = o.data
            imena = {m.name.split(".")[0]: m for m in stari.materials if m}
            for i, m in enumerate(me.materials):
                if m and m.name.split(".")[0] in imena: me.materials[i] = imena[m.name.split(".")[0]]
            o.data = me; print("ZFP oblak", o.name)
    bpy.data.orphans_purge(do_recursive=True)
    scn["zf_popravljeno"] = 4
if scn.get("zf_popravljeno", 0) < 5 and scn.get("mjerilo_primijenjeno"):
    # nakon primjene mjerila (stvarni metri): stajanka cijela 2 mm više (vrh ne u ravnini s pistom)
    zl = bpy.data.objects.get("KD_ZracnaLuka")
    if zl:
        me = zl.data; bm = bmesh.new(); bm.from_mesh(me)
        mi = [m.name.split(".")[0] if m else "" for m in me.materials].index("KD_Beton")
        vs = {v for f in bm.faces if f.material_index == mi for v in f.verts}
        dno = min(v.co.z for v in vs)
        for v in vs:
            if v.co.z > dno + 1e-4: v.co.z += 0.002                            # vrh i bokovi, dno ostaje (2 mm iznad piste)
        bm.to_mesh(me); bm.free()
    scn["zf_popravljeno"] = 5
bpy.ops.wm.save_mainfile()
print("ZFP gotovo, mjerilo", K)
