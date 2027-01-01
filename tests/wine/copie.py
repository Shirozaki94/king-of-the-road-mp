# copie.py : pozitia fiecarui camion de jucator si a copiei lui pe celalalt calculator
import sys,time; sys.path.insert(0,'/home/claude/t/g')
from tab import *
I=insts('v16.exe')
for _ in range(4):
    for k,m in sorted(I.items()):
        o=m.d(m.d(0x6d0fd8)+0x268); n=m.d(o+0x168)-100000; q=I['B' if k=='A' else 'A']; w=q.d(0x695c00); v=q.d(q.d(q.d(w+0x2c0+400)+4*n)+0x1c)
        a=np.array(m.fl(o+0x228,3)); b=np.array(q.fl(v+0x228,3)); print(k,n,a.round(2),'copia',b.round(2),'dif',(b-a).round(3),'fizica',hex(q.d(v+0x5460)),'viteza',np.round(m.fl(o+0x234,3),2) )
    time.sleep(1)
