# fuel.py : consumul la ambii, apoi rezervor aproape gol pe A
import sys,time,struct,subprocess,os; sys.path.insert(0,'/home/claude/t/g')
from tab import *
I=insts('v16.exe'); Q={k:m.d(m.d(m.d(0x6d0fd8)+0x268)+0x5460) for k,m in I.items()}
def st(t): print(t,{k:(I[k].d(Q[k]+0x2760),round(I[k].fl(Q[k]+0x3f14)[0],5),'motor',I[k].i(Q[k]+0x1b24),'poz',[round(x) for x in I[k].fl(I[k].d(I[k].d(0x6d0fd8)+0x268)+0x228,2)]) for k in I})
def key(d,*a): subprocess.run(['xdotool']+list(a),env=dict(os.environ,DISPLAY=d))
st('start')
for d in (':7',':8'): key(d,'keydown','Up')
for i in range(4): time.sleep(6); st('mers')
I['A'].w(Q['A']+0x3f14,struct.pack('<f',0.00005)); 
for i in range(4): time.sleep(5); st('A gol')
for d in (':7',':8'): key(d,'keyup','Up')
