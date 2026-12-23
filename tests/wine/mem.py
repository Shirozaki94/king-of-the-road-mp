import re,struct,sys
def pid(name):
    import subprocess
    return int(subprocess.check_output(['pgrep','-x',name]).split()[0])
class M:
    def __init__(s,p):
        s.p=p; s.f=open(f'/proc/{p}/mem','r+b',0)
    def r(s,a,n): s.f.seek(a); return s.f.read(n)
    def w(s,a,b): s.f.seek(a); s.f.write(b)
    def d(s,a): return struct.unpack('<I',s.r(a,4))[0]
    def i(s,a): return struct.unpack('<i',s.r(a,4))[0]
    def fl(s,a,n=1): return struct.unpack('<%df'%n,s.r(a,4*n))
    def dbl(s,a,n=1): return struct.unpack('<%dd'%n,s.r(a,8*n))
    def maps(s):
        for l in open(f'/proc/{s.p}/maps'):
            q=l.split(); a,b=[int(x,16) for x in q[0].split('-')]
            if q[1].startswith('rw') and b<0x100000000: yield a,b,q
