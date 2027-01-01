# memorie.py sec pas : vehicule incarcate/total, buget, memorie, in timp; semnaleaza caderile de numar
import time,sys; sys.path.insert(0,'/home/claude/t/g')
from tab import *
I=insts('v16.exe'); t0=time.time(); ant={}
def st(m):
    w=m.d(0x695c00); t=struct.unpack('<500I',m.r(m.d(w+0x2c0+400),2000)); tot=[i for i,e in enumerate(t) if e]; inc=[i for i in tot if m.d(t[i]+0x1c)]
    return len(inc),len(tot),m.d(w+0x2c0+0x7d0)>>20,int(open(f'/proc/{m.p}/status').read().split('VmRSS:')[1].split()[0])>>10,set(tot)
while time.time()-t0<float(sys.argv[1]):
    r=[]
    for k,m in sorted(I.items()):
        try: a=st(m)
        except Exception: r.append(k+' mort'); continue
        d=''
        if k in ant and len(ant[k][4]-a[4])>8: d=' PIERDUTE %d'%len(ant[k][4]-a[4])+str(sorted(ant[k][4]-a[4])[:12])
        ant[k]=a; r.append(f'{k} {a[0]}/{a[1]} buget {a[2]} RSS {a[3]}{d}')
    try:
        m=I['A']; w=m.d(0x695c00); t=struct.unpack('<500I',m.r(m.d(w+0x2c0+400),2000)); D=[i for i,e in enumerate(t) if e and not m.d(e+0x1c)]
        if len(D)>15:
            ps=[vv for vv in (I[k].fl(I[k].d(I[k].d(0x6d0fd8)+0x268)+0x228,3) for k in I)]; z=sorted(min(np.hypot(*(np.array(m.fl(t[i]+0x228,2))-np.array(q[:2]))) for q in ps) for i in D); r.append('descarcate %d, cea mai apropiata la %d m, mediana %d m'%(len(D),z[0],z[len(z)//2]))
    except Exception as x: r.append(str(x))
    print(round(time.time()-t0),' | '.join(r),flush=True); time.sleep(float(sys.argv[2]))
