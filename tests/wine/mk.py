import sys
src,dst=sys.argv[1:3]
d=bytearray(open(src,'rb').read())
def p(va,old,new):
    o=va-0x400000; assert d[o:o+len(old)]==bytes(old),hex(va); d[o:o+len(new)]=new
for va in (0x528282,0x52742f):
    p(va,b'\x68\xe0\x01\0\0',b'\x68\x7d\x02\0\0'); p(va+5,b'\x68\x80\x02\0\0',b'\x68\x2a\x03\0\0')
for va,n in ((0x5e2c39,0x32a),(0x5e2c5f,0x27d)):
    o=va-0x400000; assert d[o-1]==0x68 or d[o]==0x68, d[o-2:o+5].hex()
    k=o if d[o-1]==0x68 else o+1; d[k:k+4]=n.to_bytes(4,'little')
open(dst,'wb').write(d)
import struct
d=bytearray(open(dst,'rb').read())
if len(sys.argv)>3:
    W,H=800,600
    s=0x4E9A00
    st=b'\xc7\x44\x24\x04'+struct.pack('<I',W)+b'\xc7\x44\x24\x08'+struct.pack('<I',H); st+=b'\xe9'+struct.pack('<i',0x5e11e0-(s+len(st)+5))
    d[s-0x400000:s-0x400000+len(st)]=st
    d[0x1e1db3:0x1e1db8]=b'\xe8'+struct.pack('<i',s-0x5e1db8)
    open(dst,'wb').write(d)
    assert d[0x112849]==0xa1; d[0x112849:0x11284e]=b'\xb8'+struct.pack('<I',0x4000000)
    open(dst,'wb').write(d)
