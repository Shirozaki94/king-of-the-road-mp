# ambuteiaj.py fortat|real [sec] : cate vehicule se descarca atunci cand jocul detecteaza un ambuteiaj (0x68C098)
# fortat: porneste semnalul din memorie, fara nicio masina blocata -> nu trebuie sa dispara nimic
# real:   urmareste semnalul pornit de joc (pune inainte un camion de-a latul drumului) si arata cate masini s-au descarcat
import sys,time; sys.path.insert(0,'/home/claude/t/g')
from tab import *
I=insts('v16.exe'); MOD=sys.argv[1]; T=float(sys.argv[2]) if len(sys.argv)>2 else 20
def inc(m):
    w=m.d(0x695c00); R=set()
    for i,e in enumerate(struct.unpack('<500I',m.r(m.d(w+0x2c0+400),2000))):
        if e and m.d(e+0x1c): R.add(i)
    return R
def faza(k):
    m=I[k]; a={q:inc(x) for q,x in I.items()}; mn={q:len(v) for q,v in a.items()}; t0=time.time()
    while time.time()-t0<8:
        if MOD=='fortat' and time.time()-t0<3: m.w(0x68c098,b'\1')
        for q,x in I.items(): mn[q]=min(mn[q],len(inc(x)))
        time.sleep(.03)
    return {q:(len(a[q]),mn[q]) for q in I}
if MOD=='fortat':
    for k in sorted(I): print('semnal la',k,': (inainte, minim)',faza(k),flush=True); time.sleep(25)
else:
    t0=time.time(); ant={}; f={k:0 for k in I}
    while time.time()-t0<T:
        for k,m in sorted(I.items()):
            s=m.r(0x68c098,1)[0]; n=inc(m)
            if s!=f[k]: print(f'{time.time()-t0:.1f} {k} semnal {f[k]} -> {s}, incarcate',{q:len(inc(x)) for q,x in I.items()},flush=True); f[k]=s
            if k in ant and len(ant[k]-n)>2: print(f'{time.time()-t0:.1f} {k} descarcate {len(ant[k]-n)}: {sorted(ant[k]-n)[:12]} raman {len(n)}',flush=True)
            ant[k]=n
        time.sleep(.1)
