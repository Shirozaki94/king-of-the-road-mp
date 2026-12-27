# oprit.py sec : cand clientul sta pe loc >20 s in cursa condusa, arata de ce (gaz, frana, masini langa el, poza)
import sys,time,math,subprocess; sys.path.insert(0,'/home/claude/t/g')
from tab import *
m=insts('v16.exe')['B']; T=float(sys.argv[1]); t0=time.time(); k=None; tk=0; done=0
while time.time()-t0<T:
    lv=m.d(m.d(0x6d0fd8)+0x268); p=m.fl(lv+0x228,3); now=time.time()
    if k is None or math.dist(k,p)>1: k,tk=p,now
    elif now-tk>20 and done<3:
        done+=1; tk=now+40; ph=m.d(lv+0x5460); print(round(now-t0),'s oprit la',[round(x) for x in p],'gaz',m.i(ph+0x2714)&0xffff,'frana',m.i(ph+0x2714)>>16,'v',m.fl(ph+0x332c)[0],'treapta',m.i(ph+0x1c1c),'benzina',m.fl(ph+0x3f14)[0],'niveluri',[round(x,2) for x in m.fl(ph+0x3ee0,1)+m.fl(ph+0x3fe4,1)+m.fl(ph+0x4018,1)],flush=True)
        for n,(o,e) in tab(m).items():
            if n<101000 and e[7] and e[7]!=lv and math.dist(m.fl(e[7]+0x228,3),p)<25: print('   ',n,round(math.dist(m.fl(e[7]+0x228,3),p),1),'fizica',m.d(e[7]+0x5460)!=0,'v',[round(x,1) for x in m.fl(e[7]+0x1b0,2)],flush=True)
        subprocess.run(f'DISPLAY=:8 import -window root /tmp/op{done}.png',shell=True)
    time.sleep(.5)
