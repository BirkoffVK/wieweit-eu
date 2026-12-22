# Provjera: KATALOG_ANIMACIJA.md i animacije.py moraju se slagati 1:1 (pravilo 20. 12. 2026., šifra u imenu funkcije).
#   blender -b --factory-startup --python provjeri_katalog.py
# Javlja:
#   1. funkciju sa šifrom koje nema u katalogu;
#   2. funkciju koju katalog navodi (`Axxx_ime`), a nema je u animacije.py;
#   3. staro ime bez šifre u katalogu (`hoda(`);
#   4. šifru koja je u katalogu "izrađeno", a nema funkciju (osim izrađenih u LKU: lik3_lice);
#   5. javnu funkciju u animacije.py bez šifre.
# Dvostruku šifru i ime bez šifre odbije već dekorator @sifra pri uvozu.
import sys, re
D = r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/kompleti/"
KAT = r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/KATALOG_ANIMACIJA.md"
sys.path.insert(0, D); sys.path.append(r"C:/B_U_26/LKU/A_Tools/blender/AK/gradnja")
import animacije as AN, alati

kat = open(KAT, encoding="utf-8").read()
redovi = {}
for red in kat.split("\n"):
    m = re.match(r"\|\s*(A\d+[a-z]?)\s*\|", red)
    if m: redovi.setdefault(m.group(1), []).append(red)
reg = AN.ANIMACIJE
gr = []
for s, fn in sorted(reg.items()):
    if s not in redovi: gr.append("1. %s %s nema reda u katalogu" % (s, fn.__name__))
imena = {fn.__name__ for fn in reg.values()}
for ime in sorted(set(re.findall(r"`(?:AN\.|animacije\.)?(A\d+[a-z]?_[a-z_0-9]+)", kat))):
    if ime not in imena: gr.append("2. katalog navodi %s, nema ga u animacije.py" % ime)
stara = {n for n, v in vars(AN).items() if callable(v) and getattr(v, "sifra", None) and n != v.__name__}
for ime in sorted(stara):
    if re.search(r"`(?:AN\.|animacije\.)?%s[(`]" % ime, kat): gr.append("3. staro ime u katalogu: %s -> %s" % (ime, getattr(AN, ime).__name__))
for s, rr in sorted(redovi.items()):
    if s in reg: continue
    if any(re.search(r"izrađeno|gotovo", r) for r in rr) and not any("LKU" in r or "lik3_lice" in r for r in rr):
        gr.append("4. %s je u katalogu izrađen, a nema funkciju u animacije.py" % s)
javne = [n for n, v in vars(AN).items() if callable(v) and getattr(v, "__module__", "") == "animacije" and not n.startswith("_")
         and not getattr(v, "sifra", None)]
for n in javne: gr.append("5. javna funkcija bez šifre u animacije.py: %s (šifra ili u alati.py)" % n)
print("PROVJERA KATALOGA: animacija sa šifrom %d, šifri u katalogu %d" % (len(reg), len(redovi)))
for g in gr: print("  ", g)
print("PROVJERA KATALOGA:", "U REDU" if not gr else "%d nalaza" % len(gr))
