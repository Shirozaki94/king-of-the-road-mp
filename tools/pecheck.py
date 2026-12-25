"""Regulile dupa care Windows accepta un .exe (Wine sare peste ele): sectiuni lipite una de alta, marimi, aliniere."""
import struct,sys
def check(d):
    bad=[]; pe=struct.unpack_from('<I',d,0x3c)[0]; n,=struct.unpack_from('<H',d,pe+6); opt=struct.unpack_from('<H',d,pe+20)[0]
    sa,fa=struct.unpack_from('<2I',d,pe+0x38); img,hdr=struct.unpack_from('<2I',d,pe+0x50); up=lambda x,a:(x+a-1)&~(a-1)
    so=pe+24+opt; next_=up(hdr,sa)
    if so+40*n>hdr: bad.append('antetul nu are loc de sectiuni')
    for k in range(n):
        name,vs,va,rs,ro=struct.unpack_from('<8s4I',d,so+40*k); name=name.rstrip(b'\0').decode()
        if va!=next_: bad.append(f'{name}: incepe la {va:#x}, Windows asteapta {next_:#x}')
        if rs and (ro%fa or rs%fa): bad.append(f'{name}: nealiniata in fisier')
        if rs and ro+rs>len(d): bad.append(f'{name}: iese din fisier')
        next_=va+up(vs or rs,sa)
    if up(img,sa)!=next_: bad.append(f'SizeOfImage {img:#x}, trebuia {next_:#x}')
    return bad
if __name__=='__main__':
    for f in sys.argv[1:]: print(f,check(open(f,'rb').read()) or 'bun')
