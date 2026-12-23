import sys; sys.path.insert(0,'/home/claude/t/g')
from tab import *
I=insts('v16.exe'); r=sys.argv[1:]
for k,m in I.items():
    if r: 
        m.w(0x64b31c,struct.pack('<f',float(r[0])))
        if len(r)>1: n=m.d(m.d(m.d(0x6d0fd8)+0x268)+0x509c); m.w(n+0x88,struct.pack('<d',float(r[1])))
    lv=m.d(m.d(0x6d0fd8)+0x268); n=m.d(lv+0x509c); print(k,'raza',m.fl(0x64b31c)[0],'bani',m.dbl(n+0x88)[0],'masina mea',m.i(lv+0x4b4),'nr sofer',m.i(n+0x54),'poz',[round(x) for x in m.fl(lv+0x228,2)],'ang',m.d(0x68c0ac))
