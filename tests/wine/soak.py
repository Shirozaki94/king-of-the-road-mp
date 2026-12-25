from drive import *
from sc_util import *
import random
random.seed(int(sys.argv[2])); T=float(sys.argv[1]); C={k:Car(k) for k in 'AB'}
t0=time.time(); last=0; mv={k:[] for k in 'AB'}
def lastS(n):
    l=[x for x in open(n+'/dp.log').read().strip().split('\n')[-60:] if ' S ' in x][-6:]
    return [int(x.split()[3]) for x in l]
sys.path.insert(0,"/home/claude/t/g")
from tab import insts
MM=insts("v16.exe"); LF={}; LT={}
while time.time()-t0<T:
    for k,c in C.items():
        try: c.set({random.choice(['Up','Up','Up','Up','Down'])}|set(random.choice([[],['Left'],['Right']])))
        except Exception as e: print('dead',k,e); sys.exit(1)
    if random.random()<.25:
        k=random.choice('AB'); q=random.choice(['F1','F2','F3','Tab','Escape','v','p','m','t','KP_Add','a','x','F2','F2','h','l'])
        C[k].set(set()); key(k,q,.2); 
        if q in('F1','F2','F3','Escape','Tab'): time.sleep(random.random()*3); key(k,q,.2)
        if q=='Tab': key(k,q,.2)
    time.sleep(random.random()*2)
    for k,m in MM.items():
        n=m.i(0x77efbc)
        if n!=LF.get(k): LF[k]=n; LT[k]=time.time()
        elif time.time()-LT[k]>6: print('STALL',k,time.time()-t0); sys.exit(2)
    if time.time()-last>30: last=time.time(); print(int(last-t0),fr(),[tuple(round(x) for x in c.pos()[:2]) for c in C.values()],flush=True)
for c in C.values(): c.set(set())
print('ok')
