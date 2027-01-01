# coada.py : pune in lista cozii masini alese si verifica exact care se descarca: cele de departe da, cele de langa un jucator nu
import sys,time,subprocess; sys.path.insert(0,'/home/claude/t/g')
from tab import *
I=insts('v16.exe'); S={l.split()[2]:int(l.split()[0],16) for l in subprocess.check_output(['nm','../v17.elf'],text=True).splitlines() if len(l.split())==3}
def eu(m): return m.fl(m.d(m.d(0x6d0fd8)+0x268)+0x228,2)
def inc(m):
    w=m.d(0x695c00); R={}
    for i,e in enumerate(struct.unpack('<500I',m.r(m.d(w+0x2c0+400),2000))):
        if e and m.d(e+0x1c): R[100000+i]=m.fl(m.d(e+0x1c)+0x228,2)
    return R
for k in sorted(I):
    m=I[k]; P=[eu(x) for x in I.values()]; V=inc(m); h=m.d(0x68a8f0); n=m.d(h); mea=m.d(m.d(m.d(0x6d0fd8)+0x268)+0x509c); dep=[];lg=[]
    while n!=h:
        nr=m.d(n+0x54)
        if nr in V and n not in(mea,) and m.d(n+0x5c)==2 and not m.r(n+0x61,1)[0]&1:
            d=min(np.hypot(V[nr][0]-p[0],V[nr][1]-p[1]) for p in P); (dep if d>600 else lg if d<400 else []).append((n,nr))
        n=m.d(n)
    al=dep[:5]; L=al+lg[:5]; a=set(inc(m)); pierd=set(); t0=time.time()
    while time.time()-t0<4:
        m.w(S['JN'],struct.pack('<%dI'%len(L),*[x for x,_ in L])); m.w(S['jn_'],struct.pack('<I',len(L))); m.w(0x68c098,b'\1'); pierd|=a-set(inc(m)); time.sleep(.03)
    print(k,'coada departe',[x for _,x in al],'coada langa',[x for _,x in lg[:5]],'| descarcate',sorted(pierd),'din',len(a),flush=True)
    m.w(0x68c098,b'\0'); time.sleep(20); print('   dupa 20 s revenite',len(pierd&set(inc(m))),'din',len(pierd))
