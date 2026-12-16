# Fooocus slike → webp/<šifra>.webp (512 × 512). Kresimir 15. 12. 2026.
# Fooocus ne zna sam imenovati izlaznu datoteku. Svaki prompt u wildcards/ je jedinstven, pa skripta iz slike pročita prompt
# (metapodaci u slici ili log.html u mapi dana) i preko prompt_kodovi.json nađe šifru (ili više šifri iste slike).
#
#   C:\A_Flutter\lllyasviel-Fooocus-8da1d3f\venv\Scripts\python.exe preimenuj.py C:\A_Flutter\lllyasviel-Fooocus-8da1d3f\outputs [--ponovo]
# (Fooocusov venv ima Pillow 10.4; običan py ga nema.) Testirano 15. 12. na lažnom log.html u Fooocusovom obliku (2.5.5).
#
# Pravila: više slika za isti prompt → uzima se NAJNOVIJA (ponovno generirana = ona koju želiš).
# Postojeća webp/<šifra>.webp se ne dira bez --ponovo.  Izvještaj: izvjestaj.txt (nedostaje, nepoznato).
import html, json, re, sys
from pathlib import Path
from PIL import Image

sys.stdout.reconfigure(encoding="utf-8")

D = Path(__file__).resolve().parent
VEL = 512
KVALITETA = 80
SLIKE = {".png", ".jpg", ".jpeg", ".webp"}

if len(sys.argv) < 2:
    sys.exit(__doc__ or "upotreba: preimenuj.py <mapa outputs> [--ponovo]")
izvor = Path(sys.argv[1])
ponovo = "--ponovo" in sys.argv
pk = json.loads((D / "prompt_kodovi.json").read_text(encoding="utf-8"))
prompti = sorted(pk, key=len, reverse=True)  # najdulji prvi (nijedan nije dio drugog, ali za svaki slučaj)


def nadji(tekst: str):
    if not tekst:
        return None
    tekst = html.unescape(tekst)
    if tekst.strip() in pk:
        return tekst.strip()
    for p in prompti:
        if p in tekst:
            return p
    return None


def iz_metapodataka(slika: Path):
    try:
        with Image.open(slika) as im:
            tekstovi = [str(v) for v in (im.info or {}).values() if isinstance(v, (str, bytes))]
            ex = im.getexif()
            for tag in (0x010E, 0x9286, 0x0131):  # ImageDescription, UserComment, Software
                if tag in ex:
                    v = ex[tag]
                    tekstovi.append(v.decode("utf-8", "ignore") if isinstance(v, bytes) else str(v))
    except Exception:
        return None
    for t in tekstovi:
        try:  # Fooocus shema: JSON s ključem "prompt"
            j = json.loads(t)
            if isinstance(j, dict) and nadji(j.get("prompt", "")):
                return nadji(j["prompt"])
        except Exception:
            pass
        p = nadji(t)
        if p:
            return p
    return None


def iz_loga(mapa: Path):
    # log.html: između imena jedne slike i imena sljedeće stoji njezin prompt
    m = {}
    log = mapa / "log.html"
    if not log.exists():
        return m
    t = html.unescape(log.read_text(encoding="utf-8", errors="ignore"))
    imena = list(re.finditer(r"[\w\-]+\.(?:png|jpe?g|webp)", t))
    for i, x in enumerate(imena):
        kraj = imena[i + 1].start() if i + 1 < len(imena) else len(t)
        p = nadji(t[x.end():kraj])
        if p and x.group(0) not in m:
            m[x.group(0)] = p
    return m


nadjeno = {}  # prompt → (vrijeme, slika)
nepoznato = []
for mapa in sorted({p.parent for p in izvor.rglob("*") if p.suffix.lower() in SLIKE}):
    log = iz_loga(mapa)
    for s in sorted(mapa.iterdir()):
        if s.suffix.lower() not in SLIKE:
            continue
        p = iz_metapodataka(s) or log.get(s.name)
        if not p:
            nepoznato.append(str(s))
            continue
        t = s.stat().st_mtime
        if p not in nadjeno or t > nadjeno[p][0]:
            nadjeno[p] = (t, s)

izlaz = D / "webp"
izlaz.mkdir(exist_ok=True)
upisano = preskoceno = 0
for p, (_, s) in nadjeno.items():
    kodovi = pk[p]
    if not ponovo and all((izlaz / f"{k}.webp").exists() for k in kodovi):
        preskoceno += 1
        continue
    with Image.open(s) as im:
        im = im.convert("RGB")
        w, h = im.size
        a = min(w, h)  # kvadrat iz sredine, pa 512 × 512
        im = im.crop(((w - a) // 2, (h - a) // 2, (w - a) // 2 + a, (h - a) // 2 + a)).resize((VEL, VEL), Image.LANCZOS)
        for k in kodovi:
            im.save(izlaz / f"{k}.webp", "WEBP", quality=KVALITETA, method=6)
    upisano += 1

svi = {k for ks in pk.values() for k in ks}
ima = {f.stem for f in izlaz.glob("*.webp")}
nedostaje = sorted(svi - ima)
(D / "izvjestaj.txt").write_text(
    f"slika nađeno {len(nadjeno)}, upisano {upisano}, preskočeno (već postoji) {preskoceno}\n"
    f"šifri s webp {len(ima & svi)} / {len(svi)}\n"
    f"\n## nepoznate slike ({len(nepoznato)}) – prompt nije iz wildcards/\n" + "\n".join(nepoznato) +
    f"\n\n## šifre bez slike ({len(nedostaje)})\n" + "\n".join(nedostaje) + "\n",
    encoding="utf-8",
)
print(f"nađeno {len(nadjeno)}, upisano {upisano}, preskočeno {preskoceno}, nepoznato {len(nepoznato)}; šifri s webp {len(ima & svi)}/{len(svi)} → izvjestaj.txt")
