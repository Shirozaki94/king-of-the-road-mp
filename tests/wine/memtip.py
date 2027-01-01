# memtip.py sec : cat creste memoria jocului (heap-ul Win32) si cat cea a bibliotecilor Linux (arene glibc), separat
import sys,re,time; from tab import *
def f(m):
    g=o=n=0; G=set()
    for bl in re.split(r'\n(?=[0-9a-f]+-[0-9a-f]+ )',open(f'/proc/{m.p}/smaps').read()):
        h=bl.split('\n')[0]; a=int(h.split('-')[0],16); rss=int(re.search(r'Rss:\s+(\d+)',bl)[1]); ar=False
        if a<2**32 and not a&0xfffff and ' rw' in h:
            try: w=struct.unpack('<5I',m.r(a,20)); ar=w[4]==0x1000 and w[2]<=0x100000 and w[0]>0xe0000000
            except Exception: pass
        if ar: g+=rss; n+=1
        elif 'heap' in h or '.so' in h: G.add(h)
        else: o+=rss
    return g>>10,n,o>>10
I=insts('v16.exe'); t0=time.time()
while time.time()-t0<float(sys.argv[1]):
    print(round(time.time()-t0),' | '.join('%s arene Linux %d MB (%d), restul %d MB'%((k,)+f(m)) for k,m in sorted(I.items())),flush=True); time.sleep(30)
