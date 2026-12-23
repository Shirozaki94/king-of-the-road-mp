import sys,time; sys.path.insert(0,'/home/claude/t/g')
from tab import *
exe,N=sys.argv[1],int(sys.argv[2]); I=insts(exe); t0=time.time()
for i in range(N):
    R={}
    for k,m in I.items(): R[k]={n:m.d(e[7]+0x184) for n,(p,e) in tab(m).items() if e[0]==1 and e[7] and 100100<n<101000}
    A,B=R['A'],R['B']; print('%3.0f A loc %d rem %d | B loc %d rem %d | ale lui A lipsa pe B %s | ale lui B lipsa pe A %s'%(time.time()-t0,sum(x==0 for x in A.values()),sum(x!=0 for x in A.values()),sum(x==0 for x in B.values()),sum(x!=0 for x in B.values()),[n for n in A if A[n]==0 and n not in B],[n for n in B if B[n]==0 and n not in A])); time.sleep(8)
