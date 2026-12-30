# salturi.py sec : urmareste fiecare concurent dupa numar; raporteaza salturi de pozitie, incarcare/descarcare, viteza
import time; from pilot import *
T=float(sys.argv[1]); 
for inc in range(8):
    if opp(): break
    for k in ('KP_Add','KP_Subtract','KP_Add')[:1 if inc==0 else 3]: subprocess.run(['./ui.sh','B','key',k,'.3']); time.sleep(2)
L={}; V=collections.defaultdict(list); t0=time.time(); m=B.m; cnt=0
while time.time()-t0<T:
    now=time.time(); O=opp(); ids=set()
    for o in O:
        n=m.i(o+0x54); ids.add(n); e=table(m)[n-100000] if n>=100000 else 0; v=m.d(e+0x1c) if e else 0
        p=m.fl(v+0x228,3) if v else tuple(m.dbl(o+0x138,3)); st='F' if v and m.d(v+0x5460) else 'I' if v else '-'
        if n in L:
            t,q,s=L[n]; d=math.dist(p,q); dt=now-t; 
            if d>8+60*dt: cnt+=1; print(round(now-t0,1),'SALT',n,round(d),'m in',round(dt,2),'s',s,'->',st,[round(x) for x in q],'->',[round(x) for x in p],'jucator',[round(x) for x in B.st()[0]],flush=True)
            elif dt>.05: V[n,st].append(d/dt*3.6)
            if s!=st: print(round(now-t0,1),n,s,'->',st,flush=True)
        else: print(round(now-t0,1),'nou',n,st,[round(x) for x in p],flush=True)
        L[n]=(now,p,st)
    for n in list(L):
        if n not in ids: print(round(now-t0,1),'iese',n,flush=True); del L[n]
    time.sleep(.25)
print('salturi',cnt); 
for k,s in sorted(V.items()): s.sort(); print(k,'mediana',round(s[len(s)//2]),'p95',round(s[int(len(s)*.95)]),'n',len(s))
