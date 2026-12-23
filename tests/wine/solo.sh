#!/bin/bash
cd /home/claude/t/g; pkill -f "[e]xplorer.exe .desktop"; for e in v9.exe orig.exe v10.exe v11.exe v12.exe v13.exe v14.exe v15.exe t.exe; do pkill -x $e; done; sleep 1
(./run.sh A $1 &); sleep ${2:-22}
./ui.sh A click 713 266; sleep 4; ./ui.sh A click 385 365; sleep 1; ./ui.sh A click 402 453; sleep 3; ./ui.sh A click 450 437; sleep 4;  ./ui.sh A click 330 370
