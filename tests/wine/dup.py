# dup.py exe sec : numere folosite de ambele PC-uri, cate numere ocupa fiecare
import sys,time; sys.path.insert(0,'/home/claude/t/g')
from tab import *
t0=time.time(); T=float(sys.argv[2]); nx=0; peak={}; bad=set()
while time.time()-t0<T:
    try: I=insts(sys.argv[1])
    except Exception: print('OPRIT la',round(time.time()-t0)); break
    if len(I)<2: print('OPRIT la',round(time.time()-t0)); break
    S={}
    for k,m in I.items():
        try:
            s=m.d(0x68a8f0); n=m.d(s); o=set(); ty={}
            while n!=s:
                nr=m.i(n+0x54); 
                if nr>=100000 and nr<100500: o.add(nr-100000); t=m.d(n+0x5c); ty[t]=ty.get(t,0)+1
                n=m.d(n)
            S[k]=o; peak[k]=max(peak.get(k,(0,)),(len(o),sorted(ty.items())))
        except Exception: pass
    if len(S)==2:
        d=S['A']&S['B']
        for x in d-bad: print(round(time.time()-t0),'COLIZIUNE',x,flush=True)
        bad|=d
    if time.time()-t0>nx: nx+=60; print(round(time.time()-t0),{k:(len(v),sorted({x%4 for x in v})) for k,v in S.items()},flush=True)
    time.sleep(1)
print('maxim',peak,'coliziuni',len(bad))
