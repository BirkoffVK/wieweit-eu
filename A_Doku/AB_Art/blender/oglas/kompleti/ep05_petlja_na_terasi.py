# EP05 Petlja na terasi (Video-Sprint V-05). 104 sjedi za stolom na terasi, pogleda na sat, ustane i ode lijevo;
# 903 dolazi straga zdesna, zastane kod tegle s grmom (pogled i uši), sjedne na istu stolicu uz tuđu šalicu i sam
# pogleda na sat. Zadnja sličica = prva (petlja). Scena SC_03, preslagivanje samo za ovu priču (prednja stolica i
# stol sprijeda maknuti). Sprema Video-Out-blender/EP05_Terasa_Petlja.blend (osnovna scena SC_03 se ne prepisuje).
#   blender -b SC_03_Cafe_Terrace.blend --python ep05_petlja_na_terasi.py -- scena|radnja|film|spremi [pct] [radna_mapa]
#   scena = V-05-01 (scena, likovi u početnoj pozi, slike); radnja = V-05-02 (animacija, provjere, slike ključnih kadrova);
#   film = V-05-03 (animatic 9:16, 16 uzoraka, pct 50); spremi = samo .blend s animacijom
#   radna_mapa: kopija animacije.py i izlaz (out/, renderi/) - za rad izvan kompleti/
import bpy, sys, math
from mathutils import Vector, Matrix
D = r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/kompleti/"
arg = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
nacin = arg[0] if arg else "scena"; pct = int(arg[1]) if len(arg) > 1 else 50
RAD = arg[2] if len(arg) > 2 else None
OUT = (RAD + "/out/") if RAD else r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/Video-Out-blender/"
REN = (RAD + "/renderi/") if RAD else D + "renderi/"
sys.path.insert(0, D); sys.path.append(r"C:/B_U_26/LKU/A_Tools/blender/AK/gradnja")
if RAD: sys.path.insert(0, RAD)
import kontakti as KT, animacije as AN, lik3_uvezi, lik3_lice
MJ = KT.MJ
TRAJANJE = 10.0
s = lambda sek: 1 + AN._kadrovi(sek)
scn = bpy.context.scene
scn.eevee.taa_render_samples = 16                                        # probe 16 uzoraka
scn.frame_start, scn.frame_end = 1, s(TRAJANJE) - 1                      # 001-240
KRAJ = scn.frame_end
KT.dodaj_kontakte()
for k in [k for k in bpy.data.collections if k.name.startswith("Lik3_")]:   # lik za mjerilo iz scene van
    for o in list(k.all_objects): bpy.data.objects.remove(o, do_unlink=True)
    bpy.data.collections.remove(k)
O = bpy.data.objects
INFO = lambda *a: print("EP05", *a)

# ---------------- preslagivanje ----------------
STOL = O["I_UL_StolCetvrtasti"]                                          # četvrtasti stol, model (0,8, -2,3)
STOLICA = O["I_UL_Stolica.002"]                                          # stražnja stolica, lice prema kameri
SALICA = O["I_UL_Salica.002"]
TEGLA = O["I_UL_TeglaGrm.001"]                                           # tegla s grmom iza stola desno (biljka iz priče)
for n in ("I_UL_Stolica.003",                                            # prednja stolica (leđima bi zaklonila stol)
          "I_UL_StolCetvrtasti.001", "I_UL_Stolica.004", "I_UL_Stolica.005", "I_UL_Salica.003"):   # stol sprijeda u kadru
    if n in O: O.remove(O[n], do_unlink=True)
M = lambda x, y, z=None: Vector((x * MJ, y * MJ, AN.tlo(x * MJ, y * MJ, iznad=1.0) if z is None else z))

# ---------------- likovi u početnoj pozi ----------------
LIK = {104: 127, 903: 107}                                              # uloga -> broj lika (19. 12.: trojka 127 - 100 - 107)
L = {u: lik3_uvezi.uvezi_lika(b, scena=scn)[0] for u, b in LIK.items()}
L104, L903 = L[104], L[903]
for k in L.values(): AN._mjere(k)
odmak = AN.A04b_odmakni_od_stola(L104, STOLICA, STOL); AN._ruke_uz_tijelo(L104, naprijed=0.3)
STOLICA.keyframe_insert("location", frame=1)
AN.salica_pred(L104, SALICA, "R", stol=STOL)                             # šalica uz desnu ruku, na sat gleda lijevom
POC_903 = (3.7, -1.15); TEGLA_STANI = (2.15, -1.2)                       # 903 dolazi zdesna prolazom iza stola
L903.matrix_world = Matrix.Translation(M(*POC_903)) @ Matrix.Rotation(math.radians(90), 4, "Z")   # gleda -x
x0, x1, y0, y1, vrh = AN._ploca_stola(STOL)
INFO("stol (svijet) x", round(x0, 3), round(x1, 3), "y", round(y0, 3), round(y1, 3), "ploča", round(vrh, 3), "odmak stolice", odmak)

# ---------------- kamera 9:16 ----------------
cd = bpy.data.cameras.new("EP05_9x16"); cd.lens = 24; cd.clip_end = 2000
KAM_OBJ = bpy.data.objects.new("CAM_EP05_9x16_Petlja", cd); bpy.data.collections["SC03_Kamere_Svjetlo"].objects.link(KAM_OBJ)
KAM_OBJ.location = M(1.0, -4.5, 1.05)                                    # z u svijetu (m)
KAM_OBJ.rotation_euler = (M(1.0, -1.9, 0.84) - KAM_OBJ.location).to_track_quat("-Z", "Y").to_euler()
KAM = [("9x16", KAM_OBJ, (1080, 1920))]
scn.camera = KAM_OBJ; scn.render.resolution_x, scn.render.resolution_y = 1080, 1920
scn.render.resolution_percentage = pct
K = {}

# ---------------- radnja (V-05-02) ----------------
def glava_u(korijen, tocka, f0, f1, udio=0.6):
    rig = AN.rig_od(korijen); AN._ocisti(rig, ("glava",), f0, f1)
    for f in (f0, f1):
        scn.frame_set(f); AN.A174_gledaj(korijen, tocka, glava=udio, kadar=f)
        rig.pose.bones["glava"].keyframe_insert("rotation_euler", frame=f)

def sakrij(korijen, f, skriven):
    for o in [o for o in bpy.data.collections["Lik3_%s" % korijen.name.split("_")[1]].all_objects if o is not None]:
        o.hide_render = o.hide_viewport = skriven
        o.keyframe_insert("hide_render", frame=f); o.keyframe_insert("hide_viewport", frame=f)

DODATNO = float(__import__("os").environ.get("EP05_DODATNO", "0.08"))   # stolica ostaje dalje: 903 se pri sjedanju nagne glavom naprijed
CEKA_T = 1.6; CEKA_SAT = 0.27                                             # ceka: udio trajanja u kojem lik gleda u zapešće
if nacin != "scena":
    r104, r903 = AN.rig_od(L104), AN.rig_od(L903)
    # -- 104: na prvoj sličici već gleda na sat; uzdahne, pogleda u stranu, ustane, okrene se lijevo i ode
    k0 = 1 - round(CEKA_SAT * AN._kadrovi(CEKA_T))
    k = AN.A03_ceka(L104, k0, trajanje=CEKA_T, ruka="L"); K["104_sat"] = 1
    AN.A01_disi(L104, k, 0.15, seed=104, treptanje=False)
    k = AN.A190_odmakni_se_od_stola(L104, STOL, k + 2, trajanje=0.6, dodatno=DODATNO); K["104_odmaknut"] = k   # sa stolicom od stola, pa ustane
    INFO("104 odmak od stola za ustajanje (m)", L104["odmak_ustajanje"])
    k = AN.A05b_ustaje(L104, k + 1, trajanje=0.9); K["104_stoji"] = k
    k = AN.korijen_pod_noge(L104, k + 1)
    IZLAZ_104 = M(-1.6, -1.15)
    scn.frame_set(k); p_ = L104.matrix_world.translation.copy()
    k = AN.A20_okreni_se(L104, p_ - Vector((1.0, 0, 0)), k + 1, trajanje=0.45)   # okret ravno lijevo (smjer prvog koraka)
    scn.frame_set(k); p0 = L104.matrix_world.translation.copy()
    k = AN.A02_hoda(L104, [p0, Vector((p0.x - 0.35 * MJ, p0.y, p0.z)), IZLAZ_104], k + 1, seed=104); K["104_van"] = k
    sakrij(L104, 1, False); sakrij(L104, k, True)
    # -- 903: hoda prolazom, zastane kod tegle (pogled, uši), do stolice, okrene se, sjedne, pa pogleda na sat
    k = AN.A02_hoda(L903, [M(*POC_903), M(*TEGLA_STANI)], 2, seed=903); K["903_tegla"] = k
    k = AN.A37_zaustavi_se(L903, k, trajanje=0.4)
    cilj_tegla = TEGLA.matrix_world.translation + Vector((0, 0, 0.45 * MJ))
    k_g = k + 1; glava_u(L903, cilj_tegla, k_g, k_g + AN._kadrovi(0.7), udio=0.7)
    lik3_lice.pogled_u(r903, cilj_tegla, kadar=k_g + 2); lik3_lice.izraz(r903, "veseo", kadar=k_g + 4)
    lik3_lice.mrdni_usima(r903, k_g + 6); K["903_usi"] = k_g + 12
    k = k_g + AN._kadrovi(0.7)
    lik3_lice.izraz(r903, "neutralan", kadar=k + 4); lik3_lice.pogled(r903, 0, 0, kadar=k + 4)
    scn.frame_set(K["104_stoji"] + 30)                                    # stolica je već odgurnuta
    pred, kut = AN.tocka_pred(L903, STOLICA)
    scn.frame_set(k); p0 = L903.matrix_world.translation.copy()
    k = AN.A02_hoda(L903, [p0, Vector((pred.x + 0.3 * MJ, pred.y, pred.z)), pred], k + 1, seed=904); K["903_kod_stolice"] = k
    k = AN.A20_okreni_se(L903, pred + Matrix.Rotation(kut, 3, "Z") @ Vector((0, -1.0, 0)), k + 1, trajanje=0.4)
    k = AN.korijen_na_sjedalo(L903, STOLICA, k + 1)
    k = AN.A05a_sjeda(L903, STOLICA, 1, k, trajanje=1.1); K["903_sjeo"] = k
    k = AN.A191_primakni_se_stolu(L903, STOL, k + 1, trajanje=0.6); K["903_sjedi"] = k        # sa stolicom stolu
    INFO("903 primak stolu (m)", L903["primak"])
    k_c = KRAJ - round(CEKA_SAT * AN._kadrovi(CEKA_T))                     # na zadnjoj sličici gleda u zapešće kao 104 na prvoj
    scn.frame_set(k); AN.A01_disi(L903, k, (k_c - k) / AN._fps(), seed=903, treptanje=False)
    AN.A03_ceka(L903, k_c, trajanje=CEKA_T, ruka="L"); K["903_sat"] = KRAJ
    # -- provjere (pregled 5.5)
    L903["stol"] = STOL.name; L104["stol"] = STOL.name
    for b in (104, 903):
        INFO("sudari", b, AN.popravi_sudare(L[b]))                       # šalica stoji na stolu (ne gura se)
        rig = AN.rig_od(L[b]); naj = 0.0; dos = (0.0, 0)
        for x in ("L", "R"):
            prije = None
            for f in range(1, KRAJ + 1):
                scn.frame_set(f); p = rig.matrix_world @ rig.pose.bones["IK_stopalo_" + x].head
                if prije is not None and abs(p.z - prije.z) < 1e-4 and p.z < (rig.matrix_world @ rig.pose.bones["IK_stopalo_" + x].bone.head_local).z + 1e-3:
                    naj = max(naj, (p - prije).xy.length if (p - prije).xy.length < 0.05 else 0.0)
                prije = p
                if f % 2 == 0 and not rig.hide_viewport:
                    v = max(vv for kk, vv in AN.provjera(L[b]).items() if kk != "stanje")
                    if v > dos[0]: dos = (v, f)
        INFO("provjera", b, "klizanje mm/kadar", round(naj * 1000, 2), "doseg najviše cm (kadar)", dos)
    INFO("kadrovi", K)

AN.spremi_blend("EP05_Terasa_Petlja", KAM, mapa=OUT)

# ---------------- slike i film ----------------
im = scn.render.image_settings
if nacin == "scena":
    if hasattr(im, "media_type"): im.media_type = "IMAGE"
    im.file_format = "PNG"; scn.frame_set(1)
    likovi = [o for k in bpy.data.collections if k.name.startswith("Lik3_") for o in k.all_objects]
    for o in likovi: o.hide_render = True
    scn.render.filepath = REN + "ep05_scena_prazno_001.png"; bpy.ops.render.render(write_still=True)
    for o in likovi: o.hide_render = False
    scn.render.filepath = REN + "ep05_scena_likovi_001.png"; bpy.ops.render.render(write_still=True)
    for o in bpy.data.collections["Lik3_%d" % LIK[104]].all_objects: o.hide_render = True   # mali lik za istim stolom (isti kadar)
    STOLICA.location += (STOLICA.matrix_world.to_3x3() @ Vector((0, 1, 0))) * 0.12
    AN.A04b_odmakni_od_stola(L903, STOLICA, STOL); AN._ruke_uz_tijelo(L903, naprijed=0.3)
    scn.render.filepath = REN + "ep05_scena_903_za_stolom.png"; bpy.ops.render.render(write_still=True)
    INFO("903 za stolom: odmak", L903["odmak_stolice"], AN.provjera(L903))
elif nacin == "radnja":
    if hasattr(im, "media_type"): im.media_type = "IMAGE"
    im.file_format = "PNG"
    sl = sorted({1, K["104_odmaknut"], K["104_stoji"] - 8, K["104_van"] - 14, K["903_tegla"] - 10, K["903_usi"], K["903_kod_stolice"],
                 K["903_sjeo"], K["903_sjedi"], KRAJ})
    for f in sl:
        scn.frame_set(f); scn.render.filepath = REN + "ep05_radnja_%03d.png" % f
        bpy.ops.render.render(write_still=True)
elif nacin == "film":
    if hasattr(im, "media_type"): im.media_type = "VIDEO"
    im.file_format = "FFMPEG"
    scn.render.ffmpeg.format = "MPEG4"; scn.render.ffmpeg.codec = "H264"; scn.render.ffmpeg.constant_rate_factor = "HIGH"
    scn.render.filepath = REN + "EP05_10s_H01_C01_9x16_INT_animatic.mp4"
    bpy.ops.render.render(animation=True)
if nacin != "scena":                                                     # šalica: mjesto kroz film i najbliža točka tijela lika 104
    naj = 9.0; fn = 0
    for f in range(1, KRAJ + 1, 2):
        scn.frame_set(f); c = SALICA.matrix_world.translation
        for p in AN._tocke_lika(L104, bez_ruku=False):
            d = (p - c).length
            if d < naj: naj, fn = d, f
    scn.frame_set(1); c1 = SALICA.matrix_world.translation.copy(); scn.frame_set(KRAJ)
    INFO("šalica pomak 1-240 cm", round((SALICA.matrix_world.translation - c1).length * 100, 1), "najbliže tijelu 104 cm", round(naj * 100, 1), "kadar", fn)
if nacin != "scena":                                                     # nitko ne smije biti u stolu (trup pod pločom, koljena u ploči)
    for b in (104, 903):
        rig = AN.rig_od(L[b]); u_stolu = []
        for f in range(1, KRAJ + 1, 2):
            scn.frame_set(f)
            if not rig.hide_viewport and AN._dira_stol(L[b], STOL, zazor=0.0): u_stolu.append(f)
        INFO("u stolu", b, "kadrova", len(u_stolu), u_stolu[:12])
