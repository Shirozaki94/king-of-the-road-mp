#!/bin/bash
# altoras.sh exe x y z : ca upd.sh, dar jocul B porneste din alt oras (test cu jucatorii in regiuni diferite)
cd /home/claude/t/g; ./rst.sh >/dev/null 2>&1; rm -rf A/mp_save* B/mp_save*; python3 mk.py ../$1 v16.exe; for n in A B; do cp v16.exe $n/; done
python3 start_din.py ${CINE:-B}/v16.exe $2 $3 $4
LB=${LB:-0} LA=${LA:-1} timeout 240 ./go.sh v16.exe >/tmp/go.log 2>&1; ./chk.sh
