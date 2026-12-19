# Provjera nizova kuća: preklapaju li se susjednim kućama zidovi ili krovni vijenci (uzrok z-fightinga pročelja).
# blender -b SC_07_Park.blend --python provjeri_kuce.py
import bpy, sys, math
sys.path.insert(0, r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/kompleti/")
import ulica as UL
MJ = 0.686
k = [o for o in bpy.context.scene.objects if o.instance_collection and o.instance_collection.name in UL.SIRINE]
los = 0
for a in k:
    for b in k:
        if a.name >= b.name: continue
        ra, rb = a.rotation_euler.z, b.rotation_euler.z
        if abs(math.sin(ra - rb)) > 0.01: continue                      # samo kuće u istom smjeru
        d = (b.location - a.location) / MJ
        os_ = (math.cos(ra), math.sin(ra)); pop = (-math.sin(ra), math.cos(ra))
        uz = abs(d.x * os_[0] + d.y * os_[1]); po = abs(d.x * pop[0] + d.y * pop[1])
        if po > 7.5: continue                                           # nisu u istom nizu
        treba = (UL.SIRINE[a.instance_collection.name] + UL.SIRINE[b.instance_collection.name]) / 2 + 0.35
        if uz < treba - 1e-3:
            los += 1; print("KUCE preklapanje", a.name, b.name, "razmak %.2f, treba %.2f" % (uz, treba))
print("KUCE", bpy.path.basename(bpy.data.filepath), "kuća", len(k), "preklapanja", los)
