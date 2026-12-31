# start_din.py exe x y z : exe-ul porneste campania din alt loc (doar pentru teste)
import sys,struct,pefile
f=sys.argv[1]; d=bytearray(open(f,'rb').read()); p=pefile.PE(f); s=[x for x in p.sections if x.Name.startswith(b'.kotr')]
if s: r=bytes(d[s[0].PointerToRawData:s[0].PointerToRawData+s[0].SizeOfRawData]); k=(len(r.rstrip(b'\0'))+31)&~15; va=0x400000+s[0].VirtualAddress+k; o=s[0].PointerToRawData+k
else: va=0x649f00; o=va-0x400000
assert not any(d[o:o+80]),d[o:o+80].hex()
q=struct.pack('<3d',*map(float,sys.argv[2:5])); c=b''.join(b'\xc7\x05'+struct.pack('<I',0x68a900+4*i)+q[4*i:4*i+4] for i in range(6))
h=0x42307e; old=struct.unpack('<i',d[h-0x3fffff:h-0x3ffffb])[0]+h+5; c+=b'\xe9'+struct.pack('<i',old-(va+len(c)+5)); d[o:o+len(c)]=c
d[h-0x400000:h-0x3ffffb]=b'\xe8'+struct.pack('<i',va-(h+5)); open(f,'wb').write(d)
