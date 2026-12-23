import sys,time; sys.path.insert(0,'/home/claude/t/g')
from tab import *
I=insts('v12.exe'); prev={}
t0=time.time()
while time.time()-t0<float(sys.argv[1]):
    for k,m in I.items():
        g={}; s=m.d(0x68a8f0); n=m.d(s)
        while n!=s:
            if m.d(n+0x5c)==8 and not m.d(n+0x60)&0x100: g[n]=(m.i(n+0x54),tuple(round(x) for x in m.dbl(n+0x138,2)))
            n=m.d(n)
        for n in set(g)-set(prev.get(k,{})): print(round(time.time()-t0,1),k,'nou',hex(n),g[n])
        for n in set(prev.get(k,{}))-set(g): print(round(time.time()-t0,1),k,'dispare',hex(n))
        prev[k]=g
    time.sleep(.3)
