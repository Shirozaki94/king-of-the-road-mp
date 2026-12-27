# vmax.py : pentru fiecare vehicul cu fizica: model, putere, viteza maxima calculata de joc (0x4FEE60), masa, imbunatatiri; ruleaza codul jocului in emulator pe memoria vie
import sys,struct; sys.path.insert(0,'/home/claude/t/g')
from tab import *
from unicorn import *; from unicorn.x86_const import *
def vm(m,tech,load,eng=None):
    u=Uc(UC_ARCH_X86,UC_MODE_32); u.mem_map(0x400000,0x3d0000)
    u.mem_write(0x500000,m.r(0x500000,0x10000)); u.mem_write(0x601000,m.r(0x601000,0x49000)); u.mem_write(0x64a000,m.r(0x64a000,0x170000)); u.mem_write(0x7ba000,b'\0'*16)
    u.mem_map(0x10000,0x20000); u.mem_write(0x18000,struct.pack('<IIfII',0x640000,tech,load,0x20000,0x20010)); u.reg_write(UC_X86_REG_ESP,0x18000); u.reg_write(UC_X86_REG_FPCW,0x27f)
    u.mem_write(0x640000,b'\xdd\x1d'+struct.pack('<I',0x20020)+b'\x90'); u.emu_start(0x506f90,0x640006)
    return struct.unpack('<d',u.mem_read(0x20020,8))[0]*3.6
if __name__=='__main__':
    for k,m in insts('v16.exe').items():
        for n,(o,e) in sorted(tab(m).items()):
            v=e[7]
            if not v or n>=101000: continue
            p=m.d(v+0x5460)
            if not p: continue
            node=m.d(v+0x509c); fl=m.d(node+0x60); t=m.i(p+0x8cc); load=m.fl(p+0x2640)[0]
            L=load
            up=[]
            q=m.d(node+0x204)
            if q:
                q=m.d(q+0x10); up=[(i,m.i(q+16*i),round(m.dbl(q+16*i+8,1)[0],2)) for i in range(19)]
            eng=[m.i(p+a+0x28) for a in (0x3fc0,0x3ebc,0x3ff4,0x3ef0,0x3f24,0x3f58)]
            print(k,n,'tip',m.d(node+0x5c),hex(fl),'tech',t,'sarcina',round(L,1),'vmax %.0f'%vm(m,t,L),'acum %.0f km/h'%(m.fl(p+0x332c)[0]*3.6),'imb',[x[:2] for x in up if x[1]],'nivel',eng)
