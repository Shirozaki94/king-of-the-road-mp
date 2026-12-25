#!/bin/bash
# memo.sh exe : memoria inainte si dupa soak
cd /home/claude/t/g; rm -f A/mp_save*.dat B/mp_save*.dat; ./rst.sh >/dev/null 2>&1; LB=1 timeout 280 ./upd.sh $1.exe; m(){ ps -eo rss=,args= | grep "Z:.*v16.exe" | grep -v explorer | grep -v grep | awk '{print $NF,$1}' | tr '\n' ' '; echo; }
sleep 10; m; EXE=v16.exe timeout 340 python3 soak.py 300 77 2>&1 | tail -1; m
