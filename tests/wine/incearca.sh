#!/bin/bash
# incearca.sh exe probe : reconstruieste, porneste doua jocuri, urmareste incarcarea hartii
cd /home/claude; bash t/b17.sh $1; tail -n 1 /tmp/b.out; python3 t/pecheck.py t/$1 || exit 1; cd t/g; ./rst.sh >/dev/null 2>&1; rm -rf A/mp_save* B/mp_save*; (LB=${LB:-0} LA=${LA:-1} ./upd.sh $1) >/dev/null 2>&1
for i in $(seq ${2:-6}); do python3 module.py 2>&1 | sed 's/common .* IND/.../' | cut -c1-330; sleep 8; done; grep -h -A1 "FATAL" A/warn.log B/warn.log; grep -h "cadre/s" A/warn.log | tail -n 2; tail -n 2 A/aimsg.log 2>/dev/null
