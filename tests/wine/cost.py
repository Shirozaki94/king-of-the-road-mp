# timp de procesor al firului principal, pe cadru (ms); firele de desenare nu intra la socoteala
import sys,time,os; sys.path.insert(0,'/home/claude/t/g')
from tab import *
S=float(sys.argv[1]) if len(sys.argv)>1 else 6
def cpu(p): f=open(f'/proc/{p}/task/{p}/schedstat').read().split(); return int(f[0])/1e6
I=insts('v16.exe'); fr=lambda m:m.i(0x77efbc)
a={k:(cpu(m.p),fr(m),time.time()) for k,m in I.items()}; time.sleep(S)
for k,m in sorted(I.items()):
    c,f,t=a[k]; n=max(1,fr(m)-f); lv=m.d(m.d(0x6d0fd8)+0x268); print(k,'ms/cadru',round((cpu(m.p)-c)/n,1),'cadre/s',round(n/(time.time()-t),1),'poz',[round(x) for x in m.fl(lv+0x228,2)])
