"""Wie weit? – Sprint 24: zvukovi igre, generirani programom (odluka Kresimira 23. 11. 2026: varijanta A, bez licenci).
Svaki zvuk je kratka sinteza (sinus/šum + ovojnica). Izlaz: mp3 (mono, 44,1 kHz) – ime datoteke je fiksno, pa se svaki
zvuk kasnije može zamijeniti boljim bez promjene koda (web/public/klang/<ime>.mp3).
Pokretanje: python3 erzeugen.py <izlazna_mapa>
"""
import sys, os, subprocess, tempfile
import numpy as np
from scipy.io import wavfile

SR = 44100
rng = np.random.default_rng(23)

def t(d): return np.arange(int(SR * d)) / SR
def env(n, a=0.005, r=0.08, d=None):
    """ADSR-light: attack a s, release r s (linearno), sustain između."""
    e = np.ones(n)
    na, nr = max(1, int(SR * a)), max(1, int(SR * r))
    e[:na] = np.linspace(0, 1, na)
    e[-nr:] *= np.linspace(1, 0, nr)
    return e
def exp_dec(n, tau): return np.exp(-np.arange(n) / (SR * tau))
def ton(f, d, harm=(1.0,), tau=None, a=0.005, r=0.05, vib=0.0, vibf=5.5):
    x = t(d)
    ph = 2 * np.pi * f * x + (vib * np.sin(2 * np.pi * vibf * x) if vib else 0)
    s = sum(h * np.sin((k + 1) * ph) for k, h in enumerate(harm))
    s = s * env(len(x), a, r)
    if tau: s *= exp_dec(len(x), tau)
    return s
def glide(f0, f1, d, harm=(1.0,), a=0.01, r=0.08, kurve="exp"):
    x = t(d)
    f = f0 * (f1 / f0) ** (x / d) if kurve == "exp" else f0 + (f1 - f0) * x / d
    ph = 2 * np.pi * np.cumsum(f) / SR
    s = sum(h * np.sin((k + 1) * ph) for k, h in enumerate(harm))
    return s * env(len(x), a, r)
def rauschen(d, lp=None, hp=None):
    n = rng.standard_normal(int(SR * d))
    if lp or hp:
        from scipy.signal import butter, sosfilt
        if lp and hp: sos = butter(2, [hp, lp], btype="band", fs=SR, output="sos")
        elif lp: sos = butter(2, lp, btype="low", fs=SR, output="sos")
        else: sos = butter(2, hp, btype="high", fs=SR, output="sos")
        n = sosfilt(sos, n)
    return n / (np.abs(n).max() + 1e-9)
def stille(d): return np.zeros(int(SR * d))
def kette(*teile): return np.concatenate(teile)
def mix(*teile):
    n = max(len(p) for p in teile)
    out = np.zeros(n)
    for p in teile: out[:len(p)] += p
    return out
def norm(s, spitze=0.5):
    s = s - np.mean(s)
    m = np.abs(s).max()
    return s / m * spitze if m > 0 else s

Z = {}
# --- vozila (točan odgovor): od tihog i kratkog prema većem; trajanje ≤ ~1 s ---
# zu Fuß: dva meka koraka
schritt = lambda: mix(rauschen(0.07, lp=900) * exp_dec(int(SR * 0.07), 0.018), 0.6 * ton(110, 0.07, tau=0.02))
Z["zu_fuss"] = kette(schritt(), stille(0.16), 0.85 * schritt())
# Fahrrad: zvonce (dva udarca, metalni alikvoti)
klingel = lambda: mix(ton(2350, 0.45, harm=(1, 0.0, 0.35, 0, 0.15), tau=0.12, a=0.001, r=0.05), 0.5 * ton(3720, 0.3, tau=0.07, a=0.001))
Z["fahrrad"] = kette(klingel(), stille(0.02), 0.9 * klingel())
# Bus: dvotonska sirena (kvarta), pomalo hrapava
Z["bus"] = kette(ton(311, 0.26, harm=(1, .5, .35, .2), a=0.02, r=0.04), ton(415, 0.34, harm=(1, .5, .35, .2), a=0.01, r=0.12))
# Auto: dva kratka „tuut“
hupe = lambda d: mix(ton(440, d, harm=(1, .6, .4, .25, .15), a=0.01, r=0.03), ton(554, d, harm=(1, .5, .3), a=0.01, r=0.03))
Z["auto"] = kette(hupe(0.12), stille(0.07), hupe(0.22))
# Zug: zviždaljka (dvoglas s blagim vibratom i šumom pare)
pfiff = mix(ton(880, 0.75, harm=(1, .25), a=0.04, r=0.25, vib=0.6), 0.8 * ton(1108, 0.75, harm=(1, .2), a=0.04, r=0.25, vib=0.6),
            0.08 * rauschen(0.75, lp=6000, hp=2000) * env(int(SR * 0.75), 0.05, 0.3))
Z["zug"] = pfiff
# Schnellzug: prolazni šum (Doppler) + gornji ton
vorbei = rauschen(0.9, lp=3500, hp=300) * np.hanning(int(SR * 0.9)) ** 1.5
Z["schnellzug"] = mix(vorbei, 0.35 * glide(1250, 820, 0.9, harm=(1, .3), a=0.15, r=0.3))
# Flugzeug: mlazni šum koji raste i pada + niski ton
jet = rauschen(1.0, lp=2500, hp=150) * np.hanning(int(SR * 1.0))
Z["flugzeug"] = mix(jet, 0.3 * glide(180, 140, 1.0, harm=(1, .5, .3), a=0.2, r=0.4))
# Rakete: uzlazni „vuuum“ + praskanje na kraju
Z["rakete"] = mix(0.7 * glide(160, 1900, 0.85, harm=(1, .4, .2), a=0.02, r=0.12), 0.35 * rauschen(0.85, lp=5000, hp=500) * np.linspace(0.2, 1, int(SR * .85)),
                  kette(stille(0.8), 0.6 * ton(1760, 0.25, harm=(1, .3), tau=0.06, a=0.001), ))
# --- ostalo ---
# Signalstörung: dva tiha silazna tona, bez zujanja
Z["signal"] = kette(ton(392, 0.16, harm=(1, .2), a=0.01, r=0.08), stille(0.03), ton(330, 0.24, harm=(1, .2), a=0.01, r=0.15))
# Ziel: kolodvorski gong – tri tona (vlastiti redoslijed, ne kopija poznatih najava)
gong = lambda f, d: ton(f, d, harm=(1, .45, .2, .1), tau=0.45, a=0.003, r=0.2)
Z["ziel"] = mix(gong(784, 1.3), kette(stille(0.32), gong(659, 1.0)), kette(stille(0.64), gong(988, 1.1)))
# Radar: škljocaj kamere + kratki bljesak
klick = rauschen(0.03, hp=2500) * exp_dec(int(SR * .03), 0.004)
Z["radar"] = kette(klick, stille(0.05), 0.7 * klick, stille(0.02), 0.25 * glide(2600, 5200, 0.18, a=0.002, r=0.12))
# Erfolg: kratka fanfara (dur arpeggio)
blech = lambda f, d: ton(f, d, harm=(1, .7, .5, .3, .2), a=0.015, r=0.06)
Z["erfolg"] = kette(blech(523, 0.11), blech(659, 0.11), blech(784, 0.11), blech(1047, 0.42) * env(int(SR * .42), .01, .3))
# Duel
Z["duell_tick"] = ton(1500, 0.05, harm=(1, .3), tau=0.012, a=0.001, r=0.02)
Z["duell_richtig"] = kette(ton(880, 0.09, harm=(1, .3), a=0.003, r=0.03), ton(1319, 0.2, harm=(1, .3), a=0.003, r=0.15))
Z["duell_falsch"] = kette(ton(311, 0.12, harm=(1, .4, .2), a=0.005, r=0.04), ton(233, 0.26, harm=(1, .4, .2), a=0.005, r=0.18))
Z["duell_sieg"] = kette(blech(523, 0.12), blech(659, 0.12), blech(784, 0.12), mix(blech(1047, 0.6), 0.6 * blech(784, 0.6)) * env(int(SR * .6), .01, .45))
Z["duell_niederlage"] = kette(ton(392, 0.22, harm=(1, .3), a=0.01, r=0.05), ton(370, 0.22, harm=(1, .3), a=0.01, r=0.05),
                              ton(349, 0.5, harm=(1, .3), a=0.01, r=0.35, vib=0.25, vibf=5))

# glasnoća: „tiho i kratko“ – vršna razina po vrsti (ostatak regulira igra, gain 0,6)
SPITZE = {"duell_tick": 0.35, "zu_fuss": 0.55, "signal": 0.4, "radar": 0.55}

if __name__ == "__main__":
    ziel = sys.argv[1] if len(sys.argv) > 1 else "out"
    os.makedirs(ziel, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        for name, s in Z.items():
            s = norm(np.asarray(s, dtype=np.float64), SPITZE.get(name, 0.6))
            s = np.concatenate([s, np.zeros(int(SR * 0.02))])  # kratka tišina na kraju (mp3 bez klika)
            w = os.path.join(tmp, name + ".wav")
            wavfile.write(w, SR, (s * 32767).astype(np.int16))
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", w, "-ac", "1", "-ar", "44100", "-b:a", "64k",
                            os.path.join(ziel, name + ".mp3")], check=True)
            print(f"{name:18s} {len(s) / SR:.2f} s")
