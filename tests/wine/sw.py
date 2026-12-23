import sys,time; sys.path.insert(0,'/home/claude/t/g')
from tab import *
I=insts('v13.exe'); t=(7*31*3)<<4; t0=time.time(); l={}; c={}
def st(m):
    r=[]
    for f in (0x6d1478,0x6d147c):
        n=m.d(t+f); r.append((hex(n),m.i(n+0x38)) if n else None)
    return r
while time.time()-t0<float(sys.argv[1]):
    for k,m in I.items():
        s=str(st(m)); ch=[m.d(x+0x1c) for x in struct.unpack('<32I',m.r(0x722a08,128)) if x]; s+=' sunete '+str(sorted(ch))
        if l.get(k)!=s: print('%.2f'%(time.time()-t0),k,s); l[k]=s
    time.sleep(.02)
