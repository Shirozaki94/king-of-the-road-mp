#!/bin/bash
# menu.sh : doar meniul MULTIPLAYER pe A, 4 poze: pornire, stanga, culoare, stanga
cd /home/claude/t/g; pkill -f "[e]xplorer.exe .desktop"; pkill -x v16.exe; sleep 2; python3 mk.py ../v17h.exe v16.exe; cp v16.exe A/; cp v16.exe B/; (./run.sh A v16.exe >/dev/null 2>&1 &) ; sleep 24; ./ui.sh A click 711 264; sleep 3; ./shot.sh; cp ab.png m0.png; ./ui.sh A click 339 215; sleep 1; ./shot.sh; cp ab.png m1.png; ./ui.sh A click 440 321; sleep 1; ./shot.sh; cp ab.png m2.png; ./ui.sh A click 339 215; sleep 1;  ./shot.sh; python3 -c "
from PIL import Image
c=Image.new('RGB',(1600,1200))
for i,n in enumerate(['m0','m1','m2','ab']): c.paste(Image.open(n+'.png').convert('RGB').crop((0,0,800,600)),(800*(i%2),600*(i//2)))
c.save('cc.png')"; grep -a Unhandled A.out
