# prof.py A|B n : esantioane EIP + adrese de cod de pe stiva
import sys,subprocess,collections,struct,re; sys.path.insert(0,'/home/claude/t/g')
from tab import *
m=insts('v16.exe')[sys.argv[1]]; n=int(sys.argv[2])
open('prof.gdb','w').write('set pagination off\nset confirm off\nhandle all nostop noprint pass\n'+'info registers eip esp ebp\nx/220xw $esp\ndetach\nquit\n')
F=collections.Counter(); IC=collections.Counter()
import bisect
st=sorted(int(l.split()[0],16) for l in open('/home/claude/king.asm') if ' nop' not in l)
L=[l.rstrip() for l in open('/home/claude/king.asm')]; starts=[int(L[i+1].split()[0],16) for i in range(len(L)-1) if L[i].endswith(' nop') and not L[i+1].endswith(' nop')]
calls={int(L[i+1].split()[0],16) for i in range(len(L)-1) if ' call ' in L[i]}
f=lambda a:starts[bisect.bisect_right(starts,a)-1]
import os
tid=m.p
for k in range(n):
    o=subprocess.run(['gdb','-q','-batch','-p',str(tid),'-x','prof.gdb'],capture_output=True,text=True).stdout
    g=re.search(r'eip\s+0x([0-9a-f]+)',o)
    if not g: continue
    e=int(g[1],16); F[hex(f(e)) if 0x401000<=e<0x64a000 else 'dll/kotr '+hex(e)[:6]]+=1
    S=[int(x,16) for l in o.splitlines() if l.startswith('0x') and ':' in l for x in re.findall(r'0x([0-9a-f]{8})\b',l.split(':',1)[1])]
    for a in {f(x) for x in S if x in calls}: IC[hex(a)]+=1
print('in',F.most_common(14)); print('pe stiva',IC.most_common(40))
