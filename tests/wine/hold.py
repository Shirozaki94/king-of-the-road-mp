import sys,time; sys.path.insert(0,'/home/claude/t/g')
from tab import *
k,T=sys.argv[1],float(sys.argv[2]); I=insts('v13.exe'); m=I[k]; o=I['B' if k=='A' else 'A']
m.w(0x4d1613,struct.pack('<I',0x64a860)); lv=m.d(0x6952a0); t0=time.time(); l=0; on=[0,0,0]
while time.time()-t0<T:
    m.w(lv+0x51d0,struct.pack('<I',2)); time.sleep(.004)
    if time.time()-l>2:
        l=time.time(); s=''
        for q in (m,o):
            for n,(p,e) in tab(q).items():
                if e[0]==1 and e[7] and q.i(e[7]+0x28b4)==7: s+=' | %d %s flag %d'%(n,[round(x) for x in q.fl(e[7]+0x228,3)],q.i(e[7]+0x51bc))
        print('%.0f'%(l-t0),m.d(lv+0x51d0),s)
m.w(0x4d1613,struct.pack('<I',0x64a690)); m.w(lv+0x51d0,b'\0'*4)
