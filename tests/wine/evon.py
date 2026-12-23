import sys,subprocess; sys.path.insert(0,'/home/claude/t/g')
from tab import *
m=insts(sys.argv[1])['A']; ev=m.d(m.d(0x68bb78)+4*int(sys.argv[2]))
open('evon.gdb','w').write(f'set pagination off\nset confirm off\nhandle all nostop noprint pass\nhbreak *0x42c470\ncont\ncall ((void(*)(int))0x42b250)({ev})\ndelete\ndetach\nquit\n')
subprocess.run(['timeout','40','gdb','-q','-batch','-p',str(m.p),'-x','evon.gdb'],capture_output=True)
