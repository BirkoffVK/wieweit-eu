#!/bin/bash
# Prijevod + SQL + provjera jedne IR regije (iz B_App): bash tools/izdanje/ir_slozi.sh US-SC mxs 20261227320300
R=$1; J=$2; S=$3; { py -X utf8 tools/izdanje/prijevod_agenti.py 04 $R $J spoji | cut -c1-900 && py -X utf8 tools/izdanje/izdanje.py 04 ir $R prijevod-spoji && py -X utf8 tools/izdanje/izdanje.py 04 ir $R sql --vrijeme $S && py -X utf8 tools/izdanje/sql_provjera.py 04 $R $S; } 2>&1
