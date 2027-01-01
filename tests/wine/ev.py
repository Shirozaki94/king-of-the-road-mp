import sys,time; sys.path.insert(0,'.')
from tab import *
I=insts('v16.exe')
def L(m):
    h=m.d(0x68a8fc); n=m.d(h); R={}
    while n!=h: e=m.d(n+8); R[m.r(m.d(e+0x20),40).split(b'\0')[0].decode()]=m.dbl(e+0x10)[0]; n=m.d(n)
    return R
a={k:L(m) for k,m in I.items()}; time.sleep(20); b={k:L(m) for k,m in I.items()}
for n in sorted(a['A']): print(n,*[(k,round(a[k].get(n,-1),1),round(b[k].get(n,-1),1)) for k in 'AB'])
