# prinde.py sec : urmareste vehiculele incarcate la 50 ms; la o scadere mare spune ale cui erau (numar % 4 = statia), unde, si starea jucatorilor
import sys,time,collections; sys.path.insert(0,'/home/claude/t/g')
from tab import *
I=insts('v16.exe'); t0=time.time(); ant={}; pr={}
def tb(m):
    w=m.d(0x695c00); R={}
    for i,e in enumerate(struct.unpack('<500I',m.r(m.d(w+0x2c0+400),2000))):
        if e: R[i]=m.d(e+0x1c)
    return R
def eu(m): o=m.d(m.d(0x6d0fd8)+0x268); return [round(x) for x in m.fl(o+0x228,3)]
while time.time()-t0<float(sys.argv[1]):
    for k,m in sorted(I.items()):
        try: t=tb(m)
        except Exception as x: print(k,'mort'); sys.exit()
        n=sum(1 for v in t.values() if v)
        if k in ant and n<sum(1 for v in ant[k].values() if v)-8:
            D=[i for i,v in ant[k].items() if v and not t.get(i)]; R=[i for i,v in t.items() if v]
            print(f'{time.time()-t0:.2f} {k} -{len(D)} (statia {dict(collections.Counter(i%4 for i in D))}), raman {n} (statia {dict(collections.Counter(i%4 for i in R))})',{q:eu(x) for q,x in I.items()},'ceas',round(m.dbl(0x689780)[0]),flush=True)
        ant[k]=t
    time.sleep(.05)
