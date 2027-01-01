#!/bin/bash
# misinet.sh exe convoi|duel : misiunea cap-coada, pornire curata, prin internetul simulat (B langa A)
cd /home/claude/t/g; cp ../$1 ../vec.exe; python3 vecini.py ../vec.exe -3007.5 -4615 >/dev/null; ./rst.sh >/dev/null 2>&1; pkill -f "python3 intern[e]t.py"; rm -rf A/mp_save* B/mp_save*; echo "30 10 4000 0 200" > /tmp/net.cfg; sleep 1
(setsid nohup python3 internet.py 30 10 0 0 > /tmp/net.txt 2>&1 &); sleep 2; LA=0 LB=0 timeout 260 ./upd.sh vec.exe | tail -1; sleep 30; timeout 200 python3 misiuni.py $2 2>&1 | grep -v "^$" | cut -c1-230; pgrep -xc v16.exe; ls ?/crash.log ?/aimsg.log 2>/dev/null
