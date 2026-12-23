.intel_syntax noprefix
.section .text.asm,"ax"
.globl hsig,hp5,hp6,href
hsig: pushad
 push ecx
 call sig_
 pop ecx
 popad
 sub esp,0xc
 push esi
 mov esi,ecx
 .byte 0xe9; .long 0x556186-.-4
hp5: cmp eax,ecx
 jne 1f
 push ebp
 call mine_
 pop ecx
 test eax,eax
 je 1f
 .byte 0xe9; .long 0x42bcff-.-4
1: .byte 0xe9; .long 0x42be2f-.-4
hp6: cmp edx,eax
 jne 1f
 push ebp
 call mine_
 pop ecx
 test eax,eax
 je 1f
 .byte 0xe9; .long 0x42be7e-.-4
1: .byte 0xe9; .long 0x42bf9a-.-4
href: cmp dword ptr [ebx],1
 jne 1f
 mov edx,[ebx+0x10]
 add [ebp+0x7d0],edx
 dec dword ptr [0x720704]
1: mov dword ptr [ebx],2
 .byte 0xe9; .long 0x5e496c-.-4
