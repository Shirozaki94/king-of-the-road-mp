# baraj.py A|B n [metri] : pune camionul jucatorului A sau B in fata unui camion AI condus de A si urmareste daca AI-ul franeaza, loveste sau trece prin el
import sys,time,subprocess,math; sys.path.insert(0,'/home/claude/t/g')
from tab import *
W,N=sys.argv[1],int(sys.argv[2]); AH=float(sys.argv[3]) if len(sys.argv)>3 else 45
I=insts('v16.exe'); A=I['A']; own={'A':100000,'B':100009}
def veh(m,i):
    e=m.d(m.d(m.d(0x695c00)+0x2c0+400)+4*(i-100000)); return m.d(e+0x1c) if e else 0
def trucks():
    L=struct.unpack('<400I',A.r(A.d(A.d(0x695c00)+0x2c0+400),1600)); o={}
    for j,e in enumerate(L):
        if e and 100000+j not in own.values():
            v=A.d(e+0x1c)
            if v and A.d(v+0x5460): o[100000+j]=A.fl(v+0x228,3)
    return o
import collections
H=collections.defaultdict(list); used={}; done=0; t00=time.time(); LIM=float(sys.argv[4]) if len(sys.argv)>4 else 105
def rec():
    for i,p in trucks().items():
        h=H[i]
        if h and math.dist(h[-1][1],p)>40: H[i]=h=[]
        if not h or math.dist(h[-1][1],p)>2: h.append((time.time(),p))
def pick():
    for x,h in list(H.items()):
        if len(h)<4 or time.time()-h[-1][0]>.6 or time.time()-used.get(x,0)<30: continue
        v=math.dist(h[-1][1],h[-3][1])/max(.05,h[-1][0]-h[-3][0])
        if not 9<v<30: continue
        p=h[-1][1]
        for y,g in list(H.items()):
            if y==x or len(g)<10: continue
            k=min(range(len(g)),key=lambda j:math.dist(g[j][1],p))
            if math.dist(g[k][1],p)>2.2 or k+3>=len(g): continue
            if sum((g[k+2][1][j]-g[k][1][j])*(p[j]-h[-3][1][j]) for j in (0,1))<=0: continue
            L=0
            for j in range(k+1,len(g)-1):
                L+=math.dist(g[j][1],g[j-1][1])
                if L>=AH+v*.6:
                    q=g[j][1]
                    if any(math.dist(q,w[-1][1])<30 for o,w in H.items() if o!=x and w and time.time()-w[-1][0]<1): break
                    u=[g[j+1][1][n]-g[j][1][n] for n in (0,1)]; n=math.hypot(*u) or 1; return x,v,q,(u[0]/n,u[1]/n),L
    return None
while done<N and time.time()-t00<LIM:
    rec(); r=pick()
    if not r: time.sleep(.15); continue
    i,v,q,u,L=r; used[i]=time.time()
    subprocess.run(['python3','mv.py',W,str(q[0]),str(q[1]),str(q[2]+.3)],stdout=-3,stderr=-3)
    t=time.time(); S=[]
    while time.time()-t<11:
        try: x=A.fl(veh(A,i)+0x228,3); z=A.fl(veh(A,own[W])+0x228,3)
        except OSError: break
        if S or math.dist(z,q)<1.5: S.append((time.time()-t,x,z))
        rec(); time.sleep(.08)
    if len(S)<20 or any(math.dist(S[k][1],S[k-1][1])>15 for k in range(1,len(S))): print(W,'proba',i,'nevalida (camion disparut sau obstacol nesosit)',len(S)); continue
    D=[math.dist(x,z) for _,x,z in S]; k=min(range(len(D)),key=D.__getitem__); vv=[math.dist(S[a][1],S[a-4][1])/(S[a][0]-S[a-4][0])*3.6 for a in range(4,len(S))]
    rel=[((x[0]-q[0])*u[0]+(x[1]-q[1])*u[1],abs(-(x[0]-q[0])*u[1]+(x[1]-q[1])*u[0])) for _,x,z in S]
    c=next((n for n in range(len(rel)) if rel[n][0]>0),None); mz=max(math.dist(S[0][2],s_[2]) for s_ in S)
    if c is None: r='S-A OPRIT / asteapta in spate'
    else:
        lat=rel[c][1]; r=('TRECE PRIN EL' if lat<2.3 and mz<3 else 'LOVESTE SI IMPINGE' if mz>=1.5 else 'ocoleste')+f' (lateral {lat:.1f} m)'
    print(f'{W}: {i} venea cu {v*3.6:.0f} km/h la {math.dist(S[0][1],q):.0f} m; minim intre centre {D[k]:.1f} m; viteza minima {min(vv):.0f} km/h; {r}; obstacol mutat {mz:.1f} m',flush=True); done+=1
