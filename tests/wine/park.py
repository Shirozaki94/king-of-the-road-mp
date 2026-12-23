import sys; sys.path.insert(0,'/home/claude/t/g')
from tab import *
I=insts(sys.argv[1])
for k,m in I.items():
    a,b=m.d(0x68bbf8),m.d(0x68bbfc); se=m.d(0x68a8f0); print(k,'parcari',(b-a)//4,'cote',[m.i(0x68be30+4*i) for i in range(12)]); 
    for i in range(min((b-a)//4,40)):
        p=m.d(a+4*i); h=[m.i(p+4*j) for j in range(14)]; s,e=m.d(p+0x1c),m.d(p+0x20); n=(e-s)//36
        if i<3 or any(m.d(s+36*j+8)!=se for j in range(n)): print('  ',i,'locuri',n,'ocupat+28',m.i(p+0x28),[(j,hex(m.d(s+36*j+4)),m.d(s+36*j+8)!=se and (hex(m.d(s+36*j+8)),m.d(m.d(s+36*j+8)+0x5c))) for j in range(n) if m.d(s+36*j+4) or m.d(s+36*j+8)!=se][:12])
