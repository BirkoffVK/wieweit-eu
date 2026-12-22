# build_ep46.py (22. 12. 2026.) - natpisi za EP46 "Mozak prije i poslije prve kave"; alat i naredbe: oglas_natpisi.py
# Mijenja se samo CONFIG; 3D se ne renderira ponovno. Vremena su sličice 3D videa (24/s).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import oglas_natpisi as ON

CONFIG = dict(
    ep="EP46", jezik="hr", slicica=408,
    # pitanje i odgovori: napisao Claude (Kresimir 22. 12.: smije); isti put od oko 500 km -> pješice +7 km, raketa +87 km (V-46, dio B)
    pitanje=dict(tekst="Nabroji topli napitak.", od=1, do=326),
    kartice=[
        dict(oznaka="Prije kave", odgovor="Kava", vozilo="zu_fuss", naziv="pješice", km="+7 km", od=54, do=190),
        dict(traka="Što rjeđi odgovor, to dalje stigneš.", od=200, do=260),
        dict(oznaka="Poslije kave", odgovor="Mate čaj", vozilo="rakete", naziv="raketa", km="+87 km", jak=True, od=264, do=326),
    ],
    poziv=dict(naslov="Jutarnji trening za mozak", podnaslov="3 besplatne vožnje svaki dan", domena="wieweit.com", od=328),
    verzije=dict(
        tiktok=dict(slova=1.0),
        facebook=dict(slova=1.15, usporeno=[(148, 168, 2.5), (344, 408, 1.85)]),     # samo gdje lik gotovo miruje: šalica na ustima, završni osmijeh
    ),
)

if __name__ == "__main__": ON.glavna(CONFIG)
