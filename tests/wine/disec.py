# disec.py : cu panoul ORDER deschis, opreste pe rand cate o parte a desenului
import sys,time,struct,subprocess,statistics as st; sys.path.insert(0,'/home/claude/t/g')
from tab import *
m=insts('v16.exe')['A']
def cpu(p): return int(open(f'/proc/{p}/task/{p}/schedstat').read().split()[0])/1e6
def pan():
    b=subprocess.check_output('DISPLAY=:7 import -window root -crop 35x550+980+130 -depth 8 rgb:-',shell=True); n=len(b)//3
    return sum(1 for i in range(0,n*3,3) if max(b[i:i+3])<70)/n>.5
P={'tot':[],'fara text':[(0x5e97e0,b'\xc3')],'fara icon 5b8030':[(0x5b8030,b'\xc3')],'fara fond 5b7d70':[(0x5b7d70,b'\xc3')],'fara linii 5b6a50':[(0x5b6a50,b'\xc3')],'fara 5b86d0':[(0x5b86d0,b'\xc3')],'fara panou 5691c0':[(0x5691c0,b'\xc3')]}
R={k:[] for k in P}
subprocess.run(['python3','mv.py','A','-3005','-4616.8','20.8'],stdout=-3); time.sleep(3)
for r in range(5):
    for k,l in P.items():
        a0=pan(); o=[(a,m.r(a,len(b))) for a,b in l]
        for a,b in l: m.w(a,b)
        time.sleep(.3); c,f=cpu(m.p),m.i(0x77efbc); time.sleep(1.3); v=(cpu(m.p)-c)/max(1,m.i(0x77efbc)-f)
        for a,b in o: m.w(a,b)
        time.sleep(.3)
        if a0 and pan(): R[k].append(v)
for k,v in R.items(): print('%-18s'%k,v and round(st.median(v),1),[round(x) for x in v])
