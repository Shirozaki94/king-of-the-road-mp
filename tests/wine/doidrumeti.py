# doidrumeti.py sec orasA,orasA2,.. orasB,.. : fiecare camion conduce singur pe drumul lui, din oras in oras; raporteaza progresul, caderile, memoria
import json; from pilot import *
from drumuri import segmente
SALT=os.environ.get('SALT')=='1'      # cu SALT=1, dupa 911 camionul e mutat mai in fata pe drum
T=float(sys.argv[1]); DEST={'A':[int(x) for x in sys.argv[2].split(',')],'B':[int(x) for x in sys.argv[3].split(',')]}
S=segmente(); K=lambda p:(round(p[0]),round(p[1])); G=collections.defaultdict(list); N={}
def nod(p):
    k=K(p)
    for dx in(0,-1,1):
        for dy in(0,-1,1):
            if (k[0]+dx,k[1]+dy) in N: return (k[0]+dx,k[1]+dy)
    N[k]=p; return k
for i,s in enumerate(S):
    s['l']=sum(math.dist(a,b) for a,b in zip(s['p'],s['p'][1:])); s['w']=struct.unpack('<d',s['WDTH'][:8])[0]; a,b=nod(s['p'][0]),nod(s['p'][-1]); G[a].append((b,i,1)); G[b].append((a,i,-1))
def drum(src,dst,h=None):      # cautare pe segmente orientate: fara intoarceri pe loc; primul segment e cel de sub roti, in directia botului
    best=None
    for i,s in enumerate(S):
        q=s['p']
        for a,b in zip(q,q[1:]):
            l=math.dist(a[:2],b[:2])
            if l<.01 or abs(a[0]-src[0])>400 or abs(a[1]-src[1])>400: continue
            t=max(0,min(1,((src[0]-a[0])*(b[0]-a[0])+(src[1]-a[1])*(b[1]-a[1]))/l/l)); d=math.hypot(a[0]+t*(b[0]-a[0])-src[0],a[1]+t*(b[1]-a[1])-src[1])+abs(a[2]+t*(b[2]-a[2])-src[2])*.5
            c=((b[0]-a[0])*h[0]+(b[1]-a[1])*h[1])/l/(math.hypot(*h) or 1) if h else 1; z=1 if c>=0 else -1; d+=25*(1-abs(c))
            if best is None or d<best[0]: best=(d,i,z)
    g=min(N,key=lambda k:math.dist(k,dst[:2])); i0,z0=best[1:]; cap=lambda i,z:nod(S[i]['p'][-1 if z>0 else 0]); D={(i0,z0):0}; B0={}; Q=[(0,i0,z0)]; fin=None
    while Q:
        d,i,z=heapq.heappop(Q); u=cap(i,z)
        if u==g: fin=(i,z); break
        if d>D[(i,z)]: continue
        for v,i2,z2 in G[u]:
            if i2==i and len(G[u])>1: continue
            q0=S[i]['p'][::z]; q1=S[i2]['p'][::z2]; a=math.atan2(q0[-1][1]-q0[-2][1],q0[-1][0]-q0[-2][0]); b=math.atan2(q1[1][1]-q1[0][1],q1[1][0]-q1[0][0]); t=abs((b-a+math.pi)%(2*math.pi)-math.pi)
            e=d+S[i2]['l']*(1 if S[i2]['w']>=6 else 1.6)+(60*t if t>.8 else 0)+(4000 if t>2.2 else 0)
            if e<D.get((i2,z2),1e18): D[(i2,z2)]=e; B0[(i2,z2)]=(i,z); heapq.heappush(Q,(e,i2,z2))
    if not fin: return None,0
    r=[fin]
    while r[-1]!=(i0,z0): r.append(B0[r[-1]])
    P=[]
    for i,z in reversed(r):
        q=S[i]['p'][::z]; o=min(4.5,max(1.2,S[i]['w']/4))
        for a,b in zip(q,q[1:]):
            l=math.dist(a[:2],b[:2])
            if l<.01: continue
            ux,uy=(b[0]-a[0])/l,(b[1]-a[1])/l
            for t in range(int(l/3)+1): P.append((a[0]+ux*3*t+uy*o,a[1]+uy*3*t-ux*o,a[2]+(b[2]-a[2])*3*t/l))
    # netezire: media pe 5 puncte
    P=[tuple(sum(P[min(len(P)-1,max(0,j+k))][x] for k in(-3,-1,0,1,3))/5 for x in range(3)) for j in range(len(P))]
    return P,sum(S[i]['l'] for i,z in r)
m=I['A']; tb=m.d(0x68be20); nn=m.d(0x68be60)
def oras(i): 
    t=m.d(tb+4*i); a=m.d(t+0x1c); return m.dbl(m.d(nn+4*m.d(a))+0x30,3)
NUME=['Mercury','WestWood','St Helena','SouthGate','SandyRanch','Foothill','RiverValley','EastWood','NorthHarbor','WindCliff','GreyStone']
def ruta(c):
    while DEST[c.k]:
        d=DEST[c.k].pop(0); DEST[c.k].append(d); q=c.st(); p,l=drum(q[0],oras(d),q[1])
        if p and l>300: c.path=p; c.at=min(range(min(len(p),400)),key=lambda i:math.dist(p[i][:2],q[0][:2])); c.dest=d; print(f'{time.time()-t0:.0f} s {c.k} -> {NUME[d]}, {l/1000:.1f} km',flush=True); return
        print('fara drum',c.k,d); 
        if not p: DEST[c.k].remove(d)
def unghi(c):      # unghiul pana la un punct de pe drum, la 12 m in fata
    p,h,v,_=c.st(); i=min(len(c.path)-1,c.at+4); q=c.path[i]; x=math.hypot(*h) or 1; ex,ey=q[0]-p[0],q[1]-p[1]
    return math.atan2((-ex*h[1]+ey*h[0])/x,(ex*h[0]+ey*h[1])/x),v
t0=time.time(); J=open('/tmp/drumeti.log','w')
for c in(A,B): c.V=[]; c.km=0; c.pr=(time.time(),0); c.mut=0; c.ant=c.st()[0]; c.vm=0; c.orase=[]; c.inv=0; c.kt=None; c.rau=0; c.loc=(0,0); c.inc=0; c.marsar=0; ruta(c)
tv=0; tr=t0
def viu(c): return os.path.exists(f'/proc/{c.m.p}') and not (os.path.exists(f'{c.k}/crash.log') and os.path.getsize(f'{c.k}/crash.log'))
try:
    while time.time()-t0<T:
        now=time.time()
        for c in(A,B):
            if not viu(c): raise SystemExit(f'{now-t0:.0f} s: A CAZUT {c.k} la {c.ant}')
        if now-tv>.4:
            tv=now
            for c in(A,B):
                own=c.m.d(c.m.d(0x6d0fd8)+0x268); c.V=[]
                for e in table(c.m):
                    v=c.m.d(e+0x1c) if e else 0
                    if v and v!=own: c.V.append(c.m.fl(v+0x228,3))
        for c in(A,B):
            an,vv=unghi(c); mut=c.kt is not None or now<c.inv     # in manevre, pilotul doar urmareste pozitia
            if mut: c.keys=lambda w:None
            p,v,e=drive(c,c.path,15,[q for q in c.V if abs(q[0]-c.ant[0])<60 and abs(q[1]-c.ant[1])<60]); d=math.dist(p[:2],c.ant[:2]); c.km+=d if d<60 else 0; c.ant=p; c.vm=max(c.vm,v); c.e=e; c.v=v
            c.__dict__.pop('keys',None)
            if c.at>c.pr[1]+4 or c.at<c.pr[1]-20: c.pr=(now,c.at); c.inc=0
            if c.kt is None and now-c.pr[0]<15 and abs(an)>1.2 and vv<6: c.kt=[now,an>0]                 # intoarcere din mai multe miscari, 7 s fiecare
            if c.kt and (abs(an)<.5 or now-c.kt[0]>42): c.kt=None
            if now-c.pr[0]>60: c.kt=None; c.inv=0
            if c.kt:
                l=c.kt[1]; c.keys({'Up','Left' if l else 'Right'} if int((now-c.kt[0])/7)%2==0 else {'Down','Right' if l else 'Left'})
            elif now<c.inv: c.keys({'Down'}|({'Left'} if c.inc%3==1 else {'Right'} if c.inc%3==2 else set()))
            elif now-c.pr[0]>12*(c.inc+1) and c.inc<2: c.inc+=1; c.inv=now+4+c.inc; c.marsar+=1
            elif now-c.pr[0]>58:      # blocat sau rasturnat: ESC -> 911, ca un jucator
                c.keys(set()); n=c.m.d(c.m.d(c.m.d(0x6d0fd8)+0x268)+0x509c)
                if f1(c.m.dbl(n+0x88))<15000: c.m.w(n+0x88,struct.pack('<d',40000.0))
                subprocess.run(['./ui.sh',c.k,'key','Escape'],stdout=-3); time.sleep(1.2); subprocess.run(['./ui.sh',c.k,'click','45','238'],stdout=-3); time.sleep(2)
                q=c.st()[0]; c.mut+=1; c.at=max(0,c.at-15); c.pr=(time.time(),c.at); c.inc=0; c.ant=q
                # drum nou de aici, daca 911 l-a lasat departe
                print(f'{now-t0:.0f} s {c.k} blocat la {[round(x) for x in p]}, 911 -> {[round(x) for x in q]}',flush=True)
                DEST[c.k].insert(0,c.dest); DEST[c.k].pop(); ruta(c)
                i=min(len(c.path)-20,c.at+6*min(5,c.rau)); z=c.path[i]; c.rau=c.rau+1 if math.dist(q[:2],c.loc[:2])<80 else 1; c.loc=q      # acelasi loc de mai multe ori: salt tot mai lung
                if SALT and i>c.at: subprocess.run(['python3','mv.py',c.k,str(z[0]),str(z[1]),str(q[2]+z[2]-c.path[c.at][2]+4)],stdout=-3); time.sleep(1); c.at=i; c.ant=c.st()[0]
                c.pr=(time.time(),c.at); c.inv=0; c.kt=None
            if SALT and p[2]<-25:       # saltul de test l-a pus sub asfalt: inapoi sus, mai in fata
                i=min(len(c.path)-20,c.at+10); z=c.path[i]; subprocess.run(['python3','mv.py',c.k,str(z[0]),str(z[1]),str(z[2]+7)],stdout=-3); time.sleep(1); c.at=i; c.ant=c.st()[0]; c.pr=(time.time(),i); c.jos=c.__dict__.get('jos',0)+1; print(c.k,'sub harta, ridicat',flush=True)
            if c.at>=len(c.path)-12: c.orase.append(NUME[c.dest]); c.keys(set()); ruta(c); c.pr=(now,c.at); c.inc=0
        if now-tr>30:
            tr=now; s=f'{now-t0:.0f} s '+' | '.join(f"{c.k} {[round(x) for x in c.ant]} {c.v*3.6:.0f} km/h abatere {c.e:.0f} {c.km/1000:.1f} km, {c.at*100//len(c.path)}% spre {NUME[c.dest]}, 911: {c.mut} marsarier {c.marsar}, RSS {int(open(f'/proc/{c.m.p}/status').read().split('VmRSS:')[1].split()[0])>>10} MB, masini {sum(1 for x in c.V)}" for c in(A,B)); print(s,flush=True)
        time.sleep(.03)
finally:
    for c in(A,B): c.keys(set())
    print('gata',round(time.time()-t0),'s',[(c.k,round(c.km/1000,1),'km orase',c.orase,'mutari',c.mut,'max',round(c.vm*3.6)) for c in(A,B)],flush=True)
