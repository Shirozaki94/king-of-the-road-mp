import sys,time,subprocess; sys.path.insert(0,'.')
from tab import *
from vedere import ved
V=0x007c4000; I=insts('v16.exe')
def pune(x):
    for m in I.values(): m.w(V,struct.pack('<f',x))
for i in range(int(sys.argv[1])):
    for k,x in (('vechi',1.0),('nou',6.0)):
        pune(x); time.sleep(.7); subprocess.run(['./shot.sh']); subprocess.run(['convert','b.png','-crop','800x600+0+0','+repage',f'/tmp/c_{i}_{k}.png'])
    m=I['B']; lv=m.d(0x6952a0); print(i,[round(x) for x in m.fl(lv+0x228,2)],flush=True); time.sleep(float(sys.argv[2]))
pune(0)
