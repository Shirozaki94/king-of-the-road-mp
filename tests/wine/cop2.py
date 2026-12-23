# copii: ce vede fiecare PC din camionul celuilalt
import sys; sys.path.insert(0,'/home/claude/t/g')
from tab import *
I=insts('v16.exe')
for k,o in (('A','B'),('B','A')):
    if k not in I or o not in I: print('oprit'); break
    m,q=I[k],I[o]; lv=q.d(q.d(0x6d0fd8)+0x268); nr=q.i(lv+0x4b4); T=tab(m)
    f=[(n,e[0],hex(e[7]),[round(x) for x in m.fl(e[7]+0x228,2)] if e[7] else None) for n,(p,e) in T.items() if n==nr//10-100000]
    print(k,'eu la',[round(x) for x in m.fl(m.d(m.d(0x6d0fd8)+0x268)+0x228,2)],'| camionul lui',o,nr,'real',[round(x) for x in q.fl(lv+0x228,2)],'copia:',f)
