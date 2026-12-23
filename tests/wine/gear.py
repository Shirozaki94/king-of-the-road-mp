import sys,time; sys.path.insert(0,'/home/claude/t/g')
from tab import *
I=insts('v15.exe'); T=float(sys.argv[1]); t0=time.time(); last={}
while time.time()-t0<=T:
    for k,m in I.items():
        lv=m.d(m.d(0x6d0fd8)+0x268); q=m.d(lv+0x5460); s=(m.d(q+0x2700),m.d(q+0x2704),m.d(q+0x2708)&0xffff,m.d(q+0x2710)&1,hex(m.d(q+0x2714)),m.d(q+0x2740)&0xffff,m.d(q+0x2758),m.d(q+0x275c),m.d(q+0x2760),m.d(q+0x4078),m.d(q+0x407c))
        if last.get(k)!=s: print(round(time.time()-t0,1),k,m.i(m.d(lv+0x509c)+0x54),s,[round(x) for x in m.fl(lv+0x228,2)],flush=True); last[k]=s
    time.sleep(.05)
