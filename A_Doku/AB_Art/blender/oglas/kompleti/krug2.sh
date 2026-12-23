#!/bin/bash
# krug2.sh (22. 12. 2026.) - cijelo slaganje JEDNE epizode za "Video -2 krug", staje na prvoj grešci; ništa ne briše:
#   gradnja -> čista scena -> stara _clean u Arhiva -> nova _clean -> finalni modeli -> MP4 postavke -> sličice.
#   bash krug2.sh EP31 SC_03_Cafe_Terrace ep31_golubovi_krug2.py v2 "20 60 120 180 240 300"
#   umjesto skripte "-" = bez gradnje, od postojeće _rad/blender/<EP>_*.blend. Kadrovi se mogu izostaviti (bez sličica).
# Skripta epizode mora imati EA.OUT = ".../Video -2 krug/_rad/blender/". Radi samo na navedenoj epizodi.
set -u
EP=$1; SC=$2; SKR=$3; VER=${4:-v2}; KAD=${5:-}
cd "$(dirname "$0")"
B="/c/Program Files/Blender Foundation/Blender 5.2/blender.exe"
PY="/c/Users/novar/AppData/Local/Python/bin/python.exe"
V="${KRUG2_MAPA:-C:/B_U_26/wieweit-eu/A_Doku/AB_Art/Video -2 krug}"; R="$V/_rad"; mkdir -p "$R/blender" "$V/Arhiva" "$R/slicice"
LOG="$R/log_$EP.txt"; : > "$LOG"
BEZ1="import bpy; bpy.context.preferences.filepaths.save_version=0"
korak() { local ime=$1 izlaz k; shift; izlaz=$("$@" 2>&1); k=$?; printf -- '--- %s\n%s\n' "$ime" "$izlaz" >> "$LOG"
  if [ $k -ne 0 ] || grep -qE "Traceback|^[A-Za-z]*Error:" <<< "$izlaz"; then echo "GREŠKA: $ime"; grep -E -A12 "Traceback|^[A-Za-z]*Error:" <<< "$izlaz" | tail -25; exit 1; fi
  grep -E "^SPREM|kadrovi|^CLEAN|nepovezani|^FINALNI pov|^MP4" <<< "$izlaz" | cut -c1-600; echo "ok: $ime"; }
[ "$SKR" = "-" ] || korak "gradnja" "$B" -b "$SC.blend" --python "$SKR" -- spremi
F=$(ls -t "$R/blender/${EP}_"*.blend | head -1); IME=$(basename "$F" .blend); C="$R/Video-Out-clean/${IME}_clean.blend"; N="$V/${IME}_clean.blend"
korak "čista scena" "$B" -b "$F" --python clean_epizoda.py -- "$EP"
[ "$C" -nt "$F" ] || { echo "GREŠKA: čista scena nije nova ($C)"; exit 1; }
if [ -e "$N" ]; then A="$V/Arhiva/${IME}_clean_$(date +%Y-%m-%d_%H%M%S).blend"; mv -n "$N" "$A"; echo "arhiva: $A"; fi
korak "spremanje" "$B" -b "$C" --python-expr "import bpy; bpy.ops.wm.save_as_mainfile(filepath=r'$N', relative_remap=True)"
korak "finalni modeli" "$B" -b "$N" --python-expr "$BEZ1" --python finalni.py -- povezi spremi
korak "kamera oglasa" "$B" -b "$N" --python-expr "$BEZ1" --python oglas_kamera.py -- spremi   # samo ako je skripta zove (oglasi EP41+)
korak "svjetlo skeča" "$B" -b "$N" --python-expr "$BEZ1" --python skec_svjetlo.py -- spremi   # samo skečevi s popisa u skripti
korak "MP4 postavke" "$B" -b "$N" --python-expr "$BEZ1" --python mp4_proba.py -- spremi "$VER"
korak "prikaz" "$B" -b "$N" --python-expr "$BEZ1" --python prikaz_rendered.py -- spremi
if [ -n "$KAD" ]; then
  S="$R/slicice/${EP}_$(date +%Y-%m-%d_%H%M%S)"; mkdir -p "$S"; G=("" "" ""); i=0
  for f in $KAD; do G[$((i % 3))]+=" $f"; i=$((i + 1)); done
  for g in "${G[@]}"; do [ -n "$g" ] && "$B" -b "$N" --python slicice.py -- "$S" $g > /dev/null 2>&1 & done; wait
  "$PY" -I - "$S" "$EP" <<'P'
import sys, glob
from PIL import Image
F = sorted(glob.glob("%s/%s_*.png" % (sys.argv[1], sys.argv[2]))); W = Image.new("RGB", (270 * max(1, len(F)), 480))
for i, f in enumerate(F): W.paste(Image.open(f).convert("RGB"), (270 * i, 0))
W.save(sys.argv[1] + "/sve.png"); print("slicice:", sys.argv[1] + "/sve.png", [f[-8:-4] for f in F])
P
fi
echo "GOTOVO: $N"
