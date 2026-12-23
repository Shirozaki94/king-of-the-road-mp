import sys,time,math,subprocess; sys.path.insert(0,'/home/claude/t/g')
from tab import *
import ctypes, os
EXE=os.environ.get('EXE','v10.exe')
class Car:
    def __init__(s,k,n=None):
        s.k=k; s.m=insts(EXE)[k]; s.disp={'A':':7','B':':8'}[k]; s.keys=set()
        T=tab(s.m)
        s.n=n or [q for q in sorted(T) if q<101000 and T[q][1][0]==1 and T[q][1][7] and s.m.d(s.m.d(T[q][1][7]+0x509c)+0x58) and s.isme(T[q][1][7])][0]
        s.o=T[s.n][1][7]
    def isme(s,o):
        p=s.m.d(o+0x509c); return s.m.d(p+0x58)==0x12345678 and s.m.d(p+0x5c)==1
    def pos(s):
        f=s.m.fl(s.o+0x204,12); return f[9],f[10],f[11],f[3],f[4]
    def set(s,want):
        ev=[]
        for k in s.keys-want: ev+=['keyup',k]
        for k in want-s.keys: ev+=['keydown',k]
        if ev: subprocess.run(['xdotool']+ev,env=dict(os.environ,DISPLAY=s.disp))
        s.keys=set(want)
    def go(s,tx,ty,rev=False,tol=2.5,vmax=6,tmax=60,heading=None):
        """drive to a point; with heading (hx,hy) follows the line through the target"""
        t0=time.time(); lp=s.pos(); lt=t0; v=0
        while time.time()-t0<tmax:
            time.sleep(0.06); p=s.pos(); t=time.time()
            if p[:2]!=lp[:2]: v=math.hypot(p[0]-lp[0],p[1]-lp[1])/(t-lt); lp=p; lt=t
            elif t-lt>.4: v=0
            fx,fy=p[3],p[4]
            if heading:
                hx,hy=heading; ex,ey=tx-p[0],ty-p[1]; al=(ex*hx+ey*hy)*( -1 if rev else 1); lat=-ex*hy+ey*hx  # lat>0: target line is to the left
                if al<tol: break
                L=10; aim=(hx*L*(1 if not rev else 1)-hy*max(-8,min(8,lat*(1 if not rev else -1))), hy*L+hx*max(-8,min(8,lat*(1 if not rev else -1))))
                cr=fx*aim[1]-fy*aim[0]; ang=math.atan2(cr,fx*aim[0]+fy*aim[1])
            else:
                dx,dy=tx-p[0],ty-p[1]; 
                if math.hypot(dx,dy)<tol: break
                if rev: dx,dy=-dx,-dy
                ang=math.atan2(fx*dy-fy*dx,fx*dx+fy*dy)
            w=set()
            st=ang if not rev else -ang
            if st>0.04: w.add('Left')
            elif st<-0.04: w.add('Right')
            if v<vmax: w.add('Up')
            s.set(w)
        s.set(set()); return p,v
    def stop(s,rev=False):
        s.set({'Down'}); lp=s.pos()
        for i in range(60):
            time.sleep(.15); p=s.pos()
            if math.hypot(p[0]-lp[0],p[1]-lp[1])<0.03: break
            lp=p
        s.set(set())
