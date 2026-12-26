# treceri.py sec : numara de cate ori doua masini AI ajung una in alta (centre sub 2.5 m), dupa cine le conduce
import sys,time,collections; sys.path.insert(0,'/home/claude/t/g')
from tab import *
T=float(sys.argv[1]); I=insts('v16.exe'); t0=time.time(); ev=collections.defaultdict(set); pr=collections.Counter(); mn={}
while time.time()-t0<T:
    for k,m in I.items():
        try: L=struct.unpack('<400I',m.r(m.d(m.d(0x695c00)+0x2c0+400),1600)); V=[]
        except OSError: print('mort',k); sys.exit(1)
        for j,e in enumerate(L):
            if not e or j in (0,9): continue
            v=struct.unpack('<8I',m.r(e,32))[7]
            if v:
                q=m.fl(v+0x228,3); V.append((j,m.d(v+0x5460)!=0,q))
        for a in range(len(V)):
            for b in range(a):
                x,y=V[a],V[b]; d=sum((p-q)**2 for p,q in zip(x[2],y[2]))**.5; f='proprii' if x[1] and y[1] else 'propriu+copie' if x[1]!=y[1] else 'copii'
                if d<12: pr[k,f]+=1
                if d<2.5: ev[k,f].add((100000+y[0],100000+x[0],int((time.time()-t0)//10)))
                if d<12: q=(k,f); mn[q]=min(mn.get(q,99),d)
    time.sleep(.25)
for q in sorted(pr): print(q,"esantioane sub 12 m:",pr[q],'cel mai aproape %.1f m'%mn[q],'treceri',len(ev[q]),sorted(ev[q])[:4])
