# panou.py sec : dupa pornire proaspata; ms pe cadru in ferestre de 1.5 s, doar cu panoul verificat pe ecran
import sys,time,subprocess,statistics as st; sys.path.insert(0,'/home/claude/t/g')
from tab import *
def cpu(p): return int(open(f'/proc/{p}/task/{p}/schedstat').read().split()[0])/1e6
m=insts('v16.exe')['A']
def pan():
    b=subprocess.check_output('DISPLAY=:7 import -window root -crop 35x550+980+130 -depth 8 rgb:-',shell=True); n=len(b)//3
    return sum(1 for i in range(0,n*3,3) if max(b[i:i+3])<70)/n>.5
def fer(R):
    a=pan(); time.sleep(.3); c,f=cpu(m.p),m.i(0x77efbc); time.sleep(1.5); n=m.i(0x77efbc)-f; c=cpu(m.p)-c
    if a==pan() and n>2: R[a].append(c/n)
R={True:[],False:[]}
for j in range(8): fer(R)
subprocess.run(['python3','mv.py','A','-3005','-4616.8','20.8'],stdout=-3); time.sleep(3)
t=time.time()
while time.time()-t<float(sys.argv[1]): fer(R)
for k,v in R.items(): print('cu panou' if k else 'fara    ', len(v), v and (round(st.median(v),1), round(min(v),1), round(max(v),1)))
