# Ispis render enginea scene i GPU uređaja koje Blender vidi (Cycles: CUDA/OPTIX/HIP/ONEAPI).
# blender -b <scena>.blend --python provjeri_gpu.py
import bpy
s = bpy.context.scene
print("GPU engine", s.render.engine, "cycles device", getattr(s.cycles, "device", "-"), "samples", getattr(s.cycles, "samples", "-"), "eevee samples", getattr(s.eevee, "taa_render_samples", "-"))
p = bpy.context.preferences.addons["cycles"].preferences
for t in ("OPTIX", "CUDA", "HIP", "ONEAPI", "METAL"):
    try:
        p.compute_device_type = t; p.get_devices()
        print("GPU", t, [(d.name, d.type, d.use) for d in p.devices])
    except Exception as e:
        print("GPU", t, "nema", e)
import gpu
s.render.resolution_percentage = 10; s.render.filepath = r"C:/Users/novar/AppData/Local/Temp/claude/s/458172485323/scratchpad/gpu_test.png"
bpy.ops.render.render(write_still=True)                               # EEVEE tek pri renderu pokrene GPU
print("GPU eevee crta na:", gpu.platform.vendor_get(), "|", gpu.platform.renderer_get(), "| backend", gpu.platform.backend_type_get())
