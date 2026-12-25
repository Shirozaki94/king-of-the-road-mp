#!/bin/bash
# startmp.sh exe : start both, create + join session, both ready & start
cd /home/claude/t/g; pkill -f "[e]xplorer.exe .desktop"; pkill -x king.exe; for e in v9.exe orig.exe v10.exe v11.exe v12.exe v13.exe v14.exe v15.exe v16.exe t.exe; do pkill -x $e; done; sleep 2
(./run.sh A $1 &); (./run.sh B ${2:-$1} &); sleep 30
for m in A B; do ./ui.sh $m click 711 264; done; sleep 4
for i in $(seq ${LA:-0}); do ./ui.sh A click 339 215; sleep 0.7; done; for i in $(seq ${LB:-0}); do ./ui.sh B click 339 215; sleep 0.7; done; ./ui.sh A click 385 365; sleep 1; ./ui.sh A click 402 453; sleep 3; [ -n "$SIM" ] && { ./ui.sh A click 498 271; sleep 1; }; ./ui.sh A click 450 437; sleep 5
./ui.sh B click 385 365; sleep 1; ./ui.sh B click 502 453; sleep 4; for c in ${IP:-1 9 2 period 1 6 8 period 7 7 period 1}; do ./ui.sh B key $c; sleep 0.15; done; sleep 1; ./shot.sh; cp ab.png ip.png; ./ui.sh B click 402 376; sleep 5; ./shot.sh
