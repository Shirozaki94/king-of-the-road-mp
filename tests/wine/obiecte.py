# obiecte.py : ce obiecte trimite fiecare calculator la fiecare cadru (dupa numarul vehiculului si tip)
import sys,collections; sys.path.insert(0,'/home/claude/t/g')
from tab import *
for k,m in insts('v16.exe').items():
    w=m.d(0x695c00); print(k,'dimensiune mesaj',m.d(w+0x2090+8)-m.d(w+0x2090+4)); C=collections.Counter()
    for off in range(0x1f28,0x2090,4):
        pass
    for base in (0x1f28,0x206c):
        x=m.d(w+base+8); n=0; D=collections.Counter()
        while x and n<5000:
            i=m.d(x+0xc); t=m.d(x+0x10); j=(i-2000000)//10 if 2000000<=i<2030000 else -1; D[(j//1000 if j>=0 else 'alt',i%10 if j>=0 else i//1000000,t)]+=1; x=m.d(x+8); n+=1
        print('  lista',hex(base),n,sorted(D.items(),key=str)[:30])
