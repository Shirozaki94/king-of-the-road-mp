import sys,struct,subprocess,numpy as np; sys.path.insert(0,'/home/claude/t/g')
from mem import *
def insts(name='v10.exe'):
    r={}
    for p in subprocess.check_output(['pgrep','-x',name]).split():
        s=open(f'/proc/{int(p)}/maps').read()
        r[s.split('/t/g/')[1][0]]=M(int(p))
    return r
def vehs(m):
    out={}
    for a,b,q in m.maps():
        if b-a<0x6000 or len(q)>5 and ('.dll' in q[5] or '.so' in q[5]): continue
        try: d=np.frombuffer(m.r(a,b-a),dtype='<i4')
        except Exception: continue
        n=(0x4b4-0x168)//4
        x=d[:-n]; y=d[n:]
        for i in np.nonzero((x>=100000)&(x<101500)&(y==2*(5*x.astype('i8')+500000)))[0]:
            o=a+int(i)*4-0x168; N=int(x[i])
            out[N]=(o,m.fl(o+0x1a4,3),m.i(o+0x28b4),m.d(o+0x509c),m.d(o+0x5460),m.fl(o+0x2c4,12))
    return out
def local(m): # local player's vehicle
    return m.d(0x6956b0)
if __name__=='__main__':
    I=insts(sys.argv[1] if len(sys.argv)>1 else 'v10.exe'); V={k:vehs(v) for k,v in I.items()}
    for N in sorted(set(V['A'])|set(V['B'])):
        f=lambda k: '%8.1f %8.1f %6.1f t%-3d ai%d ph%d'%(*V[k][N][1],V[k][N][2],V[k][N][3]!=0,V[k][N][4]!=0) if N in V[k] else '-'*45
        g=''
        if N in V['A'] and N in V['B']: g='%.1f'%(sum((x-y)**2 for x,y in zip(V['A'][N][1],V['B'][N][1]))**.5)
        print(N,f('A'),'|',f('B'),'|',g)
