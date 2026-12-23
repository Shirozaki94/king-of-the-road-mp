import sys; sys.path.insert(0,'/home/claude/t/g')
from veh import *
def tab(m):
    w=m.d(0x695c00); o={}
    for c in (100,101):
        t=m.d(w+0x2c0+c*4)
        if not t: continue
        L=struct.unpack('<500I',m.r(t,2000))
        for i in range(500):
            if L[i]:
                e=struct.unpack('<12I',m.r(L[i],48)); o[c*1000+i]=(L[i],e)
    return o
if __name__=='__main__':
    I=insts(sys.argv[1] if len(sys.argv)>1 else 'v10.exe'); 
    for k,m in I.items():
        T=tab(m)
        print(k,'trailers',[(n%1000,T[n][1][0]) for n in sorted(T) if n>=101000])
        print(k,'trucks',[(n%1000,T[n][1][0]) for n in sorted(T) if n<101000])
        n=[n for n in T if n>=101000][0]; e=T[n][1]
        print([round(x,1) if abs(x)<1e6 else 'x' for x in m.fl(e[6],40)]); print([hex(m.d(e[7]+4*i)) for i in range(8)] if e[7] else None)
        n=100000; e=T[n][1]; print([round(x,1) if abs(x)<1e6 else 'x' for x in m.fl(e[7],140)][90:])
