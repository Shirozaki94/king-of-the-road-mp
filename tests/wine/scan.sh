#!/bin/bash
# scenariul lui Chris: PC-ul da Scania la schimb in parcare si pleaca, laptopul vine si o cumpara
cd /home/claude/t/g
python3 mv.py A -3000 -4668 21.0; sleep 4; python3 sh.py 12 400000 >/dev/null; ./ui.sh A key KP_Add .4; sleep 3
python3 mv.py A -2960 -4640 21.0; python3 mv.py B -2998 -4661 21.0; sleep 6; python3 dl.py; python3 sh.py 12 | grep B; ./shot.sh; cp ab.png ab0.png
./ui.sh B key KP_Add .4; sleep 3; python3 sh.py 5 | grep B; python3 dl.py; ./shot.sh; cp ab.png ab1.png
