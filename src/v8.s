.intel_syntax noprefix
.section .text.asm,"ax"
.globl trl,low,panel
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
2: .byte 0xe8; .long 0x5686a0-.-4
 .byte 0xe9; .long 0x59779e-.-4
.balign 4
c8: .float 8.0
