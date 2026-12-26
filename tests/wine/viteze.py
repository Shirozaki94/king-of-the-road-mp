# viteze.py sec : viteza soferilor AI, aproape si departe de jucator (nod +0x138 pozitie, +0x5C tip)
import sys,time,statistics as st; sys.path.insert(0,'/home/claude/t/g')
from tab import *
def nodes(m):
    s=m.d(0x68a8f0); n=m.d(s); o={}
    while n!=s and len(o)<3000:
        o[n]=(m.d(n+0x5c),m.dbl(n+0x138,2),m.i(n+0x28)); n=m.d(n)
    return o
I=insts('v16.exe'); T=float(sys.argv[1])
for k,m in I.items():
    lv=m.d(m.d(0x6d0fd8)+0x268); me=m.fl(lv+0x228,2); V={}
    a=nodes(m); t=time.time(); S=[a]
    for i in range(int(T/2)): time.sleep(2); S.append(nodes(m))
    dt=(time.time()-t)
    for n in a:
        if all(n in s for s in S):
            d=[((S[i+1][n][1][0]-S[i][n][1][0])**2+(S[i+1][n][1][1]-S[i][n][1][1])**2)**.5 for i in range(len(S)-1)]
            v=sum(d)/dt*3.6; r=((a[n][1][0]-me[0])**2+(a[n][1][1]-me[1])**2)**.5
            V.setdefault((a[n][0],'<600m' if r<600 else '>600m'),[]).append((round(v),round(max(d)/2*3.6)))
    for q,l in sorted(V.items()):
        mv=[x for x in l if x[0]>5]
        print(k,'tip',q,'total',len(l),'in mers',len(mv),mv and ('km/h median',st.median([x[0] for x in mv]),'max',max(x[0] for x in mv),'varf',max(x[1] for x in mv)))
