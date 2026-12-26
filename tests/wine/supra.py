# supra.py sec : masini AI suprapuse (centre sub 2.2 m) la sub 150 m de un jucator, dupa cine le conduce si daca au fizica
import sys,time,math,collections; sys.path.insert(0,'/home/claude/t/g')
from tab import *
T=float(sys.argv[1]); I=insts('v16.exe'); t0=time.time(); ev=collections.OrderedDict(); n=0; tot=0
while time.time()-t0<T:
    n+=1; own={}
    for k,m in I.items():
        for j,e in enumerate(struct.unpack('<400I',m.r(m.d(m.d(0x695c00)+0x2c0+400),1600))):
            v=m.d(e+0x1c) if e else 0
            if v and m.d(v+0x5460) and j not in (0,9):
                nd=m.d(v+0x509c); own[j]=(k,bool(m.d(nd+0x58)==0x12345678 and m.d(nd+0x60)&1),m.fl(v+0x228,3),m.d(nd+0x5c) if m.d(nd+0x58)==0x12345678 else -1,round(math.hypot(*m.fl(v+0x1b0,2))*3.6))
    P=[m.fl(m.d(m.d(0x6d0fd8)+0x268)+0x228,3) for m in I.values()]; K=list(own); tot+=len(K)
    for a in range(len(K)):
        for b in range(a):
            x,y=own[K[a]],own[K[b]]
            if math.dist(x[2],y[2])<2.2:
                d=min(math.dist(x[2],p) for p in P)
                if d<150: ev.setdefault((100000+K[b],100000+K[a]),[]).append((round(time.time()-t0),round(d),y[0]+('F' if y[1] else 's'),x[0]+('F' if x[1] else 's'),'tip',y[3],x[3],y[4],x[4]))
    time.sleep(.25)
print('esantioane',n,'masini medii',round(tot/n)); [print(q,len(l),l[0],l[-1]) for q,l in ev.items()]
