# vecini.py exe x y z : pentru teste, muta locul de start al celui de-al doilea jucator (constantele din loc_)
import sys,struct
f=sys.argv[1]; d=bytearray(open(f,'rb').read()); i=d.find(b'.kotr\0'); vs,va,rs,ro=struct.unpack('<4I',d[i+8:i+24])
for v,n in zip((-4058.2,-2246.2),sys.argv[2:4]):
    for fm in ('<d','<f'):
        a,b=struct.pack(fm,v),struct.pack(fm,float(n)); c=d[ro:ro+rs].count(a)
        if c: k=d.index(a,ro); d[k:k+len(a)]=b; print(n,fm,c); break
    else:
        a=struct.pack('<d',v); b=struct.pack('<d',float(n)); k1=d.index(a[:4],ro); d[k1:k1+4]=b[:4]; k2=d.index(a[4:],ro); d[k2:k2+4]=b[4:]; print(n,'bucati')
open(f,'wb').write(d)
