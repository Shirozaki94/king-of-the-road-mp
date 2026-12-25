# dd.py A|B sec : cate apeluri DirectDraw pe cadru si de unde vin
import sys,re,subprocess,time,collections; sys.path.insert(0,'/home/claude/t/g')
from tab import *
m=insts('v16.exe')[sys.argv[1]]; T=sys.argv[2] if len(sys.argv)>2 else '5'
s=m.d(0x71f85c); vt=m.d(s); F={0x64:'Lock',0x14:'Blt',0x44:'GetDC',0x1c:'BltFast'}
g='set pagination off\nset confirm off\nhandle all nostop noprint pass\n'
for o,n in F.items(): g+=f'hbreak *{m.d(vt+o):#x}\ncommands\nsilent\nprintf "{n} %x %x\\n", *(int*)$esp, *(int*)($esp+4)\ncont\nend\n'
open('/tmp/dd.gdb','w').write(g+'cont\n'); a=m.i(0x77efbc)
o=subprocess.run(['timeout','-s','INT',T,'gdb','-q','-batch','-p',str(m.p),'-x','/tmp/dd.gdb'],capture_output=True,text=True,errors='ignore').stdout
n=max(1,m.i(0x77efbc)-a); c=collections.Counter(tuple(l.split()) for l in o.split('\n') if l.split()[:1] and l.split()[0] in F.values())
print(sys.argv[1],'cadre',n,'spate',hex(s),'fata',hex(m.d(0x71f858)))
for k,v in c.most_common(12): print('  ',k,round(v/n,2),'pe cadru')
