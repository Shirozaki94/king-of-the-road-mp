# viteza unui oponent de departe dupa regula jocului (0x41AAA0), rulata in emulator: rubber.py exe
import sys,struct
from unicorn import *; from unicorn.x86_const import *
d=open(sys.argv[1],'rb').read()
def run(vp,gap,opp,dmg=0.0,tip=2):
    u=Uc(UC_ARCH_X86,UC_MODE_32); u.mem_map(0x400000,0x400000); u.mem_write(0x400000,d[:0x2c7000]); u.mem_write(0x7bc000,d[0x2c7000:]); u.mem_map(0x10000,0x20000); u.mem_map(0,0x1000)
    N,PL=0x20000,0x21000; W=lambda a,f,*v:u.mem_write(a,struct.pack(f,*v))
    W(N+0x54,'<i',7); W(N+0x5c,'<i',tip); W(N+0x1f8,'<d',5000+gap); W(PL+0x1f8,'<d',5000); W(0x66b6a0,'<d',vp/3.6)
    W(0x64ff00,'<d',dmg); W(0x64ff08,'<d',1.0); W(0x68c050,'<d',0.0); W(0x64ff10,'<d',-1.0)
    st={0x401870:b'\xc2\x08\x00',0x4018b0:b'\xc2\x04\x00',0x401000:b'\xdd\x05'+struct.pack('<I',0x64ff08)+b'\xc3',0x4d5bb0:b'\xdd\x05'+struct.pack('<I',0x64ff10)+b'\xc3',
        0x4cd760:b'\xdd\x05'+struct.pack('<I',0x64ff00)+b'\xc3',0x4171e0:b'\xb0'+bytes([opp])+b'\xc3',0x4d89a0:b'\x31\xc0\xc3',0x409f20:b'\xc3',
        0x477c00:b'\x8b\x44\x24\x04\xc7\x00'+struct.pack('<I',PL)+b'\xc3'}
    for a,b in st.items(): u.mem_write(a,b)
    W(0x18000,'<II',0x640000,N); u.reg_write(UC_X86_REG_ESP,0x18000); u.reg_write(UC_X86_REG_FPCW,0x27f)
    u.mem_write(0x640000,b'\xdd\x1d'+struct.pack('<I',0x64ff20)+b'\x90'); u.emu_start(0x41aaa0,0x640006)
    assert u.reg_read(UC_X86_REG_ESP)==0x18004
    return struct.unpack('<d',u.mem_read(0x64ff20,8))[0]*3.6
print('jucator km/h:            ',*[f'{v:5}' for v in (0,40,60,90,130)])
for n,g,o in (('sofer obisnuit',0,0),('oponent 300 m in urma',-300,1),('oponent 100 m in urma',-100,1),('oponent 100 m in fata',100,1),('oponent 300 m in fata',300,1)):
    print(f'{n:25}',*[f'{run(v,g,o):5.0f}' for v in (0,40,60,90,130)])
print('oponent stricat 50%, 90 km/h',round(run(90,-300,1,.5)),' tip 5',round(run(90,0,0,0,5)))
def near(gap,flag):
    # 0x4D46A6-0x4D4740: viteza dorita a unui camion incarcat langa jucator (m/s la ebp+0x10 si ebp+0x34)
    u=Uc(UC_ARCH_X86,UC_MODE_32); u.mem_map(0x400000,0x400000); u.mem_write(0x400000,d[:0x2c7000]); u.mem_write(0x7bc000,d[0x2c7000:]); u.mem_map(0x10000,0x20000)
    N,PL,E=0x20000,0x21000,0x18000; W=lambda a,f,*v:u.mem_write(a,struct.pack(f,*v))
    W(N+0x1f8,'<d',-5000+gap); W(PL+0x1f8,'<d',-5000.); W(E+8,'<I',N); W(E+0x10,'<d',20.); W(E+0x34,'<d',30.)
    u.mem_write(0x43f700,b'\xb8'+struct.pack('<I',flag)+b'\xc3'); u.mem_write(0x568670,b'\x8b\x44\x24\x04\xc7\x00'+struct.pack('<I',PL)+b'\xc3')
    u.reg_write(UC_X86_REG_EBP,E); u.reg_write(UC_X86_REG_ESP,E-0x60); u.reg_write(UC_X86_REG_FPCW,0x27f); u.emu_start(0x4d46a6,0x4d4740)
    assert u.reg_read(UC_X86_REG_ESP)==E-0x60
    return struct.unpack('<d',u.mem_read(E+0x34,8))[0]*3.6
print('langa jucator, viteza dorita:',*[f'{n} {near(g,f):.0f} |' for n,g,f in (('sofer obisnuit',0,0),('oponent 400 m in urma',-400,0x80),('200 m in urma',-200,0x80),('la egalitate',0,0x80),('200 m in fata',200,0x80),('400 m in fata',400,0x80))])
