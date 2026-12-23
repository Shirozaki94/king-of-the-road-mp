import sys; sys.path.insert(0,'/home/claude/t/g')
from tab import *
I=insts('v15.exe'); P={}
for k,m in I.items(): P[k]=m.fl(m.d(m.d(0x6d0fd8)+0x268)+0x228,2)
for k,m in I.items():
    s=m.d(0x68a8f0); n=m.d(s); o='B' if k=='A' else 'A'
    while n!=s:
        if m.d(n+0x5c)==1: q=m.dbl(n+0x138,2); w=P[o] if m.d(n+0x60)&0x100 else P[k]; print(k,'vede pe',o if m.d(n+0x60)&0x100 else k,'la',[round(x) for x in q],'real',[round(x) for x in w])
        n=m.d(n)
