# parcate.py : vehiculele din parcari (tip 9 de vanzare, 0x101 de angajat), pe parcari, cu orasul cel mai apropiat
import sys,collections; sys.path.insert(0,'/home/claude/t/g')
from tab import *
T=[('Mercury',-2365,-22),('WestWood',-4082,-1820),('St Helena',-4300,2027),('SouthGate',-3022,-4615),('SandyRanch',-3300,3747),('Foothill',-915,-2772),('RiverValley',627,-535),('EastWood',1598,1873),('NorthHarbor',-1720,3905),('WindCliff',2377,-550),('GreyStone',4602,-5870)]
I=insts('v16.exe'); G=collections.defaultdict(list)
for k,m in sorted(I.items()):
    h=m.d(0x68a8f0); n=m.d(h); w=m.d(0x695c00); tb=struct.unpack('<500I',m.r(m.d(w+0x2c0+400),2000))
    while n!=h:
        pk,sl,ty,st,nr=m.i(n+0x78),m.i(n+0x7c),m.d(n+0x5c),m.d(n+0x64),m.i(n+0x54)
        if 0<=pk<30:
            e=tb[nr-100000] if 100000<=nr<100500 else 0; v=e and m.d(e+0x1c)
            p=m.fl(v+0x228,3)+m.fl(v+0x210,2) if v else tuple(m.dbl(n+0x138+8*q)[0] for q in range(3))
            G[pk].append((sl,k,ty,hex(st),nr,[round(float(x),1) for x in p]))
        n=m.d(n)
for pk in sorted(G):
    c=G[pk][0][5]; t=min(T,key=lambda t:np.hypot(t[1]-c[0],t[2]-c[1])); print('parcarea',pk,t[0],round(float(np.hypot(t[1]-c[0],t[2]-c[1]))),'m')
    for x in sorted(G[pk]): print('   ',x)
