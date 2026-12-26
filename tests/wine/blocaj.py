# blocaj.py A|B n : pune camionul jucatorului intrat intr-o masina AI condusa de acelasi calculator, apasa gaz 12 s si vede daca scapa
from pilot import *
c={'A':A,'B':B}[sys.argv[1]]; n=int(sys.argv[2]); me=0 if sys.argv[1]=='A' else 9; done=0; t0=time.time()
while done<n and time.time()-t0<100:
    p,h,v,lv=c.st(); L=[]
    for j,e in enumerate(table(c.m)):
        w=c.m.d(e+0x1c) if e else 0
        if w and j!=me and c.m.d(w+0x5460):
            q=c.m.fl(w+0x228,3); d=math.dist(q,p)
            if d<200: L.append((d,j,w,q))
    if not L: c.keys({'Up'}); time.sleep(1); continue
    d,j,w,q=min(L); f=c.m.fl(w+0x204,12); s=(-f[4],f[3])
    subprocess.run(['python3','mv.py',sys.argv[1],str(q[0]+s[0]*1.2),str(q[1]+s[1]*1.2),str(q[2]+.05)],stdout=-3,stderr=-3)
    c.keys({'Up'}); a=c.st()[0]; T=time.time(); free=None; vm=0
    while time.time()-T<14:
        time.sleep(.2); b=c.st(); vm=max(vm,b[2])
        if math.dist(a,b[0])>6: free=time.time()-T; break
    done+=1; print(sys.argv[1],'in',100000+j,'distanta',round(math.dist(a,q),1),'->','LIBER dupa %.1f s'%free if free else 'BLOCAT 14 s, viteza max %d km/h'%(vm*3.6),flush=True); c.keys(set())
