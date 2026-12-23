import sys,time,subprocess,os; sys.path.insert(0,'/home/claude/t/g')
from tab import *
I=insts('v15.exe')
for k,o,dsp in (('A','B',':7'),('B','A',':8')):
    m=I[k]; lv=m.d(m.d(0x6d0fd8)+0x268); nr=m.i(lv+0x4b4); q=I[o]; v=[e[7] for n,(p,e) in tab(q).items() if e[0]==1 and e[7] and q.i(e[7]+0x4b4)==nr]
    env=dict(os.environ,DISPLAY=dsp); print(k,'camion',nr,'copie pe',o,[hex(x) for x in v],'dist-sync',[[round(a-b,1) for a,b in zip(q.fl(x+0x228,2),m.fl(lv+0x228,2))] for x in v])
    subprocess.run(['xdotool','keydown','h'],env=env); s=set(); t=time.time()
    while time.time()-t<2:
        if v: s.add(q.i(v[0]+0x51bc))
        time.sleep(.02)
    subprocess.run(['xdotool','keyup','h'],env=env); time.sleep(1); print('  claxon vazut',sorted(s)[-3:],'dupa',v and q.i(v[0]+0x51bc))
