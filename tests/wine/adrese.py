# adrese.py : cat din cei 4 GB e folosit de joc, si cea mai mare bucata libera sub 2 GB / 4 GB
import sys; sys.path.insert(0,'/home/claude/t/g')
from tab import *
for k,m in insts('v16.exe').items():
    R=[(int(a,16),int(b,16),x) for l in open(f'/proc/{m.p}/maps') for a,b in [l.split()[0].split('-')] for x in [l.split()[1]+' '+' '.join(l.split()[5:])] if int(a,16)<1<<32]
    acc=sum(b-a for a,b,x in R if x[0]!='-'); res=sum(b-a for a,b,x in R if x[0]=='-')
    for L in (0x7fff0000,0xffff0000):
        last=0; g=0
        for a,b,x in sorted(R)+[(L,L,'')]:
            if a>L: break
            g=max(g,a-last); last=max(last,b)
        print(k,'limita',hex(L),'accesibil MB',sum(min(b,L)-a for a,b,x in R if x[0]!='-' and a<L)>>20,'rezervat',sum(min(b,L)-a for a,b,x in R if x[0]=='-' and a<L)>>20,'gol maxim MB',g>>20)
    print(' cele mai mari:',sorted(((b-a)>>20,hex(a),x) for a,b,x in R)[-10:])
