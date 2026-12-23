.globl hook_err, hook_pos
.set g_sprintf,0x61c369
.set g_fopen,0x61c356
.set g_fputs,0x61c2d7
.set g_fclose,0x61c25a
.globl g_sprintf,g_fopen,g_fputs,g_fclose
hook_err:            # intrarea lui 0x401010
 pushal
 leal 32(%esp),%eax
 pushl %eax
 call trace
 popl %eax
 popal
 movl 0x20(%esp),%eax
 movl 0x1c(%esp),%ecx
 jmp 0x401018
hook_pos:            # 0x437696: PlayerId invalid in getPositionId
 leal 0x24(%esp),%eax
 pushl %eax
 call trace
 pushl %eax
 pushl %esp
 call 0x477c00
 popl %eax
 popl %esi
 popl %eax
 cmpl 0x68a8f0,%esi
 jne 1f
 pushl $0x66c4e4
 jmp 0x43769b
1: jmp 0x4376cf
