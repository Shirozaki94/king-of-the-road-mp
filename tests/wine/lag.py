# lag.py sec : intarzierea reala intre jocuri: cat asteapta in coada de trimitere (modul + Windows/Linux) si cu cat ramane in urma copia camionului celuilalt
import sys,time,subprocess,re,json; sys.path.insert(0,'/home/claude/t/g')
from tab import *
I=insts('v16.exe'); S={l.split()[2]:int(l.split()[0],16) for l in subprocess.check_output(['nm','../v17.elf'],text=True).splitlines() if len(l.split())==3}
T=float(sys.argv[1]); N={'A':'ga','B':'gb'}
def nr(m): o=m.d(m.d(0x6d0fd8)+0x268); return m.d(o+0x168),o
def copie(m,n):
    w=m.d(0x695c00); e=m.d(m.d(w+0x2c0+400)+4*(n%1000 if n<1000 else n-100000)); return e and m.d(e+0x1c)
def coada(m):
    q=m.d(S['SH_']); s=k=0
    try:
        while q and k<20000: s+=m.d(q+12); q=m.d(q); k+=1
    except Exception: pass
    return s
def ss(k):
    o=subprocess.run(['ip','netns','exec',N[k],'ss','-tn'],capture_output=True,text=True).stdout; q=[int(l.split()[2]) for l in o.splitlines()[1:] if ':47624' in l]; return max(q) if q else -1
S.update({'TR':S.get('TR',0)})
NR={k:nr(m)[0] for k,m in I.items()}; H={k:[] for k in I}; C={k:[] for k in I}; t0=time.time(); tp=0
while time.time()-t0<T:
    t=time.time()
    for k,m in I.items():
        o=nr(m)[1]; H[k].append((t,)+tuple(m.fl(o+0x228,2)))
        q=[x for x in I if x!=k][0]; v=copie(I[q],NR[k])
        if v: C[k].append((t,)+tuple(I[q].fl(v+0x228,2)))
    if t-tp>T/4:
        tp=t; print(round(t-t0),{k:f'coada mod {coada(m)>>10} KB, sistem {ss(k)>>10} KB'+(f', treapta {m.d(S["TR"])}' if S['TR'] else '') for k,m in I.items()},flush=True)
    time.sleep(.01)
for k in sorted(I):
    h,c=np.array(H[k]),np.array(C[k])
    if len(c)<50: print(k,'fara copie'); continue
    L=np.hypot(*(h[-1,1:]-h[0,1:])); best=(1e9,0)
    for d in np.arange(0,min(T/2,20),.02):
        s=c[:,0]>=h[0,0]+d; x=np.interp(c[s,0]-d,h[:,0],h[:,1]); y=np.interp(c[s,0]-d,h[:,0],h[:,2]); e=float(np.median(np.hypot(x-c[s,1],y-c[s,2]))); best=min(best,(e,round(float(d),2)))
    st=np.hypot(np.diff(c[:,1]),np.diff(c[:,2])); print(f'camionul lui {k}: mers {L:.0f} m, copia ramane in urma cu {best[1]} s (abatere {best[0]:.2f} m), salt maxim {st.max():.1f} m')
