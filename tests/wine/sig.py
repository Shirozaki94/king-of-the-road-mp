import sys,time; sys.path.insert(0,'/home/claude/t/g')
from tab import *
I=insts(sys.argv[1] if len(sys.argv)>1 else 'v13.exe')
T=float(sys.argv[2]) if len(sys.argv)>2 else 0; t0=time.time(); last={}
while 1:
    for k,m in I.items():
        snd=[(m.d(m.d(a)+0x14),) if m.d(a) else None for a in (0x6ee1c4,0x6ee1c8,0x6ee1cc,0x6ee1d0)]
        v={n:(m.i(e[7]+0x51bc),m.i(e[7]+0x184)) for n,(p,e) in tab(m).items() if n<101000 and e[0]==1 and e[7]}
        s=str((snd,{n:('on' if x[0] else 0,'rem' if x[1] else 'loc') for n,x in v.items() if x[0]}))
        if last.get(k)!=s: print('%.2f'%(time.time()-t0),k,'snd on',m.d(0x722a88),s); last[k]=s
    if time.time()-t0>T: break
    time.sleep(.03)
