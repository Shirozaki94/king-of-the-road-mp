#!/bin/bash
# godsp.sh exe : single-player pe grafica GOG; masoara cadrul la poarta (panou) si pe drum
cd /home/claude/t/g; export DDA=1; ./rst.sh; python3 mk.py ../$1 v16.exe; cp v16.exe A/; cp "/mnt/user-data/uploads/Hard Truck 2/ddraw.dll" A/
(./run.sh A v16.exe >/dev/null 2>&1 &); sleep 28; ./ui.sh A key Return; sleep 3; ./ui.sh A key Return; sleep 32
python3 panou.py 40
