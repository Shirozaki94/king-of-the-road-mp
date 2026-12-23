#!/bin/bash
# stk.sh pid exe n
for i in $(seq $3); do gdb -q -batch -p $1 -x s.gdb 2>/dev/null > sk.out; python3 - $2 <<'P'
import re,sys
t=open('sk.out').read(); eip=re.search(r'^eip\s+(\S+)',t,re.M).group(1); ws=re.findall(r'0x[0-9a-f]{8}\b',t.split('0x64a',0)[0] if 0 else t[t.find('edi '):])
d=open(sys.argv[1],'rb').read(); out=[]
for w in ws:
    v=int(w,16)
    if 0x401000<=v<0x64a000:
        o=v-0x400000
        if d[o-5]==0xe8 or d[o-2]==0xff or d[o-3]==0xff or d[o-6]==0xff: out.append(hex(v)[2:])
print('eip',eip,out[:70])
P
done
