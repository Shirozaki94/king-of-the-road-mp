# copia fiecarui vehicul fata de original (nr...)
import sys; sys.path.insert(0,'/home/claude/t/g')
from tab import *
I=insts('v16.exe'); T={k:tab(m) for k,m in I.items()}
for nr in sys.argv[1:]:
    nr=int(nr); o=[]
    for k,m in I.items():
        e=T[k].get(nr); v=e and e[1][7]
        o.append((k,'copie' if v and m.d(v+0x184) else 'original' if v else 'lipsa',v and [round(x,1) for x in m.fl(v+0x228,3)],v and [round(x,2) for x in m.fl(v+0x204,9)][3:5]))
    print(nr,o)
