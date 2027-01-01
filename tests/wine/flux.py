# flux.py : ce contine traficul dintre jocuri, pe tipuri de mesaje (din /tmp/PCAP, scris de internet.py cat exista /tmp/cap)
import struct,collections,sys
FIS=sys.argv[1] if len(sys.argv)>1 else '/tmp/PCAP'; d=open(FIS,'rb').read(); o=0; seg={0:{},1:{}}
while o+5<=len(d):
    n,f=struct.unpack_from('<IB',d,o); p=d[o+5:o+5+n]; o+=5+n
    if len(p)<40 or p[9]!=6: continue
    ih=(p[0]&15)*4; seq=struct.unpack_from('>I',p,ih+4)[0]; th=(p[ih+12]>>4)*4; q=p[ih+th:]
    if q: seg[f][seq]=q
for f in (1,0):
    s=sorted(seg[f].items()); b=bytearray(); nx=None
    for a,q in s:
        if nx is None: nx=a
        if a+len(q)<=nx: continue
        if a>nx: b=bytearray(); nx=a        # gol: reincep
        b+=q[nx-a:]; nx=a+len(q)
    i=0; C=collections.Counter(); Z=collections.Counter(); tot=nm=0
    while i+16<len(b) and not (b[i:i+4] in(b'\3\0\0\0',b'\4\0\0\0') and struct.unpack_from('<I',b,i+12)[0]<60000 and struct.unpack_from('<I',b,i+4)[0] in(0x23451001,0x34562002)): i+=1
    while i+16<=len(b):
        t,fr,to,l=struct.unpack_from('<4I',b,i)
        if l>100000 or t>4: break
        m=b[i+16:i+16+l]; i+=16+l; tot+=16+l; nm+=1; k=8
        if l<8: continue
        for _ in range(struct.unpack_from('<I',m,4)[0]):
            if k+5>len(m): break
            q=struct.unpack_from('<I',m,k+1)[0]
            if m[k]==0x78: n=9+struct.unpack_from('<I',m,k+5)[0]; q='mesaj '+hex(q) if q<0x1000 else 'bloc vehicul' if q<3e6 else 'bloc altul'
            elif m[k]==7: n=30; q='pozitie masina' if q<2020000 else 'pozitie semiremorca' if q<2999000 else 'pozitie tomberon'
            elif m[k] in(1,2,3,4,5,6): n={1:9,2:9,3:9,4:13}.get(m[k],9); q='tip %d'%m[k]
            else: Z['necunoscut %x'%m[k]]+=len(m)-k; break
            C[q]+=1; Z[q]+=n; k+=n
    print('A->B' if f else 'B->A','total',tot>>10,'KB in',nm,'mesaje')
    for m,z in Z.most_common(12): print('   ',m,'x',C[m],'KB',round(z/1024,1))
