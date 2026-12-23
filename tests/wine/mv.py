# mv.py A|B x y z : muta fizic camionul jucatorului (toate campurile care tin pozitia)
import sys,os,signal,struct,time; sys.path.insert(0,'/home/claude/t/g')
from tab import *
k=sys.argv[1]; X=[float(v) for v in sys.argv[2:5]]; m=insts('v16.exe')[k]
lv=m.d(m.d(0x6d0fd8)+0x268); q=m.d(lv+0x5460); os.kill(m.p,signal.SIGSTOP); time.sleep(.05)
p=m.fl(lv+0x228,3); D=[X[i]-p[i] for i in range(3)]; c=0
for base,n in ((lv,0x5578),(q,0x5000)):
    r=m.r(base,n); i=0
    while i<n-24:
        f=struct.unpack_from('<3f',r,i); d=struct.unpack_from('<3d',r,i)
        if all(abs(f[j]-p[j])<12 for j in (0,1)) and abs(f[2]-p[2])<6: m.w(base+i,struct.pack('<3f',*[f[j]+D[j] for j in range(3)])); c+=1; i+=12
        elif all(abs(d[j]-p[j])<12 for j in (0,1)) and abs(d[2]-p[2])<6: m.w(base+i,struct.pack('<3d',*[d[j]+D[j] for j in range(3)])); c+=1; i+=24
        else: i+=4
os.kill(m.p,signal.SIGCONT); print('campuri',c)
