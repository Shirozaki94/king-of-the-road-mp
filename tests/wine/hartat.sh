#!/bin/bash
# hartat.sh exe : single-player pe grafica GOG, harta oprita / mare / mica
cd /home/claude/t/g; timeout 170 ./godsp.sh $1.exe >/dev/null 2>&1; export DDA=1; echo "fara harta"; for i in 1 2 3; do python3 cost.py 4; done; for n in mare mica; do ./ui.sh A key Tab; sleep 2; echo "== $n"; for i in 1 2 3 4; do python3 cost.py 4; done; python3 dd.py A 4 | head -6; DISPLAY=:7 import -window root z_$n.png; done
