# Ispravak modela: izgradi samo zadane kitove u kitovi/<KIT>.blend - sve scene i filmići ih povezuju i vide ispravak
# čim se otvore (File > Revert ako je datoteka otvorena). Bez argumenata: svi kitovi.
#   bash gradi_kit.sh UL_Kit            bash gradi_kit.sh DB_Kit EK_Kit
B="/c/Program Files/Blender Foundation/Blender 5.2/blender.exe"
cd "$(dirname "$0")"
KITOVI="${@:-PR_Kit KO_Kit UL_Kit IN_Kit AE_Kit BU_Kit DB_Kit EK_Kit KU_Kit KH_Kit PK_Kit UR_Kit VL_Kit}"
for k in $KITOVI; do
  "$B" -b --factory-startup --python kitovi.py -- gradi $k 2>&1 | grep -E "^KIT|Traceback|Error" | cut -c1-120
done
