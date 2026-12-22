# Kitovi modela u zasebnim datotekama: kompleti/kitovi/<KIT>.blend. Scene i filmići ih POVEZUJU (Link), pa se ispravak
# modela vidi u svakoj sceni i filmiću čim se otvori - bez obnove scena (odluka 19. 12.).
#   ispravak modela:  bash gradi_kit.sh UL_Kit            (samo taj kit; više: bash gradi_kit.sh UL_Kit DB_Kit)
#   sve kitove:       bash gradi_kit.sh
#   gradnja kita:     blender -b --factory-startup --python kitovi.py -- gradi UL_Kit
#   povezivanje:      blender -b <scena>.blend --python kitovi.py -- povezi      (lokalne kopije kitova -> Link)
# Finalni modeli (21. 12. 2026., blender/oglas/KATALOG_FINALNIH.md): objekt kita koji ima finalni model (tablica Veze,
# stupac Kit, Aktivno = da) nakon gradnje dobije geometriju POVEZANU iz blender/oglas/finalni/ - Python model je rezerva.
import bpy, sys, os
D = r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/kompleti/"
KD = D + "kitovi/"
KITOVI = {"PR_Kit": "priroda", "KO_Kit": "kolodvor", "UL_Kit": "ulica", "IN_Kit": "interijer", "AE_Kit": "aerodrom",
          "BU_Kit": "bus_unutra", "DB_Kit": "dnevni", "EK_Kit": "uredjaji", "KU_Kit": "kafic_unutra", "KH_Kit": "kuhinja",
          "PK_Kit": "park", "UR_Kit": "ured", "VL_Kit": "vlak_unutra"}


def gradi(ime):
    """izgradi jedan kit u praznoj datoteci (s točkama kontakta) i spremi kitovi/<ime>.blend"""
    import importlib, kontakti as KT
    for o in list(bpy.data.objects): bpy.data.objects.remove(o, do_unlink=True)
    importlib.import_module(KITOVI[ime]).izgradi_kit()
    import finalni                                                        # 21. 12.: finalni modeli zamjenjuju kitove
    finalni.povezi(kit=ime)                                               # (KATALOG_FINALNIH.md, Veze, Aktivno = da)
    KT.dodaj_kontakte()
    os.makedirs(KD, exist_ok=True)
    bpy.ops.wm.save_as_mainfile(filepath=KD + ime + ".blend", relative_remap=True)
    print("KIT", ime, len(bpy.data.collections[ime].children_recursive), "kolekcija")


def _sadrzaj():
    """ime kolekcije -> datoteke kitova u kojima je (kroz sve kitove)"""
    gdje = {}
    for ime in KITOVI:
        put = KD + ime + ".blend"
        if not os.path.exists(put): continue
        with bpy.data.libraries.load(put, link=True) as (src, dst):
            for c in src.collections: gdje.setdefault(c, []).append(ime)
    return gdje


def povezi():
    """sve lokalne kolekcije kitova u otvorenoj datoteci zamijeni povezanima iz kitovi/ (ista imena) i spremi datoteku.
    Kolekcija se uzima iz kita svojeg prefiksa (AE_ZidStraga -> AE_Kit.blend), inače iz kita roditelja."""
    gdje = _sadrzaj()
    kitovi = [c for c in bpy.data.collections if c.name in KITOVI and not c.library]
    zamjena = {}                                                          # lokalna kolekcija -> (datoteka, ime)
    for kit in kitovi:
        for c in [kit] + list(kit.children_recursive):
            moguce = gdje.get(c.name, [])
            pref = c.name.split("_")[0] + "_Kit"
            izvor = pref if pref in moguce else (kit.name if kit.name in moguce else (moguce[0] if moguce else None))
            if izvor is None: print("KIT nema ni u jednoj datoteci kita, ostaje lokalno:", c.name); continue
            zamjena[c] = izvor
    po_datoteci = {}
    for c, izvor in zamjena.items(): po_datoteci.setdefault(izvor, []).append(c.name)
    povezane = {}
    for izvor, imena in po_datoteci.items():
        with bpy.data.libraries.load(KD + izvor + ".blend", link=True, relative=True) as (src, dst):
            dst.collections = list(imena)
        for lc in dst.collections: povezane[lc.name] = lc
    objekti = set()
    for c in zamjena:
        objekti |= set(c.objects)
    for c, izvor in zamjena.items(): c.user_remap(povezane[c.name])
    for o in objekti:
        if not any(not k.library for k in o.users_collection if k not in zamjena) : bpy.data.objects.remove(o, do_unlink=True)
    for c in list(zamjena):
        try: bpy.data.collections.remove(c)
        except ReferenceError: pass
    for lc in bpy.context.view_layer.layer_collection.children:
        if lc.collection.library and lc.collection.name in KITOVI: lc.exclude = True
    bpy.ops.outliner.orphans_purge(do_recursive=True)
    bpy.ops.wm.save_mainfile()
    print("POVEZANO", bpy.path.basename(bpy.data.filepath), len(zamjena), "kolekcija iz", sorted(po_datoteci))


if __name__ == "__main__":
    sys.path.insert(0, D)
    a = sys.argv[sys.argv.index("--") + 1:]
    if a[0] == "gradi": gradi(a[1])
    elif a[0] == "povezi": povezi()
