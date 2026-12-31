# livr.py A|B [oras] : ia marfa de la poarta, schimba destinatia in orasul de aici si descarca = o livrare platita
import sys,struct,subprocess,time; sys.path.insert(0,'/home/claude/t/g')
from tab import *
K=sys.argv[1]; m=insts('v16.exe')[K]; T=int(sys.argv[2]) if len(sys.argv)>2 else 3
def om(): return m.d(m.d(m.d(0x6d0fd8)+0x268)+0x509c)
def marfa():
    n=om(); r=[]
    for o in (0x208,0x204):
        W=m.d(n+o)
        if W>0x10000 and W<0xffff0000 and m.i(W+4)!=-1:
            b,e=m.d(W+0x1c),m.d(W+0x20)
            while b and b<e: r.append((b,m.i(b),m.i(b+0xc),m.i(b+0x10),round(m.dbl(b+0x40)[0]))); b+=0x90
            break
    return r
def bani(): return round(m.dbl(om()+0x88)[0])
def tasta(k): subprocess.run(['./ui.sh',K,'key',k,'.3']); time.sleep(2.5)
if __name__=='__main__':
    if m.fl(m.d(m.d(0x6d0fd8)+0x268)+0x228,3)[0]<-3012: subprocess.run(['python3','mv.py',K,'-3005.0',str(m.fl(m.d(m.d(0x6d0fd8)+0x268)+0x228,3)[1]),'20.9'],stdout=-3); time.sleep(4)
    print('bani',bani(),'marfa',marfa()); 
    if not marfa(): tasta('KP_Add')
    print('dupa incarcare',marfa(),'bani',bani())
    for b in marfa(): m.w(b[0]+0xc,struct.pack('<i',T))
    p=m.fl(m.d(m.d(0x6d0fd8)+0x268)+0x228,3); subprocess.run(['python3','mv.py',K,str(-3020.0),str(p[1]),str(p[2]+.03)],stdout=-3); time.sleep(4)   # poarta 1 = descarcare
    tasta('KP_Subtract'); print('dupa descarcare',marfa(),'bani',bani())
