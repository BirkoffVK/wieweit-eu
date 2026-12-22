# Obnova SVEGA (rijetko - npr. nova scena ili promjena rasporeda): svi kitovi, scene SC_01-SC_10 i probe/filmići, bez rendera.
# Za ispravak jednog modela NE treba: bash gradi_kit.sh <KIT> (scene i filmići povezuju kitove iz kitovi/).
# bash obnovi_sve.sh
B="/c/Program Files/Blender Foundation/Blender 5.2/blender.exe"
cd "$(dirname "$0")"
bash gradi_kit.sh
for s in sc01 sc02 sc03 sc04 sc05 sc06 sc07 sc08 sc09 sc10; do
  "$B" -b --factory-startup --python run_scena.py -- $s 0 2>&1 | grep -E "^REZ|Traceback|Error" | cut -c1-80 | sed "s/^/$s /"
done
for p in "SC_05_Living_Room proba_animacije" "SC_05_Living_Room proba_film" "SC_05_Living_Room proba_reakcije" \
         "SC_10_Office proba_stolica" "SC_10_Office proba_racunalo" "SC_02_Bus_Interior proba_stup" "SC_07_Park proba_klupa" "SC_01_City_Bus_Stop proba_stajaliste" "SC_05_Living_Room proba_dva" "SC_03_Cafe_Terrace proba_kava" "SC_01_City_Bus_Stop proba_hod" "SC_04_Train_Interior proba_vlak" "SC_01_City_Bus_Stop proba_drugi1" "SC_03_Cafe_Terrace proba_stol" "SC_04_Train_Interior proba_prozor" "SC_08_Airport proba_kofer"; do
  set -- $p
  "$B" -b $1.blend --python $2.py -- spremi 2>&1 | grep -E "SPREMLJENO|Traceback|Error" | cut -c1-120
done
