#!/bin/bash
# douaorase.sh exe "x y z" "x y z" : A porneste din primul oras, B din al doilea
cd /home/claude/t/g; ./rst.sh >/dev/null 2>&1; rm -rf A/mp_save* B/mp_save*; python3 mk.py ../$1 v16.exe; for n in A B; do cp v16.exe $n/; done
python3 start_din.py A/v16.exe $2; python3 start_din.py B/v16.exe $3
LB=${LB:-0} LA=${LA:-0} timeout 240 ./go.sh v16.exe >/tmp/go.log 2>&1; ./chk.sh
