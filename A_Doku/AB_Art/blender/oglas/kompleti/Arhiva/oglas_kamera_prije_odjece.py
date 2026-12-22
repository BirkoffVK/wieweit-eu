# oglas_kamera.py (22. 12. 2026.) - oglasi EP41+: kamera i tamni zid iz skripte epizode u čistoj sceni.
# clean_epizoda.py za epizode izvan svojeg popisa sam složi kameru i bijeli zid, a oglas treba mirnu kameru s praznom
# gornjom trećinom (natpisi) i jedan tamniji zid. Skripta epizode zove upisi(), a krug2.sh poslije čiste scene primijeni().
# Bez zapisa u sceni (sve druge epizode) ne radi ništa.
#   blender -b <EP>_clean.blend --python oglas_kamera.py -- spremi
import bpy, sys, math, json
from mathutils import Vector, Matrix

GORE = 620 / 1920                                                        # gornja trećina bez glava, šešira i ruku


def slozi(ime, tocke, smjer, nagib, lens=40, rub=0.94):
    """mirna kamera 9:16: sve tocke (svijet) u donjem dijelu kadra (ispod GORE), smjer ° od +y, nagib ° (minus = dolje)"""
    scn = bpy.context.scene; cd = bpy.data.cameras.new(ime); cd.lens = lens; cd.sensor_width = 36.0; cd.sensor_fit = "AUTO"
    cd.clip_start, cd.clip_end = 0.02, 500; KAM = bpy.data.objects.new("CAM_" + ime, cd); scn.collection.objects.link(KAM)
    a, b = math.radians(smjer), math.radians(nagib)
    d = Vector((-math.sin(a) * math.cos(b), math.cos(a) * math.cos(b), math.sin(b)))
    r = d.cross(Vector((0, 0, 1))).normalized(); u = r.cross(d); tv = 18.0 / lens; th = tv * 1080 / 1920; tvs = tv * (1 - GORE)
    T = sum(tocke, Vector()) / len(tocke)
    for _ in range(8):
        D = max(max(abs((p - T).dot(r)) / (th * rub), abs((p - T).dot(u)) / (tvs * rub)) - (p - T).dot(d) for p in tocke); C = T - d * D
        xs = [(p - C).dot(r) / (p - C).dot(d) for p in tocke]; ys = [(p - C).dot(u) / (p - C).dot(d) for p in tocke]
        T = T + r * (max(xs) + min(xs)) / 2 * D + u * (max(ys) + min(ys)) / 2 * D
    KAM.location = C; KAM.rotation_euler = d.to_track_quat("-Z", "Y").to_euler(); cd.shift_y = GORE / 2
    scn.camera = KAM; r_ = scn.render; r_.resolution_x, r_.resolution_y, r_.resolution_percentage = 1080, 1920, 50
    bpy.context.view_layer.update(); return KAM


def upisi(KAM, zid_y, boja):
    """zapamti kameru i zid (zid_y = udaljenost zida od kamere vodoravno, m; boja linearno)"""
    bpy.context.scene["oglas_kamera"] = json.dumps(dict(ime=KAM.name, m=[list(v) for v in KAM.matrix_world], lens=KAM.data.lens,
                                                        shift=KAM.data.shift_y, zid=zid_y, boja=list(boja)))


def primijeni():
    scn = bpy.context.scene; z = scn.get("oglas_kamera")
    if not z: return False
    z = json.loads(z); ep = z["ime"].split("_")[1]
    for o in [o for o in scn.objects if o.type == "CAMERA"]: bpy.data.objects.remove(o, do_unlink=True)
    cd = bpy.data.cameras.new(z["ime"]); cd.lens = z["lens"]; cd.shift_y = z["shift"]; cd.sensor_width = 36.0; cd.sensor_fit = "AUTO"
    cd.clip_start, cd.clip_end = 0.02, 500
    K = bpy.data.objects.new(z["ime"], cd); scn.collection.objects.link(K); K.matrix_world = Matrix(z["m"]); scn.camera = K
    zid = next((o for o in scn.objects if o.name.endswith("_Clean_Zid")), None)
    if zid:
        d = K.matrix_world.to_3x3() @ Vector((0, 0, -1)); d.z = 0; d.normalize(); P = K.location + d * z["zid"]
        zid.location = (P.x, P.y, zid.location.z); zid.rotation_euler = (0, 0, math.atan2(d.y, d.x) - math.pi / 2)
        m = bpy.data.materials.new(ep + "_ZidTamni"); m.use_nodes = True; m.diffuse_color = (*z["boja"], 1)
        pb = m.node_tree.nodes["Principled BSDF"]; pb.inputs["Base Color"].default_value = (*z["boja"], 1); pb.inputs["Roughness"].default_value = 0.95
        zid.data.materials.clear(); zid.data.materials.append(m)
    for o in scn.objects:                                                # lik koji sjedi ne dira pod pa clean digne plohu: natrag na pod
        if o.name.endswith("_Clean_Ploha") and o.location.z > 0: o.location.z = -0.003
    if zid: zid.location.z = min(zid.location.z, -0.01)
    print("OGLAS KAMERA", z["ime"], "zid", bool(zid)); return True


if __name__ == "__main__" and "--" in sys.argv:
    if primijeni() and "spremi" in sys.argv: bpy.ops.wm.save_mainfile()
