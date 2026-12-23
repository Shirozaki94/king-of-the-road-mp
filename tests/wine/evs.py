import sys,time; sys.path.insert(0,'/home/claude/t/g')
from tab import *
I=insts(sys.argv[1]); T=float(sys.argv[2]); t0=time.time(); l=None
while time.time()-t0<T:
    s={}
    for k,m in I.items():
        a,b=m.d(0x68bb78),m.d(0x68bb7c); s[k]=[i for i,q in enumerate(range(a,b,4)) if m.d(m.d(q)+0x1c)&255]
    if s!=l: print('%.1f'%(time.time()-t0),s); l=s
    time.sleep(.2)
