import sys; sys.path.insert(0,'/home/claude/t/g')
from tab import *
for k,m in insts('v16.exe').items():
    for i,(q,e) in tab(m).items():
        v=e[7]
        if i>=101000 and e[0]==1 and v:
            L=[(hex(o),[round(x,1) for x in m.fl(v+o,3)]) for o in (0x228,0x254+36,0x710+0x14,0x284+36)]
            print(k,i,'copie' if m.d(v+0x184) else 'orig',L,'5a0',hex(m.d(v+0x10+0x5a0)),'obj',[round(x,2) for x in m.fl(v+0x110+0x50,16)],'struct',[round(x,1) for x in m.fl(e[6]+0xf8+36,3)])
