import sys,time; sys.path.insert(0,'/home/claude/t/g')
from tab import *
I=insts('v13.exe'); T=float(sys.argv[1]); t0=time.time(); seen={}
while time.time()-t0<T:
    for k,m in I.items():
        try:
            V={n:(m.fl(e[7]+0x228,3),m.d(e[7]+0x10+0x174)) for n,(p,e) in tab(m).items() if e[0]==1 and e[7] and n<101000}
        except Exception: continue
        L=sorted(V)
        for i,a in enumerate(L):
            for b in L[i+1:]:
                d=sum((x-y)**2 for x,y in zip(V[a][0],V[b][0]))**.5
                if d<6: 
                    q=(k,a,b); s=seen.setdefault(q,[99,0,V[a][1],V[b][1]]); s[0]=min(s[0],round(d,1)); s[1]+=1
    time.sleep(.3)
print('apropieri <6 m:',seen)
for k,m in I.items():
    g=[]; s=m.d(0x68a8f0); n=m.d(s)
    while n!=s:
        if m.d(n+0x5c)==8: g.append('rem' if m.d(n+0x60)&0x100 else 'loc')
        n=m.d(n)
    lv=m.d(0x6952a0); print(k,'trafic local',g.count('loc'),'primit',g.count('rem'),[round(x) for x in m.fl(lv+0x228,2)])
