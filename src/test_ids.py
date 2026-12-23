# Emuleaza alocatorul real de numere (0x4D782C..0x4D7854 + 0x5685E0) pe doua statii care inca nu si-au primit mesajele.
import sys,struct
from unicorn import *; from unicorn.x86_const import *
exe=open(sys.argv[1],'rb').read()
W=lambda u,a,v: u.mem_write(a,struct.pack('<I',v&0xffffffff)); R=lambda u,a: struct.unpack('<I',u.mem_read(a,4))[0]
class St:
    def __init__(s,idx):
        u=s.u=Uc(UC_ARCH_X86,UC_MODE_32); u.mem_map(0x400000,0x400000); u.mem_write(0x401000,exe[0x1000:0x24a000]); u.mem_map(0x10000,0x10000); u.mem_map(0x20000,0x20000)
        W(u,0x695c00,0x20000); W(u,0x695860,idx); W(u,0x68c280,idx); W(u,0x695868,2); u.mem_write(0x68c27c,b'\x01')
        s.used=set()
        # tabela de obiecte: 0x5E4980 inlocuit cu un hook
        u.hook_add(UC_HOOK_CODE,s.look,begin=0x5e4980,end=0x5e4980)
        # valoarea initiala, codul real de la 0x571734..0x571763
        u.reg_write(UC_X86_REG_ESP,0x18000); u.reg_write(UC_X86_REG_EAX,0); u.reg_write(UC_X86_REG_ESI,0); u.emu_start(0x571734,0x571763)
    def look(s,u,a,n,_):
        sp=u.reg_read(UC_X86_REG_ESP); ret,i=struct.unpack('<2I',u.mem_read(sp,8))
        u.reg_write(UC_X86_REG_EAX,1 if i in s.used else 0); u.reg_write(UC_X86_REG_ESP,sp+8); u.reg_write(UC_X86_REG_EIP,ret)
    def new(s):
        u=s.u; u.reg_write(UC_X86_REG_ESP,0x18000); u.emu_start(0x4d782c,0x4d7857,count=2000000); i=R(u,0x18014); s.used.add(i); return i
    def trailer(s):
        u=s.u; W(u,0x18100,0x18a88); W(u,0x18000,0x18100); W(u,0x17ffc,0x5000000 if 0 else 0x4d7854); u.reg_write(UC_X86_REG_ESP,0x17ffc); u.emu_start(0x5685e0,0x4d7854,count=2000000); i=R(u,0x18100); s.used.add(i); return i
if __name__=='__main__':
    A,B=St(0),St(1)
    a=[A.new() for _ in range(20)]; b=[B.new() for _ in range(20)]
    print('PC    ',a[:12]); print('Laptop',b[:12]); print('camioane cu acelasi numar:',len(set(a)&set(b)),'din 20')
    ta=[A.trailer() for _ in range(5)]; tb=[B.trailer() for _ in range(5)]; print('semiremorci',ta,tb,'comune',len(set(ta)&set(tb)))
