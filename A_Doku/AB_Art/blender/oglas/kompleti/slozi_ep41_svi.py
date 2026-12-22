# slozi_ep41_svi.py (22. 12. 2026.) - složi oglas EP41 na svim jezicima iz jednog 3D rendera, jezik po jezik
#   python slozi_ep41_svi.py              -> svi jezici koji nedostaju ili su stariji od zadnje izmjene build_ep41.py (ostale preskače, smije se prekinuti s Ctrl+C i ponovno pokrenuti)
#   python slozi_ep41_svi.py fr it        -> samo ti jezici, i ako već postoje (npr. nakon ispravka teksta)
import glob, os, struct, subprocess, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_ep41 as B, oglas_natpisi as ON
try: sys.stdout.reconfigure(encoding="utf-8")
except Exception: pass

CILJ = ON.PROBA + "E41-Oglas-41/"
RADNO = ON.RAD + "EP41/gotovo/"                             # video se najprije slaže ovdje, u CILJ dolazi tek kad je cijeli
IME = "EP41-Oglas_%s_1080.mp4"


def mjera(put):
    """širina i visina iz zaglavlja MP4 datoteke"""
    b = open(put, "rb").read(); i = b.find(b"tkhd")
    return tuple(v >> 16 for v in struct.unpack(">II", b[i + 80:i + 88])) if i > 0 else (0, 0)


def nadji_video():
    """najnoviji 3D render EP41 u punoj veličini, kako god se zvao"""
    k = [f for f in glob.glob(ON.PROBA + "EP41-Aerodrom_*0001-0408.mp4") if mjera(f) == (1080, 1920)]
    if not k: sys.exit("Nema 3D rendera EP41 u punoj veličini (1080 x 1920) u " + ON.PROBA + "\nNajprije Render Animation u EP41_Aerodrom_Dijaspora_1080_clean.blend.")
    return max(k, key=os.path.getmtime)


def main():
    trazeni = sys.argv[1:]; krivi = [j for j in trazeni if j not in B.TEKST]
    if krivi: sys.exit("Nepoznat jezik: %s\nPostoje: %s" % (" ".join(krivi), " ".join(B.TEKST)))
    VIDEO = nadji_video(); print("3D video:", VIDEO)
    os.makedirs(CILJ, exist_ok=True); os.makedirs(RADNO, exist_ok=True)
    izmjena = os.path.getmtime(B.__file__)
    gotov = lambda j: os.path.exists(CILJ + IME % j) and os.path.getsize(CILJ + IME % j) > 100000 and os.path.getmtime(CILJ + IME % j) > izmjena
    posao = trazeni or [j for j in B.TEKST if not gotov(j)]; greske = []; t0 = time.time()
    print("Za složiti: %d od %d jezika" % (len(posao), len(B.TEKST)), flush=True)
    for i, j in enumerate(posao, 1):
        t = time.time(); print("[%2d/%d] %-6s ... " % (i, len(posao), j), end="", flush=True)
        r = subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "build_ep41.py"), "--jezik", j, "--oznaka", "1080", "--iste-slicice", "--video", VIDEO, "--izlaz", RADNO],
                           capture_output=True, text=True, encoding="utf-8", errors="replace")
        if r.returncode or not os.path.exists(RADNO + IME % j):
            greske.append(j); print("GREŠKA\n" + (r.stdout + r.stderr)[-800:], flush=True); continue
        os.replace(RADNO + IME % j, CILJ + IME % j)
        print("gotovo za %d s, još oko %d min" % (time.time() - t, round((time.time() - t0) / i * (len(posao) - i) / 60)), flush=True)
    print("\nU mapi je %d od %d videa: %s" % (sum(map(gotov, B.TEKST)), len(B.TEKST), CILJ))
    if greske: print("Nije uspjelo:", " ".join(greske), "- pokreni skriptu još jednom.")


if __name__ == "__main__":
    try: main()
    except KeyboardInterrupt: print("\nPrekinuto. Ponovno pokretanje nastavlja gdje je stalo.")
