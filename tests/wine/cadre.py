# cadre.py secunde : timp pe cadru si cat din el e in codul jocului (nu in desenare), firul principal
import sys,time; sys.path.insert(0,'/home/claude/t/g')
from tab import *
I=insts('v16.exe'); T=float(sys.argv[1])
def cpu(m):
    f=open(f'/proc/{m.p}/task/{m.p}/stat').read().rsplit(')',1)[1].split(); return (int(f[11])+int(f[12]))/100
FR=0x68a8e8
def fr(m): return m.d(CAD)
import re
CAD=int(re.search(r'fps=m\.d\((0x[0-9a-f]+)\)',open('/home/claude/t/g/module.py').read())[1],16)
a={k:(fr(m),cpu(m)) for k,m in I.items()}; time.sleep(T)
for k,m in I.items(): n=fr(m)-a[k][0]; print(k,'cadre/s %.1f'%(n/T),'procesor fir principal ms/cadru %.0f'%((cpu(m)-a[k][1])/max(n,1)*1000))
