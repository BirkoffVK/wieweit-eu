#!/bin/bash
# oglas_clean.sh proba_x.py [...]  - filmić za oglas -> Video-Oglas/<FILM>_clean.blend (vidi oglas_clean.py)
B="/c/Program Files/Blender Foundation/Blender 5.2/blender.exe"
K="C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/kompleti"
O="C:/B_U_26/wieweit-eu/A_Doku/AB_Art/Video-Oglas"
cd "$K"
for s in "$@"; do
  sc=$(grep -o 'blender -b [A-Za-z0-9_]*\.blend' "$s" | head -1 | awk '{print $3}')
  ime=$(grep -o '"\(FILM\|PROBA\)_[A-Za-z0-9_]*"' "$s" | head -1 | tr -d '"')
  "$B" -b "$sc" --python oglas_clean.py -- slozi "$s" 2>&1 | grep -E "SPREMLJENO|Error|Traceback" | sed "s|^|[$ime slozi] |"
  "$B" -b "$O/_privremeno/$ime.blend" --python oglas_clean.py -- clean "$s" 2>&1 | grep -E "^CLEAN|OGLAS_CLEAN|Error|Traceback" | sed "s|^|[$ime clean] |"
done
