from pilot import *
DV,DM=float(os.environ.get('DV','2')),float(os.environ.get('DM','120')); T=float(sys.argv[1]); VB=float(sys.argv[2])/3.6 if len(sys.argv)>2 else 22
# 1. urme ale NPC-urilor din jurul portii, ca sa stiu drumul pana la sosea
H=collections.defaultdict(list); t0=time.time(); W0=float(sys.argv[3]) if len(sys.argv)>3 else 60
def rec():
    for c in (A,B):
        for j,e in enumerate(table(c.m)):
            if e and j not in (0,9):
                v=c.m.d(e+0x1c)
                if v:
                    p=c.m.fl(v+0x228,3); h=H[c.k,j]
                    if h and math.dist(h[-1],p)>30: H[c.k,j]=h=[]; 
                    if not h or math.dist(h[-1],p)>4: h.append(p)
SEG=[]
def save():
    for q,h in list(H.items()):
        if len(h)>8: SEG.append(list(h))
O=opp()
import json
if os.path.exists('urme.json'): SEG=[[tuple(p) for p in h] for h in json.load(open('urme.json'))]
trail=[]
def optrail():
    global O
    O=opp() or O; o=O[0]; m=B.m; e=table(m)[m.i(o+0x54)-100000]; v=m.d(e+0x1c) if e else 0; p=m.fl(v+0x228,3) if v else m.dbl(o+0x138,3)
    if not trail or math.dist(trail[-1],p)>4: trail.append(tuple(p))
    return o,bool(v),p
while time.time()-t0<W0: rec(); time.sleep(.12)
save(); json.dump(SEG,open('urme.json','w'))
for inc in range(8):
    if opp(): break
    subprocess.run(['./ui.sh','B','key','KP_Add','.3']); time.sleep(2)
    if opp(): break
    subprocess.run(['./ui.sh','B','key','KP_Subtract','.3']); time.sleep(2); print('fara oponenti, iau alta comanda',flush=True)
O=opp()
if not O: print('fara comanda'); sys.exit(1)
for _ in range(25): optrail(); time.sleep(.12)
P=[p for s in SEG for p in s]; print('urme',len(SEG),'puncte',len(P),'oponent',len(trail),flush=True)
# graf orientat
idx=[]; pts=[]; E=collections.defaultdict(list)
for s in SEG+[trail]:
    b=len(pts); pts+=s
    for i in range(len(s)-1): E[b+i].append(b+i+1)
g=collections.defaultdict(list); TURN=set()
for i,p in enumerate(pts): g[int(p[0]//10),int(p[1]//10)].append(i)
for i,p in enumerate(pts):
    for x in (-1,0,1):
        for y in (-1,0,1):
            for j in g.get((int(p[0]//10)+x,int(p[1]//10)+y),()):
                if j!=i and math.dist(pts[j],p)<10 and E[i] and E[j]:
                    a=pts[E[i][0]]; b=pts[E[j][0]]
                    E[i].append(j)
                    if (a[0]-p[0])*(b[0]-pts[j][0])+(a[1]-p[1])*(b[1]-pts[j][1])<=0: TURN.add((i,j))
YARD=[(-2990,-4617,21),(-2970,-4622,21),(-2935,-4638,21),(-2905,-4646,21)]
s=min(range(len(pts)),key=lambda i:math.dist(pts[i],YARD[-1])+(0 if E[i] else 1e6)); goal=len(pts)-len(trail)
REV=set()
for i in range(len(pts)):
    for j in list(E[i]):
        if j==i+1 and i<goal-1 and (i,j) not in REV: E[j].append(i); REV.add((j,i))
print('apropiere oponent de drumurile stiute',round(min(math.dist(q,p) for q in pts[:goal] for p in trail),1))
D={s:0}; Pv={}; Q=[(0,s)]; end=None
while Q:
    d,i=heapq.heappop(Q)
    if i>=goal: end=i; break
    if d>D[i]: continue
    for j in E[i]:
        e=d+math.dist(pts[i],pts[j])*(1.6 if (i,j) in REV else 1)+.5+(60 if (i,j) in TURN else 0)
        if e<D.get(j,1e18): D[j]=e; Pv[j]=i; heapq.heappush(Q,(e,j))
print('start la',[round(x) for x in pts[s]],'dist curte',round(math.dist(pts[s],YARD[-1])),'drum',end is not None,round(D.get(end,0)) if end else None,flush=True)
if end is None: sys.exit(1)
r=[end]
while r[-1] in Pv: r.append(Pv[r[-1]])
r=r[::-1]; base=[]
for a,b in zip(r,r[1:]+[r[-1]]):
    p=pts[a]
    if (a,b) in REV: u=(pts[b][0]-p[0],pts[b][1]-p[1]); n=math.hypot(*u) or 1; p=(p[0]+u[1]/n*4.5,p[1]-u[0]/n*4.5,p[2])
    base.append(p)
k0=end-goal
def dens(a):
    o=[]
    for x,y in zip(a,a[1:]):
        n=max(1,int(math.dist(x,y)//3)); o+=[tuple(x[q]+(y[q]-x[q])*i/n for q in range(3)) for i in range(n)]
    return o+[a[-1]]
path=dens(YARD[1:]+base); ntr=k0
SOLO=bool(os.environ.get('SOLO'))   # A sta in alta regiune
for k,q in (('A',(-2945,-4637,21.3)),)[:0 if SOLO else 1]: subprocess.run(['python3','mv.py',k,*map(str,q)],stdout=-3)
time.sleep(1.5)
t0=time.time(); rep=0; mx=0; hits=set(); spd=[]; lastp=None; far=0
try:
    while time.time()-t0<T:
        o,ld,p=optrail(); now=time.time()
        while ntr+1<len(trail): path+=dens([trail[ntr],trail[ntr+1]])[1:]; ntr+=1
        for c in (A,B):
            V=[]
            for j,e in enumerate(table(c.m)):
                v=c.m.d(e+0x1c) if e else 0
                if v and j!=(0 if c is A else 9): V.append((j,c.m.d(v+0x5460)!=0,c.m.fl(v+0x228,3)))
            c.V=V
            for x in range(len(V)):
                for y in range(x):
                    if math.dist(V[x][2],V[y][2])<2.2: hits.add((c.k,100000+V[y][0],100000+V[x][0],int((now-t0)//8)))
        for c in (A,B):
            p0,h0,v0,lv0=c.st(); R=c.__dict__.setdefault('R',collections.deque(maxlen=60)); near=[]
            for j,ph,q in c.V:
                if math.dist(q,p0)<16:
                    vv=c.m.d(c.m.d(table(c.m)[j]+0x1c)); w=c.m.d(table(c.m)[j]+0x1c); fl=c.m.d(c.m.d(w+0x509c)+0x60) if ph and w else None
                    near.append((100000+j,'P' if ph else 'C',hex(fl) if fl is not None else '-',round(math.dist(q,p0),1),round(math.hypot(*c.m.fl(w+0x1b0,2))*3.6) if w else 0))
            R.append((round(now-t0,2),[round(x,1) for x in p0],round(v0*3.6),near))
            K=c.__dict__.setdefault('K',[0,None,0])
            if K[1] is None or math.dist(K[1],p0)>.6: K[0],K[1]=now,p0
            elif now-K[0]>4 and v0>3 and now>K[2]:
                K[2]=now+60; print('BLOCAT',c.k,round(now-t0),[round(x) for x in p0],round(v0*3.6),'km/h',near,flush=True)
                for r in list(R)[:1]+[r for r in R if r[0]>K[0]-t0-2.5 and r[0]<K[0]-t0+.4]: print('     ',r)
        pa0=A.st()[0]; pb=B.st()[0]; pb,vb,eb=drive(B,path,VB,[q[2] for q in B.V]); pa,va,ea=(A.st()[0],0,0) if SOLO else drive(A,path,VB+(DV if math.dist(pa0,pb)<DM else -9),[q[2] for q in A.V])
        if lastp and now-lastp[0]>.4: spd.append((math.dist(p,lastp[1])/(now-lastp[0])*3.6,ld)); lastp=(now,p)
        elif not lastp: lastp=(now,p)
        if now-t0>rep:
            rep+=20; reg=[c.m.d(c.m.d(table(c.m)[0 if c is A else 9]+0xc)+4) for c in (A,B)]; S=[s for s,_ in spd[-40:]]
            print(int(now-t0),'s B',[round(x) for x in pb],f'{vb*3.6:.0f} km/h abatere {eb:.0f} | A {va*3.6:.0f} km/h, la {math.dist(pa,pb):.0f} m | oponenti',len(O),'primul la',round(math.dist(p,pb)),'m real' if ld else 'm departe','v med',S and round(sorted(S)[len(S)//2]),'max',S and round(max(S)),'| ramas B',round(-f1(B.m.dbl(B.m.d(B.st()[3]+0x509c)+0x1f8,1))),'| treceri',len(hits),'masini',len(A.V),len(B.V),'cadre',A.m.i(0x77efbc),B.m.i(0x77efbc),flush=True)
        time.sleep(.05)
except (OSError,IndexError,ValueError) as x: print('MORT?',type(x).__name__,x,'la',round(time.time()-t0),flush=True)
for c in (A,B): c.keys(set())
print('gata',round(time.time()-t0),'treceri',sorted(hits)[:12])
