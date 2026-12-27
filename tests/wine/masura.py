# masura.py sec [fisier] : pentru fiecare sofer incarcat aici: model, motor, cu/fara fizica, viteza; salturi de viteza intre probe
import sys,time,json,math,collections; sys.path.insert(0,'/home/claude/t/g')
from vmax import *
T=float(sys.argv[1]); I=insts('v16.exe'); t0=time.time(); R=[]
while time.time()-t0<T:
    for k,m in I.items():
        lv=m.d(m.d(0x6d0fd8)+0x268); me=m.fl(lv+0x228,2); gt=m.dbl(0x68c058)[0]
        for n,(o,e) in tab(m).items():
            if n>=101000 or e[0]!=1 or not e[7]: continue
            v=e[7]
            try:
                if m.d(v+0x184) or v==lv: continue
                nd=m.d(v+0x509c); p=m.d(v+0x5460); fl=m.d(nd+0x60); tip=m.d(nd+0x5c); pos=m.fl(v+0x228,3); rc=m.d(m.d(nd+0x204)+0x10)
                R.append((round(time.time()-t0,2),gt,k,n,m.i(v+0x28b4),m.i(rc),tip,fl,round(m.fl(p+0x332c)[0]*3.6,1) if p else None,[round(x,2) for x in pos],round(math.dist(pos[:2],me))))
            except Exception: pass
    time.sleep(.25)
json.dump(R,open(sys.argv[2] if len(sys.argv)>2 else '/tmp/mas.json','w'))
