# look.py A B dist : pune A in spatele lui B, pe directia in care priveste A
import sys,subprocess; sys.path.insert(0,'/home/claude/t/g')
from tab import *
I=insts('v16.exe'); a,b,D=sys.argv[1],sys.argv[2],float(sys.argv[3]); m,q=I[a],I[b]
P=lambda x:x.d(x.d(0x6d0fd8)+0x268)
R=m.fl(P(m)+0x204,9); t=q.fl(P(q)+0x228,3); print([round(v,2) for v in R])
f=R[0:3] if len(sys.argv)<5 else R[3:6]
print(subprocess.run(['python3','mv.py',a]+[str(t[i]-D*f[i]) for i in (0,1)]+[str(t[2]+.3)],capture_output=True,text=True).stdout)
