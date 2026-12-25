import sys; sys.path.insert(0,'/home/claude/t/g')
from tab import *
import time
I=insts('v16.exe'); P=lambda m:(lambda lv:m.fl(lv+0x228,2))(m.d(m.d(0x6d0fd8)+0x268))
a={k:P(m) for k,m in I.items()}; f={k:m.i(0x77efbc) for k,m in I.items()}; time.sleep(3)
for k,m in sorted(I.items()): b=P(m); print(k,'cadre/s',round((m.i(0x77efbc)-f[k])/3,1),'km/h',round(((b[0]-a[k][0])**2+(b[1]-a[k][1])**2)**.5/3*3.6),'taste',[hex(v) for v in range(0x127) if m.r(0x6d08a8+2*v,1)[0]])
