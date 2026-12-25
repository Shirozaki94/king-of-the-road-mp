# uz.py [set] : starea vehiculului (49 valori) si fisierul salvat
import sys,struct,os; sys.path.insert(0,'/home/claude/t/g')
from tab import *
for k,m in sorted(insts('v16.exe').items()):
    lv=m.d(m.d(0x6d0fd8)+0x268); q=m.d(lv+0x5460)
    if 'set' in sys.argv and k=='A':
        m.w(q+0x3f14,struct.pack('<f',0.4)); c=m.d(lv+0x2540)
        for i in range(9): m.w(c+0x14*i+0xc,struct.pack('<f',0.3))
        m.w(q+0x3cac+5*0x14,struct.pack('<f',0.25))
    c=m.d(lv+0x2540); st=[m.fl(c+0x14*i+0xc)[0] for i in range(9)]
    p=f'/home/claude/t/g/{k}/mp_save.dat'; f=open(p,'rb').read() if os.path.exists(p) else b''
    print(k,'benzina',round(m.fl(q+0x3f14)[0],3),'caroserie',[round(x,2) for x in st],'uzura',[round(m.fl(q+0x3cac+0x14*i)[0],2) for i in range(27)]); 
    if len(f)>68: g=struct.unpack_from('<49f',f,68); print('   fisier',len(f),f[:4],round(struct.unpack_from('<d',f,4)[0],2),[round(x,2) for x in g])
    else: print('   fisier',len(f))
