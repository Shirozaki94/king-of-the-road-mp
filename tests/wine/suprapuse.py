# suprapuse.py sec : vehicule intrate unul in altul si cat de departe sunt de cel mai apropiat jucator
import time; from pilot import *
T=float(sys.argv[1]); t0=time.time(); R={}
while time.time()-t0<T:
    pl=[c.st()[0] for c in (A,B)]
    for c in (A,B):
        V=[]
        for j,e in enumerate(table(c.m)):
            v=c.m.d(e+0x1c) if e else 0
            if v: V.append((j,c.m.d(v+0x5460)!=0,c.m.fl(v+0x228,3)))
        g=collections.defaultdict(list)
        for q in V: g[int(q[2][0]//3),int(q[2][1]//3)].append(q)
        for (x,y),l in list(g.items()):
            for q in l:
                for dx in (-1,0,1):
                    for dy in (-1,0,1):
                        for w in g.get((x+dx,y+dy),()):
                            if w[0]>q[0] and math.dist(w[2],q[2])<2.2:
                                d=min(math.dist(q[2],p) for p in pl); k=(c.k,100000+q[0],100000+w[0]); r=R.setdefault(k,[0,1e9,0,q[1],w[1],round(time.time()-t0)]); r[0]+=1; r[1]=min(r[1],d); r[2]=max(r[2],d)
    time.sleep(.3)
for k,r in sorted(R.items(),key=lambda z:z[1][1]): print(k,'de',r[0],'ori, la',round(r[1]),'-',round(r[2]),'m de jucatori, fizica',r[3],r[4],'prima la',r[5],'s')
print('perechi',len(R),'sub 1 km',sum(r[1]<1000 for r in R.values()))
