# build_ep46.py (22. 12. 2026.) - natpisi za EP46 "Mozak prije i poslije prve kave"; alat i naredbe: oglas_natpisi.py
# Mijenjaju se samo TEKST i CONFIG; 3D se ne renderira ponovno. Vremena su sličice 3D videa (24/s).
#   python build_ep46.py --jezik de          -> njemačka verzija (bez --jezik: hr); novi jezik = novi blok u TEKST
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import oglas_natpisi as ON

# pitanje i odgovori: napisao Claude (Kresimir 22. 12.: smije); isti put od oko 500 km -> pješice +7 km, raketa +87 km (V-46, dio B)
# nazivi vozila i rečenica o rijetkosti kao u aplikaciji (ui_texte: fahrzeug.zu_fuss, fahrzeug.rakete, worker.heute_text)
TEKST = dict(
    hr=dict(pitanje="Nabroji topli napitak.", prije="Prije kave", kava="Kava", pjesice="pješice", traka="Što rjeđi odgovor, to dalje stigneš.",
            poslije="Poslije kave", rijetko="Mate čaj", raketa="raketa", naslov="Jutarnji trening za mozak", podnaslov="3 besplatne vožnje svaki dan"),
    de=dict(pitanje="Nenne ein Heißgetränk.", prije="Vor dem Kaffee", kava="Kaffee", pjesice="zu Fuß", traka="Je seltener die Antwort, desto weiter kommst du.",
            poslije="Nach dem Kaffee", rijetko="Mate-Tee", raketa="Rakete", naslov="Morgentraining fürs Gehirn", podnaslov="Jeden Tag 3 Fahrten kostenlos"),
)


def config(jezik):
    T = TEKST[jezik]
    return dict(
        ep="EP46", jezik=jezik, slicica=408,
        pitanje=dict(tekst=T["pitanje"], od=1, do=326),
        kartice=[
            dict(oznaka=T["prije"], odgovor=T["kava"], vozilo="zu_fuss", naziv=T["pjesice"], km="+7 km", od=54, do=190),
            dict(traka=T["traka"], od=200, do=260),
            dict(oznaka=T["poslije"], odgovor=T["rijetko"], vozilo="rakete", naziv=T["raketa"], km="+87 km", jak=True, od=264, do=326),
        ],
        poziv=dict(naslov=T["naslov"], podnaslov=T["podnaslov"], domena="wieweit.com", od=328),
    )


if __name__ == "__main__": ON.glavna(config(sys.argv[sys.argv.index("--jezik") + 1] if "--jezik" in sys.argv else "hr"))
