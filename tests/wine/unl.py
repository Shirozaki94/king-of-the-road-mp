# unl.py A nr exe : descarca vehiculul nr exact cum o face descarcarea regiunii (0x5e3fe0)
import sys,subprocess; sys.path.insert(0,'/home/claude/t/g')
from tab import *
k,nr,exe=sys.argv[1],int(sys.argv[2]),sys.argv[3]; m=insts(exe)[k]; e=tab(m)[nr][0]; w=m.d(0x695c00)
open('unl.gdb','w').write(f'''set pagination off
set confirm off
handle all nostop noprint pass
hbreak *0x42129f
cont
set $o=$ecx
set $ecx={e}
call ((void(*)(int,int))0x5e3fe0)({e},{w+0x2c0})
delete
detach
quit
''')
# 0x5e3fe0 e thiscall cu un argument: cod intermediar pe stiva
s=open('unl.gdb').read().replace(f'set $o=$ecx\nset $ecx={e}\ncall ((void(*)(int,int))0x5e3fe0)({e},{w+0x2c0})\n',f'''set $p=0x77ef40
set *(unsigned char*)($p)=0xb9
set *(int*)($p+1)={e}
set *(unsigned char*)($p+5)=0x68
set *(int*)($p+6)={w+0x2c0}
set *(unsigned char*)($p+10)=0xb8
set *(int*)($p+11)=0x5e3fe0
set *(unsigned char*)($p+15)=0xff
set *(unsigned char*)($p+16)=0xd0
set *(unsigned char*)($p+17)=0xc3
call ((void(*)())$p)()
''')
open('unl.gdb','w').write(s)
print(subprocess.run(['timeout','40','gdb','-q','-batch','-p',str(m.p),'-x','unl.gdb'],capture_output=True,text=True).stdout[-160:])
