# salt.py : cheama 0x5D8D70 (mutarea in alta zona) pentru zone deja incarcate; lista de module nu trebuie sa se schimbe
import sys,subprocess,time; sys.path.insert(0,'/home/claude/t/g')
from tab import *
m=insts('v16.exe')['A']; w=m.d(0x695c00); s=lambda a:m.r(a,24).split(b'\0')[0].decode('latin1') if a>0x10000 else '-'
def L():
    x=m.d(w+0x1d4); r=[]
    while x: r.append((x,s(m.d(x+0x3c)))); x=m.d(x+8)
    return r
def cam():
    c=m.d(m.d(w+0x1e8)+0x4c); mod=m.d(c+0x24); return c,s(m.d(c+0xc)) if s(m.d(c+0xc)).isprintable() else '?',s(m.d(mod+0x3c))
a=L(); c0=cam(); print(len(a),'camera',[hex(c0[0]),*c0[1:]])
for off in range(4,0x40,4):
    v=s(m.d(c0[0]+off)) 
    if v.isprintable() and len(v)>2: print(hex(off),v)

A=lambda n:int(next(l.split()[0] for l in subprocess.check_output(['nm','/home/claude/t/v17.elf'],text=True).splitlines() if l.endswith(' '+n)),16)
def sari(mod,room):
    m.w(0x7d3f00,(mod.encode()+b'\0').ljust(64,b'\0')+room.encode()+b'\0')
    open('salt.gdb','w').write(f"""set pagination off
set confirm off
handle all nostop noprint pass
hbreak *{A('tick_'):#x}
cont
delete
printf "rezultat %x\\n",((int(*)(int,int,int)){A('salt_'):#x})({w},0x7d3f00,0x7d3f40)
detach
quit
""")
    return [l for l in subprocess.run(['gdb','-q','-batch','-p',str(m.p),'-x','salt.gdb'],capture_output=True,text=True,timeout=60).stdout.splitlines() if 'rezultat' in l or 'rror' in l or 'signal' in l]
if __name__=='__main__':
    for mod,room in (('dr','room_dr_010'),(c0[2],c0[1]),('dr','room_dr_099'),(c0[2],c0[1])):
        r=sari(mod,room); c=cam(); time.sleep(1.5); b=L(); print(mod,room,r,'camera',c[1:],'peste 1,5 s',cam()[1:],'module',len(b),'aceleasi',sorted(b)==sorted(a))
