# cop.py A|B exe [dmin dmax]: muta o masina de politie proprie langa jucator, pe locul de drum al unei masini din trafic
import sys,subprocess; sys.path.insert(0,'/home/claude/t/g')
from tab import *
k,exe=sys.argv[1:3]; lo,hi=(float(x) for x in (sys.argv[3:5] or (20,120))); m=insts(exe)[k]
lv=m.d(0x6952a0); lp=m.fl(lv+0x228,2); s=m.d(0x68a8f0); n=m.d(s); cops=[];cars=[]
while n!=s:
    t=m.d(n+0x5c); rem=m.d(n+0x60)&0x100; p=m.dbl(n+0x138,2); d=((p[0]-lp[0])**2+(p[1]-lp[1])**2)**.5
    if t==5 and not rem and not m.d(n+0x60)&0x80000: cops.append((d,n))
    if t==8 and lo<d<hi: cars.append((d,n))
    n=m.d(n)
print('cops',len(cops),'cars',[(round(d),hex(n)) for d,n in sorted(cars)])
cop=sorted(cops)[0][1]; car=sorted(cars)[0][1]
loc=struct.unpack('<8i',m.r(car+0x28,32)); print(hex(cop),[hex(x&0xffffffff) for x in loc])
open('cop.gdb','w').write(f'''set pagination off
set confirm off
set unwindonsignal on
handle all nostop noprint pass
hbreak *0x42c470
cont
set $esp0=$esp
call ((void(*)(int,int,int,int,int,int,int,int,int))0x478740)({cop},{','.join(map(str,loc))})
call ((void(*)(int))0x477cf0)({cop})
set *(int*){cop+0x60}=*(int*){cop+0x60}|0x80000
delete
detach
quit
''')
print(subprocess.run(['timeout','60','gdb','-q','-batch','-p',str(m.p),'-x','cop.gdb'],capture_output=True,text=True).stdout[-500:])
