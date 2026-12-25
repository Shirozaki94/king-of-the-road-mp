# bani, salvare si distanta pe fiecare PC
import sys,struct,os; sys.path.insert(0,'/home/claude/t/g')
from tab import *
for k,m in sorted(insts('v16.exe').items()):
    lv=m.d(m.d(0x6d0fd8)+0x268); n=m.d(lv+0x509c); f=f'{k}/mp_save.dat'; s=''
    if os.path.exists(f):
        r=open(f,'rb').read(); s=(struct.unpack_from('<d',r,4)[0],r[12:44].split(b'\0')[0].decode(),r[44:].split(b'\0')[0].decode())
    print(k,'bani',m.dbl(n+0x88)[0],'arcade',m.d(m.d(0x6cdbcc)+0x518),'salvat',s,'vechi' if os.path.exists(f'{k}/mp_save_vechi.dat') else '')
    print('   simulator in fizica',m.d(m.d(lv+0x5460)+0x2768),'selectie meniu',m.d(m.d(0x6cdbf4)+0x328))
