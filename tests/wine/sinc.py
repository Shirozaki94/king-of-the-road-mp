# sinc.py N : diferenta de pozitie intre cele doua jocuri pentru fiecare vehicul, pe distante fata de celalalt jucator
import time; from pilot import *
R=collections.defaultdict(list)
for _ in range(int(sys.argv[1])):
    P={}
    for c in (A,B):
        d={}
        for n,(o,e) in tab(c.m).items():
            v=e[7]
            if e[0]==1 and v and n<101000: d[n]=(c.m.fl(v+0x228,2),c.m.d(v+0x184))
        P[c.k]=(d,c.st()[0])
    for n in set(P['A'][0])&set(P['B'][0]):
        a,ca=P['A'][0][n]; b,cb=P['B'][0][n]
        own,other=(a,P['B'][1]) if not ca else (b,P['A'][1])
        D=math.dist(own,other[:2]); R['0-1 km' if D<1000 else '1-2,5' if D<2500 else 'peste 2,5'].append(math.dist(a,b))
    time.sleep(.5)
for k,s in sorted(R.items()): s.sort(); print(k,'n',len(s),'mediana %.1f m'%s[len(s)//2],'p95 %.1f'%s[int(len(s)*.95)],'max %.0f'%s[-1])
