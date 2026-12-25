#!/bin/bash
# godsp.sh exe : single-player pe grafica GOG; masoara cadrul la poarta (panou) si pe drum
cd /home/claude/t/g; export DDA=1; ./rst.sh; python3 mk.py ../$1 v16.exe; cp v16.exe A/; cp "/mnt/user-data/uploads/Hard Truck 2/ddraw.dll" A/
(./run.sh A v16.exe >/dev/null 2>&1 &); sleep 28; ./ui.sh A key Return; sleep 3; ./ui.sh A key Return; sleep 32
python3 cost.py 8; python3 mv.py A -3005 -4616.8 20.8 >/dev/null; sleep 2; DISPLAY=:7 import -window root z0.png; python3 cost.py 8; [ -n "$2" ] && python3 dd.py A 6; python3 mv.py A -2975 -4640 20.8 >/dev/null; sleep 3; python3 cost.py 8; DISPLAY=:7 import -window root z1.png; convert z0.png z1.png +append -resize 60% cc.png; grep -a Unhandled A.out
