#!/bin/bash
# hb.sh A|B addr n "print exprs" : primele n lovituri
p=$(python3 -c "
import sys; sys.path.insert(0,'/home/claude/t/g')
from tab import *
print(insts('${EXE:-v13.exe}')['$1'].p)")
{ echo "set pagination off
set confirm off
handle all nostop noprint pass
hbreak *$2"; for i in $(seq $3); do echo "cont
printf \"$4\\n\", $5"; done; echo "delete
detach
quit"; } > hb_$1.gdb
timeout ${6:-20} gdb -q -batch -p $p -x hb_$1.gdb 2>/dev/null | grep "#"
