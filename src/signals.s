.intel_syntax noprefix
.section .text.asm,"ax"
.globl hsig,hp5,hp6,href,hev,hmap,hgen,hpk,hdl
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
hev: pushad
 call evt_
 popad
 .byte 0xe9; .long 0x4e4e45-.-4
hmap: push eax
 call map_
 pop ecx
 test eax,eax
 jne 1f
 .byte 0xe9; .long 0x529dea-.-4
1: .byte 0xe9; .long 0x529c2f-.-4
hgen: cmp byte ptr [0x68c27c],0
 je 1f
 cmp byte ptr [0x66e62a],0
 jne 1f
 ret
1: push ebp
 mov ebp,esp
 and esp,-8
 .byte 0xe9; .long 0x42b486-.-4
hpk: add esp,0x1c
 mov eax,[esp+0x20]
 push eax
 push esi
 call slot_
 add esp,8
 mov eax,esi
 .byte 0xe9; .long 0x418cd7-.-4
hdl: call quota_
 push ebx
 mov ebx,[esp+0xc]
 .byte 0xe9; .long 0x4222c5-.-4
