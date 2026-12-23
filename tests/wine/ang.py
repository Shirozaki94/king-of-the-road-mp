import sys; sys.path.insert(0,'/home/claude/t/g')
from tab import *
for k,m in insts('v15.exe').items():
    print(k,'angajabili',m.d(0x68c0ac),m.d(0x68c0b0)); s=m.d(0x68a8f0); n=m.d(s); lv=m.d(0x6952a0); p=m.fl(lv+0x228,3); r=[]
    while n!=s:
        q=m.dbl(n+0x138,2); f=m.d(n+0x60); t=m.d(n+0x5c)
        if f&0x440 and not (len(sys.argv)<2 and f&0x100): r.append((round(((q[0]-p[0])**2+(q[1]-p[1])**2)**.5),t,m.i(n+0x54),hex(f),hex(m.d(n+0x64)),[round(x) for x in q],hex(n)))
        n=m.d(n)
    print(*[x for x in sorted(r) if x[1]==2],*sorted(r)[:3],sep='\n')
