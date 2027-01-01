# soferi.py : la clientul si gazda, cati soferi trec filtrul vechi "de angajat" si cati dintre ei au marfa la bord (aceia inchideau jocul)
import sys; sys.path.insert(0,'/home/claude/t/g')
from tab import *
def sof(m):
    h=m.d(0x68a8f0); n=m.d(h); R=[]
    while n!=h and len(R)<600: R.append(n); n=m.d(n)
    ok=[];cu=[]
    for n in R:
        p=n+8; g=lambda o:m.d(p+o)
        if g(0x54)!=2 or g(0x5c) in(0x100,0x101) or m.r(p+0x1e8,1)[0] or m.r(p+0x58,1)[0]&1 or m.r(p+0x59,1)[0]&1: continue
        if not g(0x1fc) or g(0xa8)!=h or g(0x98)!=g(0x9c): continue
        w=g(0x200)
        if not w or m.i(w+4)==-1: w=g(0x1fc)
        ok.append(n)
        if m.d(w+0x1c)!=m.d(w+0x20): cu.append(n)
    return len(R),len(ok),len(cu)
if __name__=='__main__':
    for k,m in sorted(insts('v16.exe').items()): print(k,'noduri %d, trec filtrul %d, cu marfa %d'%sof(m),'de angajat acum',m.d(0x68c0ac),'limita',m.d(0x68c0b0))
