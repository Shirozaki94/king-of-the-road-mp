import sys,time,subprocess; sys.path.insert(0,'/home/claude/t/g')
from tab import *
m=insts('v16.exe')['A']; o=m.d(0x6f2390); w=m.d(0x695c00)
m.w(0x6f23e0,struct.pack('<2i',12,1)); m.w(o+0x20,struct.pack('<d',m.dbl(w+0xb98)[0]*m.dbl(0x64a720)[0])); m.w(o+0x34,struct.pack('<2i',0,45)); m.w(o+0x3c,struct.pack('<i',5))
for i in range(16):
    time.sleep(1); print(i+1,m.d(o+0x3c),end=' | ')
    if i==1: subprocess.run('DISPLAY=:7 import -window root z0.png',shell=True)
    if i==9: subprocess.run('./ui.sh A key Return',shell=True)
print()
