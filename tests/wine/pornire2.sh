#!/bin/bash
# pornire.sh exe MS VAR KBIT PIERDERE CAP : doua jocuri prin internetul simulat, A in SouthGate, B in parcarea din WestWood, conduse de pilot
cd /home/claude/t/g; pkill -f "python3 doidrum[e]ti.py"; pkill -f "python3 intern[e]t.py"; ./rst.sh >/dev/null 2>&1; echo "$2 $3 $4 $5 $6" > /tmp/net.cfg; sleep 1
(setsid nohup python3 internet.py 30 10 0 0 > /tmp/net.txt 2>&1 &); sleep 2
if [ -n "$NOSTART" ]; then LA=${LA:-0} LB=${LB:-0} ./upd.sh $1 | tail -1; else ./douaorase.sh $1 "-3022.5 -4615 20" "-4058.2 -2246.2 31" | tail -1; fi
sleep 60; (VAZ=5 LENT=3.5 setsid nohup python3 doidrumeti.py 3000 3,0 3,1 > /tmp/dr7.txt 2>&1 &); sleep 20; echo "$2 $3 $4 $5 $6" > /tmp/net.cfg; sleep 2
