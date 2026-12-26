# fizprop.py sec : NPC-urile aflate langa CELALALT jucator (sub 75 m) si departe de cel care le conduce (peste 110 m): cu fizica sau pe sine?
import sys,time,math,collections; sys.path.insert(0,'/home/claude/t/g')
from tab import *
T=float(sys.argv[1]); I=insts('v16.exe'); t0=time.time(); C=collections.Counter(); V=collections.defaultdict(list); near=collections.Counter()
def pos(m): return m.fl(m.d(m.d(0x6d0fd8)+0x268)+0x228,3)
while time.time()-t0<T:
    P={k:pos(m) for k,m in I.items()}
    for k,m in I.items():
        o='AB'[k=='A']
        for j,e in enumerate(struct.unpack('<400I',m.r(m.d(m.d(0x695c00)+0x2c0+400),1600))):
            v=m.d(e+0x1c) if e else 0
            if not v or j in (0,9) or not m.d(v+0x5460): continue
            n=m.d(v+0x509c)
            if m.d(n+0x58)!=0x12345678 or m.d(n+0x5c)==9: continue
            q=m.fl(v+0x228,3); d1,d2=math.dist(q,P[k]),math.dist(q,P[o]); f=m.d(n+0x60)&1
            if d2<75 and d1>110: C['fizica' if f else 'pe sine']+=1
            elif d1<75: near['fizica' if f else 'pe sine']+=1
    time.sleep(.3)
print('distanta dintre jucatori acum',round(math.dist(P['A'],P['B'])),'| langa celalalt jucator, departe de al lui:',dict(C),'| langa jucatorul lui:',dict(near))
