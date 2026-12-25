import sys,time,struct,statistics as st; sys.path.insert(0,'/home/claude/t/g')
from tab import *
m=insts('v16.exe')['A']
def cpu(p): return int(open(f'/proc/{p}/task/{p}/schedstat').read().split()[0])/1e6
P={'tot':[],'fara drumuri':[(0x529323,b'\xeb\x58')],'fara pictograme':[(0x5b8030,b'\xc3')],'fara text':[(0x5e97a0,b'\xc3')],'fara nimic':[(0x574e14,b'\x31\xc0')]}
R={k:[] for k in P}
for r in range(5):
    for k,l in P.items():
        o=[(a,m.r(a,len(b))) for a,b in l]
        for a,b in l: m.w(a,b)
        time.sleep(.4); c,f=cpu(m.p),m.i(0x77efbc); time.sleep(1.6); R[k].append((cpu(m.p)-c)/max(1,m.i(0x77efbc)-f))
        for a,b in o: m.w(a,b)
for k,v in R.items(): print('%-16s'%k,round(st.median(v),1),[round(x) for x in v])
