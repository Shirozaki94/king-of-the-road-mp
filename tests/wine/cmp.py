import sys; sys.path.insert(0,'/home/claude/t/g')
from tab import *
def show(name='v10.exe',cls=(100,101)):
    I=insts(name); R={}
    for k,m in I.items():
        for n,(p,e) in tab(m).items():
            if e[0]==1 and e[7] and n//1000 in cls:
                o=e[7]; R.setdefault(n,{})[k]=(m.fl(o+0x228,3),m.i(o+0x28b4),m.d(o+0x5460)!=0,m.d(o+0x509c)!=0,m.d(m.d(o)+0),o)
    for n in sorted(R):
        s=str(n)+' '
        for k in 'AB':
            if k in R[n]: q=R[n][k]; s+=' | %s %8.1f %8.1f %6.1f typ%-4d ph%d ai%d @%x'%(k,*q[0],q[1],q[2],q[3],q[5])
            else: s+=' | %s %s'%(k,'-'*48)
        if len(R[n])==2: s+=' d=%.1f'%(sum((x-y)**2 for x,y in zip(R[n]['A'][0],R[n]['B'][0]))**.5)
        print(s)
if __name__=='__main__': show(sys.argv[1] if len(sys.argv)>1 else 'v10.exe')
