# copii.py : masinile celuilalt calculator, asa cum se vad aici (intrare cu bitul 1 la +8)
import sys,time; sys.path.insert(0,'/home/claude/t/g')
from tab import *
def ent(m):
    w=m.d(0x695c00); t=m.d(w+0x2c0+400); o={}
    for i in range(500):
        e=m.d(t+4*i)
        if e:
            E=struct.unpack('<12I',m.r(e,48)); v=E[7]; s=E[6]
            o[100000+i]=dict(e=E,L=v!=0,cop=bool(E[2]&1),pos=[round(x) for x in m.fl(v+0x228,2)] if v else None,fiz=hex(m.d(v+0x5460)) if v else None,nod=hex(m.d(v+0x509c)) if v else None)
    return o
I=insts('v16.exe')
for k,m in I.items():
    o=ent(m); print(k,'intrari',len(o),'copii',sum(x['cop'] for x in o.values()),'copii incarcate',sum(x['cop'] and x['L'] for x in o.values()),'proprii incarcate',sum((not x['cop']) and x['L'] for x in o.values()))
    for i,x in o.items():
        if x['L']: print('  ',i,'copie' if x['cop'] else 'propriu',x['pos'],'fizica',x['fiz'],'nod',x['nod'],[hex(q) for q in x['e'][:5]])
    s=m.d(0x68a8f0); n=m.d(s); c={}
    while n!=s:
        q=(m.d(n+0x5c),bool(m.d(n+0x60)&0x100),m.i(n+0x54)>=0); c[q]=c.get(q,0)+1; n=m.d(n)
    print('   noduri (tip, al celuilalt, are numar):',c)
