import sys,time; sys.path.insert(0,'/home/claude/t/g')
from tab import *
I=insts('v16.exe'); a={k:m.i(0x77efbc) for k,m in I.items()}; time.sleep(4)
for k,m in I.items(): w=m.d(0x7206b0); print(k,'cadre/s',(m.i(0x77efbc)-a[k])/4,'148',m.d(w+0x148),'150',m.d(w+0x150),'w',hex(w))
