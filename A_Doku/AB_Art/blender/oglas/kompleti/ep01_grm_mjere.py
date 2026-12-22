# mjere modela PR_Grm_Veliki (svijet i jedinice modela) - samo ispis
import bpy
o = bpy.data.objects["PR_Grm_Veliki"]; MJ = 0.686
xs = [v.co for v in o.data.vertices]
print("GRM", "svijet", [round(max(v[i] for v in xs) - min(v[i] for v in xs), 3) for i in range(3)],
      "model", [round((max(v[i] for v in xs) - min(v[i] for v in xs)) / MJ, 2) for i in range(3)], "ploha", len(o.data.polygons))
