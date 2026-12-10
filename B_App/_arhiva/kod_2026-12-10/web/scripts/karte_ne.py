# Jednokratno: Natural Earth (javna domena) -> data/karte_de.json (SVG putanje Njemačke).
# Ulaz: ne_10m_admin_1_states_provinces, ne_10m_admin_0_countries, ne_10m_lakes (geojson) u mapi kao argument.
import json, math, sys, os
NE = sys.argv[1]; OUT = sys.argv[2]
LON0, LAT0, TOP, K = 5.4, 51.2, 55.15, 100.0
C = math.cos(math.radians(LAT0))
W = round((15.6 - LON0) * C * K); H = round((TOP - 45.85) * K)
def P(lon, lat): return ((lon - LON0) * C * K, (TOP - lat) * K)
def dp(pts, eps):
    if len(pts) < 3: return pts
    (x1,y1),(x2,y2) = pts[0], pts[-1]; dx,dy = x2-x1, y2-y1; L = math.hypot(dx,dy) or 1e-9
    i,dm = 0,0
    for j in range(1,len(pts)-1):
        d = abs(dy*pts[j][0]-dx*pts[j][1]+x2*y1-y2*x1)/L if L>1e-9 else math.hypot(pts[j][0]-x1,pts[j][1]-y1)
        if d>dm: i,dm=j,d
    if dm>eps: return dp(pts[:i+1],eps)[:-1]+dp(pts[i:],eps)
    return [pts[0],pts[-1]]
def ringpath(ring, eps):
    pts = dp([P(*c[:2]) for c in ring], eps)
    if len(pts) < 4: return ""
    return "M"+"L".join(f"{x:.1f},{y:.1f}" for x,y in pts)+"Z"
def geompath(g, eps, minarea=0):
    polys = g["coordinates"] if g["type"]=="MultiPolygon" else [g["coordinates"]]
    out=[]
    for poly in polys:
        for ring in poly:
            if not any(3.5<c[0]<17.5 and 46.3<c[1]<56.2 for c in ring): continue
            out.append(ringpath(ring, eps))
    return "".join(out)
def inbox(g):
    polys = g["coordinates"] if g["type"]=="MultiPolygon" else [g["coordinates"]]
    for poly in polys:
        for lon,lat,*_ in poly[0]:
            if 2<lon<19 and 45<lat<57: return True
    return False
ld = json.load(open(os.path.join(NE,"ne_10m_admin_1_states_provinces.geojson"),encoding="utf-8"))
laender=[]
for f in ld["features"]:
    p=f["properties"]
    if p.get("adm0_a3")=="DEU":
        laender.append({"name":p.get("name_de") or p["name"],"iso":p.get("iso_3166_2"),"d":geompath(f["geometry"],0.45)})
cd = json.load(open(os.path.join(NE,"ne_10m_admin_0_countries.geojson"),encoding="utf-8"))
nachbarn=[]
for f in cd["features"]:
    p=f["properties"]
    if p["ADM0_A3"]!="DEU" and inbox(f["geometry"]):
        nachbarn.append({"name":p.get("NAME_DE") or p["NAME"],"d":geompath(f["geometry"],0.6)})
lk = json.load(open(os.path.join(NE,"ne_10m_lakes.geojson"),encoding="utf-8"))
seen=[]
for f in lk["features"]:
    n=f["properties"].get("name") or ""
    g=f["geometry"]
    if inbox(g) and any(s in n for s in ["Constance","Bodensee","Müritz","Chiem","Ammer","Starnberg","Steinhuder","Schwerin","Zurich","Zürich","Maggiore","Como","Lugano","Walen","Neuch","Geneva","Léman","Lucerne","Vierwald","Thun","Brienz","Garda","Starnberger"]):
        seen.append({"name":n,"d":geompath(g,0.3)})
json.dump({"quelle":"Natural Earth (public domain), naturalearthdata.com","w":W,"h":H,
           "proj":{"lon0":LON0,"lat0":LAT0,"top":TOP,"k":K},"laender":laender,"nachbarn":nachbarn,"seen":seen},
          open(OUT,"w",encoding="utf-8"),ensure_ascii=False,separators=(",",":"))
print(len(laender),"BL,",len(nachbarn),"susjeda,",[s["name"] for s in seen], W,H, os.path.getsize(OUT)//1024,"kB")
