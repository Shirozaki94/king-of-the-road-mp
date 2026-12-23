#!/bin/bash
# startmp.sh exe : start both, create + join session, both ready & start
cd /home/claude/t/g; pkill -f "[e]xplorer.exe .desktop"; pkill -x king.exe; for e in v9.exe orig.exe v10.exe t.exe; do pkill -x $e; done; sleep 2
(./run.sh A $1 &); (./run.sh B ${2:-$1} &); sleep 30
for m in A B; do ./ui.sh $m click 711 264; done; sleep 4
./ui.sh A click 385 365; sleep 1; ./ui.sh A click 402 453; sleep 3; ./ui.sh A click 450 437; sleep 5
./ui.sh B click 385 365; sleep 1; ./ui.sh B click 502 453; sleep 4; ./ui.sh B click 402 376; sleep 5; ./shot.sh
