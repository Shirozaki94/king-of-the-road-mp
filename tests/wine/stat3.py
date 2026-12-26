import sys,time,math; sys.path.insert(0,'/home/claude/t/g')
from tab import *
I=insts('v16.exe'); 
def cpu(p): return sum(int(x) for x in open(f'/proc/{p}/stat').read().rsplit(')',1)[1].split()[11:13])
a={k:(m.i(0x77efbc),cpu(m.p)) for k,m in I.items()}; time.sleep(6)
for k,m in I.items():
    f=m.i(0x77efbc)-a[k][0]; c=cpu(m.p)-a[k][1]; n=ph=co=0
    for j,e in enumerate(struct.unpack('<400I',m.r(m.d(m.d(0x695c00)+0x2c0+400),1600))):
        v=m.d(e+0x1c) if e else 0
        if v:
            q=m.d(v+0x5460)
            if q: n+=1; nd=m.d(v+0x509c); ph+=m.d(nd+0x58)==0x12345678 and m.d(nd+0x60)&1
            else: co+=1
    print(k,'cadre/s',round(f/6,1),'cpu',round(c/6),'%','proprii',n,'cu fizica',ph,'copii',co,'erou',[round(x) for x in m.fl(m.d(m.d(0x6d0fd8)+0x268)+0x228,3)])
