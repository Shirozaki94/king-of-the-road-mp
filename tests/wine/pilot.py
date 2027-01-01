# pilot.py sec : B ia o comanda cu oponenti la poarta si o conduce pe bune pe drumul oponentului; A vine in urma lui. Tastele jocului, fara teleportare.
import sys,time,math,os,subprocess,collections,heapq,ctypes; os.environ['EXE']='v16.exe'; sys.path.insert(0,'/home/claude/t/g')
from tab import *
X=ctypes.CDLL('libX11.so.6'); XT=ctypes.CDLL('libXtst.so.6'); X.XOpenDisplay.restype=ctypes.c_void_p; X.XStringToKeysym.restype=ctypes.c_ulong
X.XKeysymToKeycode.argtypes=[ctypes.c_void_p,ctypes.c_ulong]; X.XFlush.argtypes=[ctypes.c_void_p]; XT.XTestFakeKeyEvent.argtypes=[ctypes.c_void_p,ctypes.c_uint,ctypes.c_int,ctypes.c_ulong]
VAZ=float(os.environ.get('VAZ','7'))*9/9
LENT=float(os.environ.get('LENT','5'))   # viteza in intersectii, m/s
f1=lambda x:x[0] if isinstance(x,(tuple,list)) else x
class Car:
    def __init__(s,k,disp,m): s.k=k; s.m=m; s.d=X.XOpenDisplay(disp.encode()); s.c={n:X.XKeysymToKeycode(s.d,X.XStringToKeysym(n.encode())) for n in('Up','Down','Left','Right','space')}; s.on=set(); s.at=0; s.last=(0,None); s.stuck=time.time(); s.back=0; s.ph=None; s.yr=0
    def keys(s,want):
        for n in s.on-want: XT.XTestFakeKeyEvent(s.d,s.c[n],0,0)
        for n in want-s.on: XT.XTestFakeKeyEvent(s.d,s.c[n],1,0)
        X.XFlush(s.d); s.on=set(want)
    def st(s):
        v=s.m.d(s.m.d(0x6d0fd8)+0x268); f=s.m.fl(v+0x204,12); u=s.m.fl(v+0x1b0,3); return f[9:12],(f[3],f[4]),math.hypot(u[0],u[1]),v
I=insts('v16.exe'); A,B=Car('A',':7',I['A']),Car('B',':8',I['B'])
def table(m): return struct.unpack('<400I',m.r(m.d(m.d(0x695c00)+0x2c0+400),1600))
def opp():
    m=B.m; a,b=m.d(0x6898e0),m.d(0x6898e4); return [m.d(a+4*i) for i in range((b-a)//4)] if 0<b-a<400 else []
def drive(c,path,vmax,others=()):
    p,h,v,_=c.st(); n=c.at
    # inainteaza pe drum
    best=min(range(n,min(n+40,len(path))),key=lambda i:math.hypot(path[i][0]-p[0],path[i][1]-p[1])) if n<len(path) else n
    c.at=best; L=VAZ+v*(.9 if VAZ>=7 else .65); i=best
    while i<len(path)-1 and math.hypot(path[i][0]-p[0],path[i][1]-p[1])<L: i+=1
    q=path[i]; hx=math.hypot(*h) or 1; hh=(h[0]/hx,h[1]/hx); ex,ey=q[0]-p[0],q[1]-p[1]; al=ex*hh[0]+ey*hh[1]; la=-ex*hh[1]+ey*hh[0]; e=math.atan2(la,al); t=time.time(); hd=math.atan2(hh[1],hh[0])
    if c.ph:
        d=(hd-c.ph[1]+math.pi)%(2*math.pi)-math.pi; dt=t-c.ph[0]
        if dt>.03 and (d or dt>.2): c.yr=.5*c.yr+.5*d/dt; c.ph=(t,hd)
    else: c.ph=(t,hd)
    e-=c.yr*(.35+.012*v)
    # curbura inainte -> viteza
    j=min(len(path)-1,best+int(8+v*1.2)); k=min(len(path)-1,best+int(4+v*.6)); vm=vmax
    if j>k>best:
        a1=math.atan2(path[k][1]-path[best][1],path[k][0]-path[best][0]); a2=math.atan2(path[j][1]-path[k][1],path[j][0]-path[k][0]); t=abs((a2-a1+math.pi)%(2*math.pi)-math.pi); vm=min(vmax,max(LENT,vmax*(1-1.5*t)))
    for o in others:
        dx,dy=o[0]-p[0],o[1]-p[1]; a=dx*hh[0]+dy*hh[1]; l=abs(-dx*hh[1]+dy*hh[0])
        if 0<a<8+v*1.6 and l<2.4: vm=min(vm,max(0,(a-9)*.6))
    now=time.time(); w=set()
    if v>1: c.stuck=now
    if now<c.back: w={'Down','Left' if e<0 else 'Right'}
    else:
        if now-c.stuck>9 and vm>2: c.back=now+3; c.stuck=now+3
        th=.03+.02*(v>15)
        if e>th: w.add('Left')
        elif e<-th: w.add('Right')
        if v<vm-.7: w.add('Up')
        elif v>vm+1.2: w.add('Down')
    c.keys(w); return p,v,math.hypot(path[best][0]-p[0],path[best][1]-p[1])
