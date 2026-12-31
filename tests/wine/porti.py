# porti.py : comenzile de la portile din SouthGate, in ambele jocuri
import sys,struct,math; sys.path.insert(0,'/home/claude/t/g')
from tab import *
if __name__=='__main__':
  for k,m in insts('v16.exe').items():
    t=m.d(m.d(0x68be20)+4*3); b,e=m.d(0x68be60),m.d(0x68be64); print(k,'noduri',(e-b)//4,'oras',[hex(m.d(t+4*i)) for i in range(26)])
    for i in range(278,286):
        p=m.d(b+4*i)
        try: print('  ',i,[round(x) for x in m.dbl(p+0x30,3)],m.r(m.d(p),20).split(b'\0')[0])
        except Exception as x: print(i,hex(p),x)
  ORAS=lambda m,i: m.r(m.d(m.d(m.d(0x68be20)+4*i)+0xc),16).split(b'\0')[0].decode()
  R={}
  for k,m in insts('v16.exe').items():
    for T in range(11):
        t=m.d(m.d(0x68be20)+4*T); a,z=m.d(t+0x1c),m.d(t+0x20)
        for q in range((z-a)//16):
            nod,fl,c,s=struct.unpack('<4I',m.r(a+16*q,16))
            for nm,o in (('camion',c),('masina',s)):
                if o: 
                    d=m.r(o,0x38); R.setdefault((T,q,nm),{})[k]=(struct.unpack('<6i',d[:24]),[round(x,3) for x in struct.unpack('<4d',d[24:56])])
                    if T==3 and nm=='camion': print(k,ORAS(m,T),'poarta',q+1,nod,hex(fl),d.hex(' ',4))
  same=sum(1 for v in R.values() if len(v)==2 and v['A'][0][:4]==v['B'][0][:4]); print('comenzi',len(R),'identice',same)
  for key in list(R)[:40]:
      if key[0]==3: print(key,R[key])
