# tine "viteza jucatorului" la V km/h in amandoua jocurile (scoate scrierile de la 0x4244F3/0x4244F9): fixvit.py V
import sys,struct; sys.path.insert(0,'/home/claude/t/g')
from tab import *
import os
V=float(sys.argv[1])/3.6
def pid(k):
    for p in os.listdir('/proc'):
        if p.isdigit():
            try: c=open(f'/proc/{p}/cmdline','rb').read()
            except OSError: continue
            if (f'Z:\\home\\claude\\t\\g\\{k}\\v16.exe').encode() in c: yield int(p)
for k in 'AB':
    for p in pid(k):
        try:
            f=open(f'/proc/{p}/mem','r+b',0); f.seek(0x4244f3); b=f.read(12)
        except OSError: continue
        if b[:2] not in (b'\x89\x0d',b'\x90\x90'): continue
        f.seek(0x4244f3); f.write(b'\x90'*12); f.seek(0x66b6a0); f.write(struct.pack('<d',V)); f.seek(0x66b6a0); print(k,p,'viteza jucatorului',struct.unpack('<d',f.read(8))[0]*3.6)
