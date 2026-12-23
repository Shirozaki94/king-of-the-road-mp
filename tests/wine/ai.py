import sys; sys.path.insert(0,'/home/claude/t/g')
from tab import *
I=insts(sys.argv[1]); types=[int(x) for x in sys.argv[2].split(',')]
for k,m in I.items():
    lv=m.d(0x6952a0); lp=m.dbl(m.d(lv+0x509c)+0x138,3); print(k,'player',[round(x) for x in m.fl(lv+0x228,3)],[round(x) for x in lp],hex(lv))
    T=tab(m); byai={}
    for n,(p,e) in T.items():
        if e[0]==1 and e[7]: byai[m.d(e[7]+0x509c)]=(n,e[7])
    s=m.d(0x68a8f0); n=m.d(s); c={}
    while n!=s:
        t=m.d(n+0x5c); c[t]=c.get(t,0)+1
        if t in types:
            v=byai.get(n); p=m.dbl(n+0x138,3); q=m.fl(v[1]+0x228,3) if v else None
            print('  ',hex(n),'t',t,'nr',m.i(n+0x54),'fl',hex(m.d(n+0x60)),'own',hex(m.d(n+0x2d0)),[round(x) for x in p],round(((p[0]-lp[0])**2+(p[1]-lp[1])**2)**.5),v and (v[0],hex(v[1])),q and [round(x) for x in q])
        n=m.d(n)
    print('  types',c)
