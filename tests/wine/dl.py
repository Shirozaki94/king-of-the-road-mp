# vehicule de vanzare langa jucatori, pe fiecare PC
import sys; sys.path.insert(0,'/home/claude/t/g')
from tab import *
for k,m in insts('v16.exe').items():
    lv=m.d(m.d(0x6d0fd8)+0x268); p=m.fl(lv+0x228,3); T=tab(m); print(k,'eu',m.i(lv+0x168),'tip',m.i(lv+0x28b4),[round(x,1) for x in p],'cote',[m.i(0x68be30+4*i) for i in range(4)])
    s=m.d(0x68a8f0); n=m.d(s)
    while n!=s:
        if m.d(n+0x5c)==9 and not m.d(n+0x60)&0x100:
            e=T.get(m.i(n+0x54)); v=e and e[1][7]
            if v: q=m.fl(v+0x228,3); d=sum((a-b)**2 for a,b in zip(p,q))**.5; print('   al meu de vanzare',m.i(n+0x54),'tip',m.i(v+0x28b4),'struct',m.d(e[1][6]),'model',m.d(m.d(n+0x204)+4),[round(x,1) for x in q],'dir',[round(x,2) for x in m.fl(v+0x204+12,2)],'dist',round(d,1),'fl',hex(m.d(n+0x60)))
        n=m.d(n)
    print('   copii aproape',[(i,m.i(e[7]+0x28b4),[round(x,1) for x in m.fl(e[7]+0x228,2)]) for i,(q,e) in T.items() if e[0]==1 and e[7] and i<101000 and m.d(e[7]+0x184) and sum((a-b)**2 for a,b in zip(p,m.fl(e[7]+0x228,2)))<70**2])
