.intel_syntax noprefix
.section .text.asm,"ax"
.globl trl,low,panel,execs,bg,pausek,movie,f1
trl: cmp dword ptr [ecx+0x514],1
 jg 1f
 cmp dword ptr [ebp+0xc],2
 je 1f
 .byte 0xe9; .long 0x572683-.-4
1: .byte 0xe9; .long 0x572527-.-4
low: fld dword ptr [esp+0x2d4]
 fsub dword ptr [c8]
 fstp dword ptr [esp+0x2d4]
 mov edx,[esp+0x2d8]
 ret
panel: cmp [eax+0x524],edi
 jne 2f
 .byte 0xe9; .long 0x597758-.-4
2: call f3_
 .byte 0xe9; .long 0x59779e-.-4
execs: push esi
 call exec_
 pop ecx
 mov edi,eax
 ret
bg: mov eax,[esp+0x10]
 test eax,eax
 je 1f
 cmp eax,[0x6cd454]
 jne 1f
 cmp dword ptr [0x77eaf0],0
 je 1f
 ret
1: sub esp,0x10
 mov eax,[esp+0x20]
 .byte 0xe9; .long 0x5b7d77-.-4
pausek: cmp ax,0x13
 jne 1f
 cmp byte ptr [0x68c27c],0
 jne 1f
 .byte 0xe9; .long 0x5e1a92-.-4
1: .byte 0xe9; .long 0x5e1ad7-.-4
movie: xor eax,eax
 cmp byte ptr [0x68c27c],al
 jne 1f
 mov eax,[0x6cdbe8]
 .byte 0xe9; .long 0x5271c5-.-4
1: ret
f1: cmp byte ptr [0x68c27c],0
 jne 1f
 .byte 0xe9; .long 0x50b860-.-4
1: ret
.balign 4
c8: .float 8.0
