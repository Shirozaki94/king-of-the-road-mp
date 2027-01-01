# parcari.py x y raza : locurile de parcare ale jocului langa un punct, cine le ocupa si ce vehicule sunt in jur
import sys; sys.path.insert(0,'/home/claude/t/g')
from tab import *
X,Y,R=map(float,sys.argv[1:4]); I=insts('v16.exe')
for k,m in sorted(I.items()):
    o=m.d(m.d(0x6d0fd8)+0x268); print(k,'jucator',[round(x,1) for x in m.fl(o+0x228,3)],'directie',[round(x,2) for x in m.fl(o+0x210,2)])
m=I['B']; a,b=m.d(0x68bbf8),m.d(0x68bbfc); n=30; z=(b-a)//n if (b-a)%30==0 else 0; print('parcari',hex(a),b-a,z)
P=list(struct.unpack('<%dI'%((b-a)//4),m.r(a,b-a)))
for i in range((b-a)//4 if z==4 else n):
    p=P[i] if z==4 else a+i*z
    s,e=m.d(p+0x1c),m.d(p+0x20); L=[]
    for q in range(s,e,36):
        r=m.r(q,36); L.append((struct.unpack('<3d',r[:24]),struct.unpack('<3i',r[24:])))
    if L and any(np.hypot(c[0][0]-X,c[0][1]-Y)<R for c in L):
        print('parcare',i,len(L),[hex(x) for x in struct.unpack('<7I',m.r(p,28))])
        for c in L: print('    ',[round(x,1) for x in c[0]],c[1])
w=m.d(0x695c00)
for i,e in enumerate(struct.unpack('<500I',m.r(m.d(w+0x2c0+400),2000))):
    v=e and m.d(e+0x1c)
    if v:
        p=m.fl(v+0x228,3)
        if np.hypot(p[0]-X,p[1]-Y)<R: print('vehicul',i,[round(x,1) for x in p],'dir',[round(x,2) for x in m.fl(v+0x210,2)])
