# misiuni.py convoi|duel|renunta : scenariu complet cu doua jocuri (LA=0 LB=0), la portile din SouthGate
import sys; sys.argv,SC=['x','B'],sys.argv[1]
exec(open('/home/claude/t/g/livr.py').read().split("if __name__")[0].replace("K=sys.argv[1]; m=insts('v16.exe')[K]; T=int(sys.argv[2]) if len(sys.argv)>2 else 3",""))
import subprocess,time
I=insts('v16.exe'); S={l.split()[2]:int(l.split()[0],16) for l in subprocess.check_output(['nm','../v17.elf'],text=True).splitlines() if len(l.split())==3}
class J:
    def __init__(s,k): s.k=k; s.m=I[k]
    def om(s): return s.m.d(s.m.d(s.m.d(0x6d0fd8)+0x268)+0x509c)
    def loc(s): return s.m.fl(s.m.d(s.m.d(0x6d0fd8)+0x268)+0x228,3)
    def du(s,x,y=-4616.75): subprocess.run(['python3','mv.py',s.k,str(x),str(y),'20.92'],stdout=-3); time.sleep(3)
    def tasta(s,k): subprocess.run(['./ui.sh',s.k,'key',k,'.3']); time.sleep(2)
    def bani(s): return round(s.m.dbl(s.om()+0x88)[0])
    def marfa(s):
        global m,om; m=s.m; om=s.om; return marfa()
    def st(s): return {n:s.m.i(S[n]) for n in ('MT','HT','DU','DT','MD','HD','MR','HR')}
A,B=J('A'),J('B')
def poza(n):
    subprocess.run(['./shot.sh']); subprocess.run(['convert','ab.png','-crop','1600x600+0+0','+repage','-resize','1200x',f'/tmp/mis_{n}.png'])
def arata(t): print(t,'| A',A.bani(),A.st(),'| B',B.bani(),B.st(),flush=True)
def incarca():
    for j,p in ((B,(-2935,-4640)),(A,(-2960,-4650))):
        if j is A: j.du(-3005)
        if abs(j.loc()[0]+3005)>1: j.du(-3005)
        if not j.marfa(): j.tasta('KP_Add')
        print(j.k,'marfa',j.marfa()); j.du(*p); time.sleep(1.5)
        if j is B: poza('0')
def livreaza(j):
    for b in j.marfa(): j.m.w(b[0]+0xc,struct.pack('<i',3))       # destinatia devine orasul de aici
def descarca(j): j.du(-3020); j.tasta('KP_Subtract'); time.sleep(1)
arata('start'); A.du(-2960,-4650); incarca(); time.sleep(2); arata('incarcati'); poza('1')
if SC in('duel','renunta'):
    B.tasta('k'); arata('B a apasat K'); poza('2'); A.tasta('k'); arata('A a acceptat'); poza('3')
if SC=='renunta':
    B.du(-3005); B.tasta('KP_Subtract'); arata('B a renuntat'); poza('4'); sys.exit()
livreaza(A); livreaza(B); time.sleep(2.5); arata('destinatie schimbata')
if SC=='duel':
    for j in (A,B): j.m.w(S['DT'],struct.pack('<i',4)); j.m.w(S['DU'],struct.pack('<i',3))   # duelul urmeaza noua destinatie
    time.sleep(1.5); arata('duel spre noua destinatie')
descarca(B); arata('B a livrat'); poza('4'); B.du(-2935,-4640); descarca(A); arata('A a livrat'); poza('5')
