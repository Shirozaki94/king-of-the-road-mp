# angajat742.py : la client (B), pentru o clipa, soferii de angajat par sa aiba marfa, se elibereaza un loc si se cheama completarea.
# fara reparatie: B se inchide cu "Internal error 742"; cu reparatie: merge mai departe (ceasul jocului inainteaza), iar fara marfa angajarea se face
import time,os,sys; from soferi import *
def ev(m,nume):
    h=m.d(0x68a8fc); n=m.d(h)
    while n!=h:
        e=m.d(n+8)
        if m.r(m.d(e+0x20),len(nume)+1)==nume+b'\0': return e+0x10
        n=m.d(n)
def viu(m):
    try: a=m.dbl(0x689780)[0]; time.sleep(2); return m.dbl(0x689780)[0]>a and not os.path.exists('B/crash.log')
    except Exception: return False
def cand(m):
    h=m.d(0x68a8f0); n=m.d(h); S=[]
    while n!=h:
        p=n+8
        for o in (0x1fc,0x200):
            w=m.d(p+o)
            if m.d(p+0x54)==2 and w and m.i(w+4)!=-1 and not m.r(p+0x59,1)[0]&1 and m.d(w+0x1c)==m.d(w+0x20): S.append((w+0x1c,m.r(w+0x1c,8)))
        n=m.d(n)
    return S
m=insts('v16.exe')['B']; print('inainte',sof(m),'angajati',m.d(0x68c0ac),'viu',viu(m))
S=cand(m); e=ev(m,b'updateGhosts')
for a,v in S: m.w(a,struct.pack('<2I',0x7D2000,0x7D2000+0x90))
m.w(0x68c0ac,struct.pack('<I',9)); m.w(e,struct.pack('<d',0.0)); time.sleep(3)
try:
    for a,v in S: m.w(a,v)
except Exception: pass
if not viu(m): print('CU MARFA: B s-a inchis'); sys.exit()
print('CU MARFA: B merge, angajati',m.d(0x68c0ac),'(9 = nu a luat pe nimeni)')
m.w(ev(m,b'updateGhosts'),struct.pack('<d',0.0)); time.sleep(1); print('FARA MARFA: viu',viu(m),'angajati',m.d(0x68c0ac))
