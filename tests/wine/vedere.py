import sys; sys.path.insert(0,'.')
from tab import *
def ved(m):
    w=m.d(0x695c00); v=m.d(w+0x1d8); r=m.d(w+0x1d0)
    return dict(far=m.dbl(v+0x10)[0],near=m.dbl(v+0x18)[0],plan=m.dbl(v+0x20)[0],rfar=m.dbl(r+0x2118)[0],rn=m.dbl(r+0x2110)[0],fog=m.fl(r+0x2158,2),mod=m.d(r+0x2160))
if __name__=='__main__':
    for k,m in insts('v16.exe').items(): print(k,ved(m))
