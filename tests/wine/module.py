# module.py : modulele de harta incarcate, vehicule incarcate/total, memoria procesului
import sys; sys.path.insert(0,'/home/claude/t/g')
from tab import *
_A={l.split()[2]:int(l.split()[0],16) for l in subprocess.check_output(['nm','/home/claude/t/v17.elf'],text=True).splitlines() if len(l.split())==3}
def st(k,m,N=_A['NMOD'],DN=_A['DONE']):
    w=m.d(0x695c00); l=m.d(w+0x1e4); x=m.d(w+0x1d4); L=[]
    s=lambda a:m.r(a,24).split(b'\0')[0].decode('latin1') if a>0x10000 else '-'
    while x and len(L)<80: L.append(s(m.d(x+0x3c))); x=m.d(x+8)
    T=tab(m); inc=sum(1 for n,(o,e) in T.items() if e[0]==1)
    rss=[l for l in open(f'/proc/{m.p}/status') if l.startswith(('VmRSS','VmSize'))]
    fps=m.d(0x77efbc)
    print(k,'module',len(L),' '.join(L),'| cerute',m.d(N),'gata',m.d(DN),'incarcator',hex(m.d(l+0x10)),hex(m.d(l+0x14)),'| vehicule',inc,'/',len(T),'buget',m.d(w+0x2c0+0x7d0),'|',' '.join(x.split()[1]+x.split()[2] for x in rss),'cadru',fps)
if __name__=='__main__':
    for k,m in insts('v16.exe').items(): st(k,m)
