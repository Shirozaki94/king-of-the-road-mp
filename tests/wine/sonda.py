# sonda.py sec : pune o sonda la 0x5E3FE0 (descarcarea unui vehicul) si arata lantul de apeluri cand se descarca multe deodata
import sys,time,collections; sys.path.insert(0,'/home/claude/t/g'); sys.argv,ARG=['x','0'],sys.argv
exec(open('/home/claude/t/g/prinde.py').read().split("while time.time()-t0")[0])
import capstone
C=capstone.Cs(capstone.CS_ARCH_X86,capstone.CS_MODE_32); RING=0x7D2000; CNT=0x7D1FF0
TEXT=(0x401000,0x649e00)
def pune(m):
    if m.r(0x5e3fe0,1)==b'\xe9': return
    b=m.r(0x7bc000,0x8000); n=len(b)
    while b[n-1]==0: n-=1
    s=0x7bc000+((n+0x3f)&~0xf); assert s+0x80<0x7c4000 and m.r(RING-16,0x1010)==bytes(0x1010)
    c=b'\x9c\x60'                                   # pushfd pushad
    c+=b'\xff\x05'+struct.pack('<I',CNT)             # inc [cnt]
    c+=b'\xa1'+struct.pack('<I',CNT)+b'\xc1\xe8\x03\x83\xe0\x07\xc1\xe0\x09'  # eax=((cnt>>3)&7)<<9
    c+=b'\x8d\xb8'+struct.pack('<I',RING)            # lea edi,[eax+ring]
    c+=b'\x8d\x74\x24\x24\xb9'+struct.pack('<I',128)+b'\xfc\xf3\xa5'   # esi=esp+0x24; 128 dword
    c+=b'\x61\x9d\x56\x8b\xf1\x57\x83\x3e\x01'
    c+=b'\xe9'+struct.pack('<i',0x5e3fe7-(s+len(c)+5))
    m.w(s,c); m.w(0x5e3fe0,b'\xe9'+struct.pack('<i',s-0x5e3fe5)+b'\x90\x90')
def lant(m,w):
    o=[]
    for x in w:
        if TEXT[0]<x<TEXT[1] or 0x7bc000<=x<0x7c4000:
            for k in (5,6,7,2,3):
                q=next(C.disasm(m.r(x-k,k),x-k),None)
                if q and q.mnemonic=='call' and q.size==k: o.append(hex(x)[2:]+(f'({q.op_str})' if k==5 else '')); break
    return o
for m in I.values(): pune(m)
t0=time.time(); last={k:0 for k in I}
while time.time()-t0<float(ARG[1]):
    for k,m in sorted(I.items()):
        c=m.d(CNT); 
        if c-last[k]>12:
            time.sleep(.1); c2=m.d(CNT); r=struct.unpack('<1024I',m.r(RING,4096)); S=collections.Counter()
            for q in range(8): S[' < '.join(lant(m,r[q*128:q*128+128])[:14])]+=1
            print(f'{time.time()-t0:.1f} {k}: {c2-last[k]} descarcari',{a:eu(x) for a,x in I.items()},flush=True)
            for q in range(8):
                w=r[q*128:q*128+128]
                if 0x425400 in w:
                    j=w.index(0x425400)+2; B=struct.pack('<128I',*w); D=lambda o:[float('%.4g'%x) for x in struct.unpack_from('<3d',B,j*4+o)] if j*4+o+24<=512 else None
                    print('    poz juc',D(0x7c),'viteza',D(0xc8),'v/4?',D(0x94),'vectori',D(0x34),D(0x4c),'spre',D(0x10)); break
            for s,n in S.most_common(2): print('    x%d'%n,s,flush=True)
            c=c2
        last[k]=c
    time.sleep(.1)
