import sys,time; sys.path.insert(0,'/home/claude/t/g')
from tab import *
I=insts(sys.argv[1]); T=float(sys.argv[2]); t0=time.time(); H={}; mx=[]; hist=[]
while time.time()-t0<T:
    t=time.time()-t0; m=I['A']; V={n:m.fl(e[7]+0x228,2) for n,(p,e) in tab(m).items() if e[0]==1 and e[7] and 100300<=n<100800}
    B={n for n,(p,e) in tab(I['B']).items() if e[0]==1 and e[7] and 100300<=n<100800}
    for n in list(H):
        if n not in V:
            st=t-H[n][1]
            if st>5: print('%5.0f sters %d dupa %.0f s pe loc la %s, pe B %s'%(t,n,st,[round(x) for x in H[n][0]],n in B))
            del H[n]
    for n,p in V.items():
        if n not in H: H[n]=[p,t]
        elif (p[0]-H[n][0][0])**2+(p[1]-H[n][0][1])**2>64:
            if t-H[n][1]>12: mx.append((round(t-H[n][1]),n,[round(x) for x in H[n][0]]))
            H[n]=[p,t]
    time.sleep(.3)
print('opriri >12 s care s-au reluat',sorted(mx,reverse=True)[:12]); print('pe loc acum',[(n,round(T-h[1])) for n,h in H.items() if T-h[1]>8],'A',len(V),'B',len(B))
