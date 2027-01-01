#!/bin/bash
# langa.sh exe "cfg internet" : B porneste la 15 m de A, in SouthGate; compara pozitiile si cauta masini suprapuse
cd /home/claude/t/g; cp ../$1 ../vec.exe; if grep -q "WestWood" /dev/null || python3 vecini.py ../vec.exe -3007.5 -4615 2>/dev/null; then :; fi
NOSTART=1 ./pornire.sh vec.exe 30 10 0 0 200; pkill -f "python3 doidrum[e]ti.py"; echo "$2" > /tmp/net.cfg; sleep 8; python3 copie.py | tail -2
(VAZ=5 LENT=3.5 setsid nohup python3 doidrumeti.py 240 0 0 > /tmp/dr8.txt 2>&1 &); sleep 20
python3 lag.py 30 | tail -2; python3 copie.py | tail -2; python3 sinc.py 50; python3 suprapuse.py 50 | tail -3; tail -1 /tmp/net.txt; ls ?/crash.log ?/aimsg.log 2>/dev/null; pgrep -xc v16.exe
