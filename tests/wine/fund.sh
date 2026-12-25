#!/bin/bash
# fund.sh : pe A se deschide alta fereastra, cu acceleratia apasata; apoi se inchide
cd /home/claude/t/g; ./ui.sh A down Up; sleep 5; python3 vit.py; (export DISPLAY=:7 WINEPREFIX=$PWD/pfx WINEARCH=win32 WINEDEBUG=-all; ip netns exec ga wine explorer /desktop=ht2,1024x768 notepad.exe >/dev/null 2>&1 &); sleep 7; ./ui.sh A up Up; for i in 1 2 3; do python3 vit.py; done; ./shot.sh; cp ab.png m0.png; ./chk.sh; python3 cop2.py
pkill -f notepad.exe; ./inapoi.sh >/dev/null; sleep 2; ./shot.sh; python3 vit.py; ./ui.sh A down Up; sleep 5; python3 vit.py; ./ui.sh A up Up; python3 -c "
from PIL import Image
c=Image.new('RGB',(1600,960))
for i,n in enumerate(['m0','ab']): c.paste(Image.open(n+'.png').convert('RGB').crop((0,0,1600,480)),(0,480*i))
c.save('cc.png')"
