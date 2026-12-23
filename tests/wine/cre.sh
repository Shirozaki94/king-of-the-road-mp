# cre.sh sec : cate copii se creeaza / se sterg (0x57c740, 0x5733e0)
for n in A B; do p=$(python3 -c "
import sys; sys.path.insert(0,'/home/claude/t/g')
from tab import *
print(insts('v16.exe')['$n'].p)"); printf 'set pagination off\nset confirm off\nhandle all nostop noprint pass\nhbreak *0x57c740\ncommands\nsilent\nprintf "C\\n"\ncont\nend\nhbreak *0x5733e0\ncommands\nsilent\nprintf "D\\n"\ncont\nend\ncont\n' > /tmp/cre$n.gdb; (timeout -s INT $1 gdb -q -batch -p $p -x /tmp/cre$n.gdb > /tmp/cre$n.txt 2>&1 &); done; sleep $(($1+2)); for n in A B; do echo $n create $(grep -c '^C' /tmp/cre$n.txt) sterse $(grep -c '^D' /tmp/cre$n.txt); done
