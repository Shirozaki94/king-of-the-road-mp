import hashlib,json,struct
from keystone import *
from unicorn import *
from unicorn.x86_const import *
O=open("/mnt/user-data/uploads/Hard Truck 2/king.exe",'rb').read(); O0=O; QOL=open('t/v17.bin','rb').read(); O=O+bytes((len(QOL)+0xFFF)&~0xFFF); d=bytearray(O)  # v17: o sectiune noua, la sfarsitul fisierului
S17={}
import subprocess; S17.update({l.split()[2]:int(l.split()[0],16) for l in subprocess.check_output(['nm','t/v17.elf'],text=True).splitlines()})
ks=Ks(KS_ARCH_X86,KS_MODE_32); A=lambda s,a: bytes(ks.asm(s,a)[0])
cave=0x649e7c; blob=struct.pack('<f',15.0)
s1=cave+len(blob)
blob+=A(f"call 0x46e040; push eax; call {S17['loc_']}; pop eax; mov dword ptr [esp+8], eax; imul eax, eax, 1000000; add dword ptr [0x68c0b8], eax; jmp 0x415840",s1)
s2=cave+len(blob)
blob+=A("cmp byte ptr [0x68c27c], 0",s2)
c=cave+len(blob); blob+=A(f"jne {c+2+10+0}",c) if False else b''
# if multiplayer: ret
c=cave+len(blob); blob+=b'\x74\x01\xc3'          # je +1 ; ret
c=cave+len(blob); blob+=A("push ebx; mov ebx, dword ptr [esp+0xc]; jmp 0x4222c5",c)
s3=cave+len(blob)
blob+=A("mov ecx, dword ptr [esp+4]; or dword ptr [ecx+0x58], 0x40; mov dword ptr [ecx+0x5c], 0x100; jmp 0x46db70",s3)
diag=open('t/diag.bin','rb').read(); HE,HP=0x649ee0,0x649efa
assert cave+len(blob)<=0x649ee0 and 0x649ee0+len(diag)<=0x64a000

Z1,Z2=0x46d8de,0x46d9df   # cod original nefolosit dupa salturile de la 0x46D8D9 si 0x46D9DA
z1=A('cmp dword ptr [esi+0x5460],0; je 0x597ab7; mov eax,[esi]; mov ecx,esi; jmp 0x597a3f',Z1)
z2=A('mov eax,[eax+0x5460]; test eax,eax; je 0x4d8121; jmp 0x4d8106',Z2)
z3a=Z2+len(z2)
z3=A(f'mov esi,[eax+0x5460]; test esi,esi; je {Z2+8}; jmp 0x4d8241',z3a)
Z=[(0x597a3b,A(f'jmp {Z1}',0x597a3b)),(0x4d8100,b'\xe9'+A(f'jmp {Z2}',0x4d8100)[1:]+b'\x90'),(0x4d823b,A(f'jmp {z3a}',0x4d823b)+b'\x90')]
assert Z1+len(z1)<=0x46d903, hex(Z1+len(z1))
assert z3a+len(z3)<=0x46da04, hex(z3a+len(z3))
print('z3 end',hex(z3a+len(z3)))

# --- v6: numere de masini separate pe statii
AL=0x5685e0
al_src='''
push ebx; push esi; push edi
mov esi, dword ptr [esp+0x10]
mov eax, dword ptr [esi]
cdq
mov ecx, 1000
idiv ecx
sub dword ptr [esi], edx
mov ebx, edx
xor edi, edi
cmp byte ptr [0x68c27c], 0
je again
and ebx, -4
mov eax, dword ptr [0x68c280]
and eax, 3
or ebx, eax
again:
cmp ebx, 496
jb inrange
sub ebx, 496
inrange:
mov eax, dword ptr [esi]
add eax, ebx
push eax
mov ecx, dword ptr [0x695c00]
add ecx, 0x2c0
call 0x5e4980
test eax, eax
je done
push 1
pop eax
cmp byte ptr [0x68c27c], 0
je step
cmp edi, 123
jge step
mov al, 4
step:
add ebx, eax
inc edi
cmp edi, 600
jl again
push 0
push 0x67a728
call 0x5d2520
add esp, 8
done:
add dword ptr [esi], ebx
pop edi; pop esi; pop ebx
ret
'''
al=A(al_src,AL); print('alocator',len(al),'din 144')
assert len(al)<=0x90
AL=(AL,al)
G1=0x649fde
g1=A('test byte ptr [edi],1; jne 0x4cfb2f; mov eax,[ebx+0x509c]; cmp dword ptr [eax+0x58],0x12345678; jne 0x4cfb2f; jmp 0x4cf88a',G1); assert G1+len(g1)<=0x64a000,len(g1)
G2=0x4d0e98
g2=A('mov edx,[esi+0x508c]; cmp word ptr [edx+0x58],0x5678; jne 0x4d0f0a; lea ecx,[esp+4]; push ecx; push edx; call 0x43fd20',G2); assert len(g2)==25,len(g2)
assert O[0xd0e98:0xd0e9c].hex()=='8d4c2404' and O[0xd0eac]==0xe8 and O[0xcf881:0xcf88a].hex()=='f607010f85a5020000',O[0xcf881:0xcf88a].hex()
assert not any(O[0x249fde:0x24a000])

# --- v7/v8: semiremorci, marfa comuna, bani
import subprocess
SY={l.split()[2]:int(l.split()[0],16) for l in subprocess.check_output(['nm','t/v9.elf'],text=True).splitlines()}
BA=int([l for l in subprocess.check_output(['objdump','-h','t/v9.elf'],text=True).splitlines() if ' .b ' in l][0].split()[3],16); assert 0x4e9677<=BA<0x4e9680
va=open('t/v9a.bin','rb').read(); vb=open('t/v9b.bin','rb').read()
assert SY['trl']==0x4e4d40 and 0x4e4d40+len(va)<=0x4e4e9a and BA+len(vb)<=0x4e9b0e
def was(o,h): assert O[o:o+len(h)//2].hex()==h,(hex(o),O[o:o+len(h)//2].hex())
was(0x17251a,'83b914050000010f8e5c010000'); was(0xd877c,'8b9424d40200006a00'); was(0x197750,'39b8240500007546'); was(0x34ac6,'e86589feff'); was(0x145c5e,'e8bdf9ffff'); was(0x1c3e9f,'e8dce9ffff'); was(0x16fe96,'754f')
was(0x173b15,'dd46f8dc1edfe0f6c4407429837c2428017522'); was(0x173b53,'8b44241085c00f8576ffffff'); was(0x1e17c7,'8b16ff92ac000000'); was(0x1e1820,'8bbef0000000'); was(0x1b7d70,'83ec108b442420'); was(0x1e1a8c,'663d13007545'); was(0x1271c0,'a1e8db6c00'); was(0x1977e6,'e87540f7ff'); was(0x10b850,'8b0d54d46c0033c085c90f95c0c39090'); was(0x1976b1,'740e'); was(0x1976e0,'7405'); was(0x175082,'753e')
EN=0x5c2700
en=A("""push esi; push edi; mov edi, ecx; push 0x20; call 0x631d33; mov esi, eax; xor eax, eax; add esp, 4; cmp esi, eax; je fin
mov ecx, dword ptr [esp+0x10]; mov edx, dword ptr [esp+0x14]; mov dword ptr [esi+4], eax; mov dword ptr [esi+8], eax; mov dword ptr [esi+0x18], eax
mov eax, dword ptr [esp+0xc]; mov dword ptr [esi+0x10], ecx; push esi; mov ecx, edi; mov dword ptr [esi], 0x650938; mov dword ptr [esi+0xc], eax; mov dword ptr [esi+0x14], edx; call 0x5c2810
fin: mov eax, esi; pop edi; pop esi; ret 0xc""",EN); assert len(en)<=0x4d,len(en)
def pad(b,n): assert len(b)<=n; return b+b'\x90'*(n-len(b))
# --- v10: perechi de ciocnire. Copia unui obiect de pe alta statie se ciocneste doar cu camionul tau si doar daca e camion/masina (clasa 100)
PR=0x4e9900; assert BA+len(vb)<=PR
pr=A('''cmp esi, edi; je skip; cmp esi, dword ptr [edi+0x2528]; je skip
cmp byte ptr [0x68c27c], 0; je keep
mov eax, dword ptr [esi+0x174]; add eax, dword ptr [edi+0x174]; je keep
cmp eax, 2; je skip
mov eax, dword ptr [esi+0x4a4]; sub eax, 2000000; cmp eax, 5000; jae skip
mov eax, dword ptr [edi+0x4a4]; sub eax, 2000000; cmp eax, 5000; jae skip
keep: jmp 0x590c37
skip: jmp 0x590d40''',PR); assert PR+len(pr)<=0x4e9b0e
was(0x190c23,'3bf70f84150100003bb7282500000f8409010000')
# --- v11: camioane fara remorca in meniul de multiplayer (11 capete tractor + 9 camioane)
def dw(a): return struct.unpack_from('<I',O,a-0x400000)[0]
TT=0x4e9970; NT=20
t_type=b''.join(struct.pack('<I',dw(0x674a58+4*i)) for i in range(11))+b''.join(struct.pack('<I',dw(0x674b50+4*i)) for i in range(9))
t_tech=b''.join(struct.pack('<I',dw(0x674a84+4*i)) for i in range(11))+b''.join(struct.pack('<I',dw(0x674ae4+4*i)) for i in range(9))
t_map=bytes(range(11))+bytes([6,11,7,1,8,4,12,3,5]); LB=b'CAMION\0'
RD=0x66a200; MA=RD+160; LA=MA+len(t_map); DC=RD+192; MK=0x77efc0
rd=t_type+t_tech+t_map+LB; rd=rd.ljust(192,b'\0')+struct.pack('<f',350.0**2); assert not any(O[RD-0x400000:RD-0x400000+len(rd)])
CT=TT
ct=A(f'''pushad; xor edi, edi
lp: mov eax, dword ptr [0x674ae8]; cmp edi, 4; jb nm; mov eax, dword ptr [0x674ad8]
nm: mov ecx, edi; and ecx, 3; push ecx; push eax; push 0x676354; push {MK+0x20}; call 0x61c369
push {MK+0x20}; call 0x5eea00; add esp, 0x14; mov dword ptr [edi*4+{MK}], eax; inc edi; cmp edi, 8; jb lp
popad; mov ecx, dword ptr [esp+0x30]; xor eax, eax; ret''',CT)
DR=CT+len(ct)
dr=A(f'''mov ecx, dword ptr [esi+0x2e8]; mov edx, dword ptr [esi+0x2ec]; movzx eax, byte ptr [ecx+{MA}]
cmp eax, 11; jae alt; lea eax, [edx+eax*4]; mov ecx, dword ptr [esi+eax*4+0x134]; jmp go
alt: lea eax, [edx+eax*4-44]; mov ecx, dword ptr [eax*4+{MK}]
go: push -1; push ecx; push 0x86; push 0x168; push dword ptr [esi-0x34]; call 0x5b8030; add esp, 0x14
cmp dword ptr [esi+0x2e8], 11; jb fin
push 0; push 6; push {LA}; push dword ptr [0x6cdc84]; push 0x112; push 0x1a0; push dword ptr [esi-0x34]; call 0x5e97a0; add esp, 0x1c
fin: pop esi; ret 4''',DR)
SR=DR+len(dr)
sr=A('cmp dword ptr [esp+0x10], 0; je e; dec dword ptr [esp+0x18]; jg 0x573ad5; e: jmp 0x573b5f',SR)
LR=(0x4e4d40+len(va)+15)&~15
lr=A('''mov eax, dword ptr [esp+0x1c]; cmp byte ptr [0x68c27c], 0; je out
L: cmp eax, dword ptr [ebp+0x14]; jle out; mov ecx, eax
F: dec ecx; js out; mov edx, dword ptr [esp+ecx*4+0xe0]; cmp dword ptr [edx+0x5c], 1; je F
dec eax
S: cmp ecx, eax; jge L; mov edx, dword ptr [esp+ecx*4+0xe4]; mov dword ptr [esp+ecx*4+0xe0], edx; inc ecx; jmp S
out: mov dword ptr [esp+0x1c], eax; xor esi, esi; jmp 0x573b65''',LR); assert LR+len(lr)<=0x4e4e9a
was(0x173b5f,'8b44241c33f6')
TS=SR+len(sr)
ts=A(f'''mov al, byte ptr [0x68c098]; test al, al; jne no0
cmp dword ptr [0x68c280], 0; je yes0
mov esi, dword ptr [0x68a8f0]; mov edx, esi
L: mov edx, dword ptr [edx]; cmp edx, esi; je yes0
cmp dword ptr [edx+0x5c], 1; jne L
mov eax, dword ptr [edx+0x2d0]; xor ecx, ecx; mov ebp, dword ptr [0x68c268]
I: cmp ecx, dword ptr [0x68c280]; jae L
inc ecx; add ebp, 12; cmp dword ptr [ebp-4], eax; jne I
fld qword ptr [edx+0x138]; fsub qword ptr [ebx+0x130]; fmul st(0), st(0); fld qword ptr [edx+0x140]; fsub qword ptr [ebx+0x138]; fmul st(0), st(0); faddp st(1), st(0)
fcomp dword ptr [{DC}]; fnstsw ax; test ah, 1; je L
no0: jmp 0x421773
yes0: jmp 0x4213bc''',TS)
was(0x6db9d,'837e54017510')
# raspunsuri la ciocniri: cel mult 8 pe cadru
CN=0x77efb8; LM=TS+len(ts)
lm=A(f'''inc dword ptr [{CN}]; cmp dword ptr [{CN}], 8; ja 0x58568f; jmp 0x58559a''',LM)
RS=LM+len(lm); rs=A(f"inc dword ptr [0x77efbc]; mov dword ptr [{CN}], 0; jmp {SY['pre_']}",RS)
was(0x1854ae,'0f85e6000000')
was(0x213af,'a098c0680084c00f85b7030000')
tr=ct+dr+sr+ts+lm+rs; print('liber',0x4e9b0e-TT-len(tr)); assert PR+len(pr)<=TT and TT+len(tr)<=0x4e9b0e,(hex(TT+len(tr)))
was(0x11a1ea,'8b4c242c33c0'); was(0x11a29d,'8b8ee80200008b96ec020000'); was(0x11a42a,'83c00b'); was(0x11a440,'b90b000000'); was(0x119bf2,'8b0495584a6700'); was(0x119c3f,'8b048d844a6700'); was(0x119c94,'8b0c85844a6700')
# --- v13: girofaruri, sirena, claxon; posturile de politie si mafie impartite intre calculatoare (t/v15.c)
S13={l.split()[2]:int(l.split()[0],16) for l in subprocess.check_output(['nm','t/v15.elf'],text=True).splitlines()}
vc=open('t/v15.bin','rb').read(); vr=open('t/v15r.bin','rb').read(); assert S13['hsig']==0x427ab4 and len(vc)<=0x427fbc-0x427ab4 and not any(O[0x26a2d0:0x26a2d0+len(vr)]) and RD+len(rd)<=0x66a2d0
was(0x27ab0,'558bec83e4f8'); was(0x1e4966,'c70302000000'); was(0x156180,'83ec0c568bf1'); was(0x2bcf7,'3bc10f8530010000'); was(0x2be76,'3bd00f851c010000')
FL=bytes.fromhex('8bd6c1ea02f6c201'); was(0x5f114,FL.hex()); was(0x5f724,FL.hex()); was(0x5f11e,'f7c600000800'); was(0x5f72e,'f7c600000800')
# --- v15
was(0x29c06,'') if 0 else None
was(0x18cd2,'83c41c8bc6'); was(0x1978b0,'7513'); was(0x16f308,'0f8587030000'); was(0x129c06,'8b0dccdb6c00'); was(0x2b480,'558bec83e4f8')
fl=A('''mov ecx, dword ptr [esp+4]; mov edx, dword ptr [ecx+0x1fc]; test edx, edx; je f; cmp byte ptr [ecx+0x1e8], 0; jne f; cmp dword ptr [ecx+0x54], 2; jne f; test byte ptr [ecx+0x59], 1; jne f
mov eax, dword ptr [ecx+0x5c]; cmp eax, 5; je f; shr eax, 1; cmp eax, 0x80; je f
mov eax, dword ptr [edx+4]; mov ecx, dword ptr [0x68bf38]; mov eax, dword ptr [ecx+eax*4]; cmp dword ptr [eax+0x20], 3; je f; mov al, 1; ret
f: xor eax, eax; ret''',0x425ca0); print('filtru',len(fl)); assert len(fl)<=0x60
def rem(a,off,ins,back):  # sare peste jucatorii condusi de alt calculator
    return A(f'mov eax, dword ptr [esp+4]; {off}; jne go; ret; go: {ins}; jmp {back}',a)
R1=0x6268fe
S17.update({l.split()[2]:int(l.split()[0],16) for l in subprocess.check_output(['nm','t/v17.elf'],text=True).splitlines()})
S16={l.split()[2]:int(l.split()[0],16) for l in subprocess.check_output(['nm','t/v16.elf'],text=True).splitlines()}; v16=open('t/v16.bin','rb').read()
r1=A(f'mov eax, dword ptr [esp+4]; cmp dword ptr [eax+0x70], -1; jne go; ret; go: sub esp, 0x20; mov ecx, dword ptr [0x68bbf8]; jmp 0x422309',R1); R2=R1+len(r1)
r2=A(f'mov eax, dword ptr [esp+4]; test byte ptr [eax+0x61], 1; je go; ret; go: push esi; push edi; push 8; push 0x66b830; jmp 0x419bd9',R2); R3=R2+len(r2)
r3=A(f'mov eax, dword ptr [esp+4]; test byte ptr [eax+0x61], 1; je go; ret; go: jmp 0x446c50',R3)
R4=R3+len(r3)  # clientul: completeaza soferii de angajat, dintre soferii lui
r4=A(f"pushad; cmp byte ptr [0x68c27c], 0; je o; cmp byte ptr [0x66e62a], 0; jne o; cmp dword ptr [0x68c0ac], 10; jge o; call 0x423bc0; o: popad; jmp {S13['hev']}",R4); R5=R4+len(r4)
r5=A(f'mov eax, dword ptr [esp+4]; test byte ptr [eax+0x59], 1; je go; xor eax, eax; ret; go: jmp 0x4190a0',R5)
R6=R5+len(r5)  # camion nou in timpul jocului: motorul porneste (in MP astepta semaforul de start)
r6=A('push dword ptr [esp+4]; call 0x5313f0; mov eax, dword ptr [esp+4]; mov eax, dword ptr [eax+0x5460]; test eax, eax; je e; mov byte ptr [eax+0x2700], 2; e: ret 4',R6)
R7=R6+len(r6); RV=0x77eff8  # camionul jucatorului: marcat de proprietar; celalalt PC ii tine pozitia la zi (era inghetata la start)
r7=A(f'''pushad; cmp byte ptr [0x68c27c], 0; je o; lea ebx, [ecx-0x10]; cmp dword ptr [ecx+0x174], 0; jne r
mov eax, dword ptr [0x6d0fd8]; cmp ebx, dword ptr [eax+0x268]; jne o; push ebx; call {S17['tick_']}; pop eax
mov eax, dword ptr [0x77efbc]; and eax, 7; cmp eax, 3; jne n; push ebx; call {S16['ann_']}; pop eax
n: mov eax, dword ptr [0x77efbc]; and eax, 63; cmp eax, 13; jne g; push ebx; call {S16['give_']}; pop eax
g: mov eax, dword ptr [0x77efbc]; and eax, 15; cmp eax, 7; jne o; cmp dword ptr [0x77eff0], 0; jne o
push 2000; push ebx; call {S13['snd_']}; pop eax; pop eax; jmp o
r: cmp dword ptr [ebx+0x51bc], 2000; jne o; mov dword ptr [ebx+0x51bc], 0
mov eax, dword ptr [ebx+0x4b4]; cdq; mov ecx, 10; idiv ecx; sub eax, 100000; mov dword ptr [{RV}], eax
mov esi, dword ptr [0x68a8f0]; mov edi, esi
L: mov edi, dword ptr [edi]; cmp edi, esi; je o; cmp dword ptr [edi+0x5c], 1; jne L; test byte ptr [edi+0x61], 1; je L
fld dword ptr [ebx+0x228]; fstp qword ptr [edi+0x138]; fld dword ptr [ebx+0x22c]; fstp qword ptr [edi+0x140]; fld dword ptr [ebx+0x230]; fstp qword ptr [edi+0x148]; jmp L
o: popad; jmp {S13['hsig']}''',R7); R8=R7+len(r7)
r8=A(f'cmp dword ptr [esp+4], -1; jne e; cmp byte ptr [0x68c27c], 0; je e; cmp dword ptr [edx+0x5c], 1; jne e; mov eax, dword ptr [{RV}]; mov dword ptr [esp+4], eax; e: jmp 0x5e4980',R8)
R9=R8+len(r8)  # masina reanuntata exista deja aici: nimic de facut
r9=A(f"cmp esi, 0x384; jne c; push ebp; call {S17['msg_']}; pop ecx; test eax, eax; jne 0x5c50c0; c: cmp esi, 0x384; jmp 0x5c50d8",R9); was(0x1c50d2,'81fe84030000')
RR=r1+r2+r3+r4+r5+r6+r7+r8+r9; print('RR pana la',hex(R1+len(RR))); assert not any(O[0x26a300:0x26a300+len(v16)]) and 0x26a300+len(v16)<=0x26b000; print('liber R',0x626c04-R1-len(RR)); was(0x129cc8,A('call 0x5e4980',0x529cc8).hex()); was(0x16f5d7,A('call 0x5313f0',0x56f5d7).hex()); was(0x126f32,A('call 0x5313f0',0x526f32).hex()); assert R1+len(RR)<=0x626c04; was(0x6dec1,A('call 0x6027f0',0x46dec1).hex()); was(0x202da,'8b0883c0048b7960'); was(0x24e0d,'c744241400000000c744241800000000'); was(0x5e0c2,'e8d9affbff'); was(0x22300,'83ec208b0df8bb6800'); was(0x19bd0,'56576a086830b86600'); was(0x21e4b,'e8004e0200'); was(0x2268fe,'505351')
# --- v14: masina din trafic care sta pe loc peste 30 s (pe o raza de 8 m) e stearsa; jocul creeaza alta in alta parte
PE=0x120; SO=0x218+200; was(PE+6,'0500'); was(PE+0x50,'00c03b00'); was(SO,'00'*80); was(0x174dfe,A('call 0x4d2a90',0x574dfe).hex()); was(0x1ea940,'8b44240453'); was(0x16c550,'a1005c6900'); was(0x1b62b2,'a16cf87100'); was(0x1d3b40,'a14cf87100'); was(0x0cf35e,'7508'); was(0x200c5c,'ff1504a56400'); was(0x201382,'ff1504a56400'); was(0x118f7d,'e0a56400'); was(0x1c33a8,'e0a56400'); was(0x1975bb,'7559'); was(0x121f64,'7549'); was(0x0d7f24,'0f8599000000'); was(0x0d7f6f,'7552'); was(0x12937d,'e8bec40800'); was(0x12a1ba,'8b842428020000'); was(0x1e97e0,'81ecc4000000'); was(0x1d7910,'a16cf87100'); was(0x1e8806,'a16cf87100'); was(0x1dcb03,'8b8648010000'); was(0x1282a3,A('call 0x5271c0',0x5282a3).hex()); was(0x11a41b,'8b86e802000048'); was(0x11a43a,'8b86e8020000'); was(0x119be0,'a1f4db6c00'); was(0x119c20,'a18cd26c00')
K=0x66a2d8; assert not any(O[0x26a2d8:0x26a2e0]) and len(vr)<=8; SL=0x77eb20
Q1,Q2,Q3,Q4=(0x4e4d40+346-85,0x51a2a2,0x4e98d4,0x4e9aef); Q1=max(Q1,LR+len(lr))
q1=A(f'''pushad; cmp byte ptr [0x68c27c], 0; je out; call 0x401000; mov esi, dword ptr [0x68a8f0]; mov edi, esi
L: mov edi, dword ptr [edi]; cmp edi, esi; je fin; cmp dword ptr [edi+0x5c], 8; jne L; test byte ptr [edi+0x61], 1; jne L
mov eax, dword ptr [edi+0x54]; sub eax, 100000; cmp eax, 500; jae L; shr eax, 2; lea ebx, [eax*8+{SL}]; jmp {Q2}
fin: fstp st(0)
out: popad; mov al, byte ptr [0x68c098]; ret''',Q1)
QL=Q1+q1.index(b'\x8b\x3f'); assert q1.count(b'\x8b\x3f')==1
q4=A(f'fstp dword ptr [ebx+4]; fld qword ptr [edi+0x138]; fistp word ptr [ebx]; fld qword ptr [edi+0x140]; fistp word ptr [ebx+2]; jmp {QL}',Q4)
q2=A(f'fld qword ptr [edi+0x138]; fisub word ptr [ebx]; fmul st(0), st(0); fld qword ptr [edi+0x140]; fisub word ptr [ebx+2]; fmul st(0), st(0); faddp st(1), st(0); fcomp dword ptr [{K}]; fnstsw ax; test ah, 0x41; fld st(0); jmp {Q3}',Q2)
q3=A(f'je mv; fsub dword ptr [ebx+4]; fcomp dword ptr [{K+4}]; fnstsw ax; test ah, 0x41; jne {QL}; or byte ptr [edi+0x62], 2; jmp {QL}; mv: jmp {Q4}',Q3)
print('v14',len(q1),len(q2),len(q3),len(q4),hex(Q1))
assert Q1+len(q1)<=0x4e4e9a and Q2+len(q2)<=0x51a2d0 and BA+len(vb)<=Q3 and Q3+len(q3)<=PR and Q4>=TT+len(tr) and Q4+len(q4)<=0x4e9b0e
was(0x2129f,'a098c06800'); was(0x171681,'c783900a000000c05d00')
was(0xd46b8,'0f8482000000'); was(0x1ab83,'7414'); was(0x1ac50,'dd05b8b66600'); was(0x1ac65,'dc0da0b66600'); was(0x1acab,'dd05c0b66600'); was(0x1acc0,'dc0da0b66600')
assert pr[0x4c:0x51]==A('jmp 0x590c37',0x4e994c); pr=pr[:0x4c]+A(f"jmp {S17['pair_']}",0x4e994c)+pr[0x51:]; was(0x21282,'0bce894858'); was(0x204dff,'33c00fa2'); was(0xcf811,A('call 0x4ceea0',0x4cf811).hex()); was(0xcf836,A('call 0x4cee00',0x4cf836).hex())
AIM=pad(A(f"lea eax,[ebp+0x34]; push eax; lea eax,[ebp+0x10]; push eax; push dword ptr [ebp+8]; call {S17['aim_']}; add esp,12; jmp 0x4d4740",0x4d46b6),0x8a); was(0xd0a27,A('call 0x51f7e0',0x4d0a27).hex()); was(0x1b110,A('call 0x41aaa0',0x41b110).hex()); was(0xcf1c1,'7510')
[was(a-0x400000,A('call 0x4d89a0',a).hex()) for a in (0x456d22,0x45e08b,0x45e537,0x45e71f,0x45ebb7,0x45ed9f,0x45f12f,0x45f73f)]; was(0x1f97f1,'8b8b08210000b8640000002bc1'); was(0x1f9747,'8b8b08210000b8640000002bc1'); was(0x1d8d70,'81eca4020000'); was(0x136,'0f01'); was(0x1c2ad6,A('call 0x5c2b80',0x5c2ad6).hex()); was(0x213ccc,'0f8537010000'); was(0x214168,'0f854f010000'); was(0x219222,'7507'); was(0x5e0c2,A('call 0x4190a0',0x45e0c2).hex()); was(0x213c2,'a188be68008b51208b48203bd1'); was(0x1d92bc,A('call 0x5ea330',0x5d92bc).hex()); was(0x1d8dca,'0f848b000000')
P=[*[(a-0x400000,A(f"call {S17['aprp_']}",a),'Toata harta: concurentii, politia si mafia se aleg ca inainte, dupa distanta, nu dupa ce e incarcat') for a in (0x456d22,0x45e08b,0x45e537,0x45e71f,0x45ebb7,0x45ed9f,0x45f12f,0x45f73f)],
(0x26B738,struct.pack('<ddd',350,800,800),'Trafic: masinile apar la 350-700 m (era 160-320) si dispar la 800 m (era 330)'),(0x213C2,pad(A("mov edx, dword ptr [ecx+0x20]; cmp edx, 50",0x4213c2),13),'Trafic: cel mult 50 de masini de fiecare calculator (erau 25)'),
(0x1F97F1,pad(A("mov eax, 20",0x5f97f1),13),'Obiectele isi pastreaza detaliile de 5 ori mai departe si nu mai dispar (praguri dupa distanta)'),(0x1F9747,pad(A("mov eax, 500",0x5f9747),13),'La fel, praguri dupa marimea pe ecran'),
(0x1D8D70,pad(A(f"jmp {S17['s_salt']}",0x5d8d70),6),'Mutarea in alta zona foloseste zona din memorie, daca e deja incarcata'),(0x1D8DCA,A('jmp 0x5d8e5b',0x5d8dca)+b'\x90','Mutarea in alta zona nu mai descarca zonele vechi'),
(0x136,bytes([0x2f,0x01]),'Jocul poate folosi 4 GB de memorie, nu 2 (Windows pe 64 de biti)'),
(0x6DEC1,A(f"call {S17['s_ai']}",0x46dec1),'Retea: fisa fiecarui sofer pleaca doar cand se schimba ceva, nu la fiecare cadru'),(0x1C2AD6,A(f"call {S17['s_rar']}",0x5c2ad6),'Retea: vehiculele departe de celalalt jucator isi trimit pozitia mai rar'),
(0x213CCC,b'\x90'*6,'GreyStone in multiplayer: vegetatia vine din regiunea aa, nu din harta Trial (jocul se inchidea)'),(0x214168,b'\x90'*6,'GreyStone: terenul se deseneaza ca in single-player'),(0x219222,b'\x90\x90','GreyStone: obiectele terenului se leaga de camera room_aa_000'),
(0x202DA,pad(A(f"jmp {S17['s_jamn']}",0x4202da),8),'Ambuteiaj: tine minte ce masini sunt in coada'),(0x24E0D,pad(A(f"jmp {S17['s_jam']}",0x424e0d),16),'Ambuteiaj: se descarca doar masinile din coada, nu tot traficul'),
(0x5E0C2,A(f"call {S17['gol_']}",0x45e0c2),'De angajat: doar soferi condusi de acest calculator si fara marfa la bord (altfel jocul clientului se inchidea)'),
(0x1A8F59,pad(A(f"jmp {S17['s_dep']}",0x5a8f59),6),'Distanta de desenare de 6 ori mai mare'),(0x17C0F0,A(f"jmp {S17['prio_']}",0x57c0f0),'Toata harta: peste 300 de obiecte mobile nu mai inchid jocul'),(0x1D2061,struct.pack('<I',400000),'Toata harta: loc pentru 400.000 de nume de obiecte (erau 60.000, cat pentru doua module)'),(0x1D26C1,struct.pack('<I',5000),'Toata harta: 5000 de sarcini active in loc de 500'),(0x1D92BC,A('add esp,8; nop; nop',0x5d92bc),'Toata harta: modulele vecine nu mai sunt descarcate la trecerea in alta zona'),(0x204DFF,b'\x90'*4,'Ceasul jocului: fara CPUID la fiecare citire (mii pe cadru in ciocniri; foarte lent in masini virtuale)'),(0x21282,A(f"call {S17['mark0_']}",0x421282),'Traficul de langa celalalt jucator nu mai e sters'),
(0xCF836,A(f"call {S17['fin_']}",0x4cf836),'NPC-urile au fizica si langa celalalt jucator, nu doar langa cel care le conduce'),(0xCF811,A(f"call {S17['fout_']}",0x4cf811),'La fel, la pierderea fizicii'),
(0xD46B6,AIM,'Fara rubberband langa jucator; fiecare sofer vrea viteza camionului sau, nu 108 km/h (concurenti) sau 72 (restul)'),(0xD0A27,A(f"call {S17['up_']}",0x4d0a27),'Soferii AI au imbunatatiri la camion, simulate de aceeasi fizica'),(0x1B110,A(f"call {S17['go_']}",0x41b110),'Soferii fara fizica accelereaza si franeaza treptat; concurentii de departe merg cu media camionului lor'),(0xCF1C1,b'\xeb','Trecerea la fizica pastreaza viteza (era taiata la 65 km/h)'),
(0x1AB83,b'\xeb','Fara rubberband: soferii de departe nu mai preiau viteza jucatorului, raman la 50 km/h'),
(0x1AC50,A('fld qword ptr [0x64a668]',0x41ac50),'Fara rubberband: oponentul ramas in urma nu mai primeste pana la +40% viteza'),
(0x1AC65,pad(A('fmul qword ptr [esp+0x14]',0x41ac65),6),'La fel: viteza lui de baza este cea normala, nu a jucatorului'),
(0x1ACAB,A('fld qword ptr [0x64a668]',0x41acab),'Fara rubberband: oponentul din fata nu mai este incetinit cu pana la 40%'),
(0x1ACC0,pad(A('fmul qword ptr [esp+0x14]',0x41acc0),6),'La fel: viteza lui de baza este cea normala, nu a jucatorului'),
(R1-0x400000,RR,'Cod nou: masinile de vanzare ale celuilalt calculator (functie nefolosita)'),(0x22300,pad(A(f'jmp {R1}',0x422300),9),'Masina de vanzare a celuilalt: nu are loc de parcare aici, ignorata'),(0x19BD0,pad(A(f'jmp {R2}',0x419bd0),9),'La fel, la stergere'),(0x21E4B,A(f'call {R3}',0x421e4b),'La fel, la expirare'),
(0x27AB0,b'\xc3\x90\x90\x90','Cursa pe circuit nu se mai organizeaza'),
(0x129C06,pad(A(f"jmp {S13['hmap']}",0x529c06),6),'Harta: in multiplayer apar doar jucatorii si oponentii proprii'),
(0x2B480,pad(A(f"jmp {S13['hgen']}",0x42b480),6),'Evenimentele de drum sunt alese doar de gazda'),
(0x25CA0,fl,'Oponentii sunt alesi doar dintre soferii condusi de acest calculator'),
(0x16F5D7,A(f'call {R6}',0x56f5d7),'Camion cumparat: motorul porneste'),(0x126F32,A(f'call {R6}',0x526f32),'Schimb de camion cu un angajat: motorul porneste'),
(0x267,b'\x60','Sectiunea de constante poate contine si cod'),(0x26A300,v16,'Cod nou: masinile mele sunt reanuntate periodic'),
(0x16F4A1,A(f"call {S16['buy_']}",0x56f4a1),'Camionul dat la schimb se poate cumpara'),
(0x1C50D2,pad(A(f'jmp {R9}',0x5c50d2),6),'Masina reanuntata care exista deja: ignorata'),
(0x2129F,A(f'call {R4}',0x42129f),'Trafic: masinile blocate 30-40 s sunt sterse, iar jocul creeaza altele in alta parte'),
(Q1-0x400000,q1,'Cod nou: masini blocate (1)'),(Q2-0x400000,q2,'Cod nou: masini blocate (2)'),(Q3-0x400000,q3,'Cod nou: masini blocate (3)'),(Q4-0x400000,q4,'Cod nou: masini blocate (4)'),(K-0x400000,struct.pack('<2f',64.0,30.0),'8 m la patrat, 30 s'),
(0x171687,struct.pack('<I',0x6000000),'Buget de 100 MB pentru obiecte: in multiplayer incap si masinile celuilalt'),
(0x27AB4,vc,'Cod nou: girofaruri, sirena, claxon, posturi, evenimente de drum, harta (in locul cursei pe circuit)'),(0x26A2D0,vr,'Constante pentru codul de mai sus'),
(0x129CC8,A(f'call {R8}',0x529cc8),'Harta: celalalt jucator e desenat unde ii este camionul'),
(0x156180,pad(A(f'jmp {R7}',0x556180),6),'La fiecare cadru, fiecare masina: trimite sau reda girofar, sirena, claxon'),
(0x2BCF7,pad(A(f"jmp {S13['hp5']}",0x42bcf7),8),'Post de politie: il ocupa un singur calculator'),
(0x2BE76,pad(A(f"jmp {S13['hp6']}",0x42be76),8),'Post de mafie: il ocupa un singur calculator'),
(0x1E4966,pad(A(f"jmp {S13['href']}",0x5e4966),6),'Masina primita si apoi stearsa isi da inapoi locul din bugetul de memorie; altfel dupa 1-2 minute nu mai aparea nicio masina'),
(0x5F11E,bytes.fromhex('f7c600010800'),'La post se trimite doar o masina de politie a acestui calculator'),
(0x5F72E,bytes.fromhex('f7c600010800'),'La fel pentru mafie'),
(0x111E31,b'\x18','Circuit incarca modelele din ENV in loc de MENV'),
(0x112271,b'\x78','Circuit incarca datele AI din ENV in loc de MENV'),
(0x171DD1,b'\x18','Terenul vine din ENV in loc de MTR'),
(0x230A8,A(f"call {s1}",0x4230a8),'createNewPlayer (lumea deschisa) trece prin codul nou'),
(0x222C0,A(f"jmp {S13['hdl']}",0x4222c0),'Masini de vanzare in multiplayer, impartite intre calculatoare'),
(0x18CD2,A(f"jmp {S13['hpk']}",0x418cd2),'Parcari: fiecare calculator isi foloseste locurile lui'),
(0x1978B0,b'\x90\x90','F5 (statia radio) merge in multiplayer'),
(0x16F308,b'\x90'*6,'Cumparat si angajat (Num +) in multiplayer'),
(0x21CC3,A(f"call {s3}",0x421cc3),'DEALER primeste flagurile inainte sa fie anuntat in retea'),
(0x6D8D9,A("jmp 0x46d975",0x46d8d9),'Jucator primit de doua ori: ignorat, nu crash'),
(0x6D9DA,A("jmp 0x46db24",0x46d9da),'Actualizare pentru un jucator sters local: ignorata, nu crash'),
(0x249E7C,blob,'Cod nou: nume unice, locuri de parcare separate, dealeri'),
(0x1010,pad(A(f'jmp {HE}',0x401010),8),'La orice eroare AI, lantul de apeluri e scris in aimsg.log'),
(0x37696,A(f'jmp {HP}',0x437696),'getPositionId fara jucator: foloseste pozitia jucatorului local in loc de crash'),
(0x249EE0,diag,'Cod nou: jurnal de diagnostic'),
(Z[0][0]-0x400000,Z[0][1],'Combustibil: sare peste vehiculele fara fizica locala (crash 0x4EAF00)'),
(Z[1][0]-0x400000,Z[1][1],'Acelasi test, eveniment AI 0xF'),
(Z[2][0]-0x400000,Z[2][1],'Acelasi test, eveniment AI 0x11'),
(Z1-0x400000,z1,'Cod nou: test combustibil'),
(Z2-0x400000,z2+z3,'Cod nou: teste evenimente AI'),
(AL[0]-0x400000,pad(AL[1],0x8a),'Numere de masini separate pe calculatoare: nu isi mai suprascriu masinile'),
(0xCF881,pad(A(f'jmp {G1}',0x4cf881),9),'Masina locala fara sofer AI valid: sare peste pasul care oprea jocul (Ai_main 15275)'),
(G1-0x400000,g1,'Cod nou: test sofer AI'),
(G2-0x400000,g2,'Acelasi test, celalalt loc (Ai_main 16719)'),
(0xD877C,A(f"call {SY['low']}",0x4d877c)+b'\x90\x90\x6a\x02','Semiremorca primita: marcata ca atare si creata ascunsa sub drum'),
(0x17251A,pad(A(f"jmp {SY['trl']}",0x57251a),13),'Semiremorca primita devine copie la distanta, nu una proprie anuntata inapoi la nesfarsit'),
(0x34AC6,A(f"call {SY['gen_']}",0x434ac6),'Aceeasi marfa la aceleasi porti pe toate calculatoarele, alta la fiecare sesiune'),
(0x1C2700,pad(en,0x4d),'Loc pentru pozitia de start a obiectelor primite'),
(0x1C3E9F,A(f"call {SY['recv_']}",0x5c3e9f),'Semiremorca celuilalt apare abia dupa ce a fost mutata 16 m'),
(0x145C5E,A(f"call {SY['place_']}",0x545c5e),'Mesajul de asezare e ignorat pentru semiremorci'),
(0x16FE96,b'\x90\x90','Reparatia se plateste si in multiplayer'),
(0x197750,pad(A(f"jmp {SY['panel']}",0x597750),8),'Panoul cu bani si comenzi merge si in multiplayer, fara pauza'),
(0x1854AE,A(f'jne {LM}',0x5854ae),'Cel mult 8 mesaje de ciocnire pe cadru: calculatoarele nu isi mai raspund la nesfarsit'),
(0x1E17C7,pad(A(f"call {RS}",0x5e17c7),8),'Meniurile (ESC, magazin) nu mai opresc lumea in multiplayer'),
(0x1E1820,pad(A(f"call {SY['execs']}",0x5e1820),6),'Lumea se executa inaintea meniului'),
(0x1B7D70,pad(A(f"jmp {SY['bg']}",0x5b7d70),7),'In spatele meniului se vede jocul in miscare, nu o poza'),
(0x1E1A8C,pad(A(f"jmp {SY['pausek']}",0x5e1a8c),6),'Tasta Pause nu mai opreste jocul in multiplayer'),
(0x1271C0,A(f"jmp {SY['movie']}",0x5271c0),'Filmuletele de la evenimente nu mai blocheaza jocul in multiplayer'),
(0x1977E6,A(f"call {SY['f1']}",0x5977e6),'F1 fara pauza in multiplayer'),
(0x10B850,pad(A('mov eax,[0x6cd454]; or al,byte ptr [0x68c27c]; ret',0x50b850),16),'Panourile F1-F3 se inchid cu aceeasi tasta sau cu ESC'),
(0x1976B1,b'\xeb','F2 merge si in lumea deschisa'),
(0x1976E0,b'\xeb','F2 fara calculul de clasament din curse'),
(0x175082,b'\x90\x90','F2 arata panoul din campanie'),
(0x173B53,pad(A(f'jmp {SR}',0x573b53),12),'F2: sortarea clasamentului se opreste sigur; la egalitate jucatorii umani sunt primii'),
(0xE4D40,va,'Cod nou: semiremorci, panou (functie nefolosita)'),
(0x190C23,pad(A(f'jmp {PR}',0x590c23),20),'Copiile de pe celalalt calculator se ciocnesc doar daca sunt camioane sau masini, nu remorci sau tomberoane'),
(0x11A1EA,pad(A(f"jmp {S17['s_init']}",0x51a1ea),6),'Meniul de multiplayer: poze, progres salvat, pozitia de pornire'),
(0x11A29D,A(f"jmp {S17['s_draw']}",0x51a29d),'Meniul de multiplayer: desenul masinii alese'),
(0x11A41B,A(f"jmp {S17['s_left']}",0x51a41b),'Meniul de multiplayer: sageata stanga'),(0x11A43A,A(f"jmp {S17['s_right']}",0x51a43a),'Meniul de multiplayer: sageata dreapta'),
(0x119BE0,A(f"jmp {S17['name_']}",0x519be0),'Modelul ales sau cel salvat'),(0x119C20,A(f"jmp {S17['tech_']}",0x519c20),'Datele modelului ales'),
(0x174DFE,A(f"call {S17['hud_']}",0x574dfe),'Ecranul de condus: distanta pana la coleg'),
(0x1D3B40,A(f"jmp {S17['s_flip']}",0x5d3b40),'In fundal nu se afiseaza imaginea'),
(0x1EA940,A(f"jmp {S17['s_scene']}",0x5ea940),'In fundal nu se deseneaza scena'),(0x16C550,A(f"jmp {S17['s_over']}",0x56c550),'In fundal nu se deseneaza panourile'),(0x1B62B2,A(f"call {S17['s_lost']}",0x5b62b2),'In fundal nu se refac imaginile pierdute'),
(0x1975BB,b'\x90\x90','F4 (My Company) merge si in multiplayer'),(0x121F64,b'\x90\x90','Reparatia din panoul de service se plateste si in multiplayer'),(0x0D7F24,b'\x90'*6,'Panoul cu rezultatul livrarii apare si in multiplayer'),(0x0D7F6F,b'\x90\x90','Panoul cu rezultatul livrarii, a doua ramura'),
(0x118F7D,struct.pack('<I',S17['jmax_']),'JOIN: cauta gazda 60 de secunde, nu 10'),(0x1C33A8,struct.pack('<I',S17['jpas_']),'JOIN: incearca din nou la 2 secunde'),
(0x200C5C,pad(A(f"call {S17['ncreate_']}",0x600c5c),6),'Conexiune proprie in locul DirectPlay'),(0x201382,pad(A(f"call {S17['ncreate_']}",0x601382),6),'Conexiune proprie: adresa'),
(0x0CF35E,b'\x90\x90','Benzina se consuma si in multiplayer'),(0x12937D,A(f"jmp {S17['s_map0']}",0x52937d),'Harta: pictograme si nume pe un strat afisat dintr-o bucata'),(0x12A1BA,pad(A(f"jmp {S17['s_map1']}",0x52a1ba),7),'Harta: afiseaza stratul'),
(0x1E97E0,pad(A(f"jmp {S17['txt_']}",0x5e97e0),6),'Un text se afiseaza dintr-o bucata, nu litera cu litera'),(0x1D7910,A(f"jmp {S17['s_gfx']}",0x5d7910),'Imaginile textelor se elibereaza odata cu grafica'),(0x1E8806,A(f"call {S17['s_font']}",0x5e8806),'Font nou: textele se compun din nou'),
(0x1DCB03,pad(A(f"call {S17['s_idle']}",0x5dcb03),6),'Alt+Tab: in multiplayer jocul merge mai departe in fundal'),
(0x1282A3,A('xor eax, eax; nop; nop; nop',0x5282a3),'Fara filmul de la pornire'),
(PE+6,struct.pack('<H',7),'Doua sectiuni noi: cod si date pentru v17'),(PE+0x50,struct.pack('<I',0x3E4000),'Marimea programului in memorie'),
(SO,struct.pack('<8s8I',b'.kotr',0x8000,0x3BC000,len(O)-len(O0),len(O0),0,0,0,0x60000020)+struct.pack('<8s8I',b'.kotrd',0x20000,0x3C4000,0,0,0,0,0,0xC0000080),'Descrierea sectiunilor noi'),
(len(O0),QOL.ljust(len(O)-len(O0),b'\0'),'Cod nou: v17'),
(0x173B5F,pad(A(f'jmp {LR}',0x573b5f),6),'F2: cu mai mult de 10 concurenti, ies din lista ultimii AI, nu jucatorii'),
(LR-0x400000,lr,'Cod nou: lista F2 (functie nefolosita)'),
(0x213AF,pad(A(f'jmp {TS}',0x4213af),13),'Trafic: cand jucatorii sunt la sub 350 m, il creeaza un singur calculator'),
(0x6DB9D,bytes.fromhex('f6465406'),'Traficul ramane la calculatorul care il creeaza: masinile se vad si se feresc intre ele'),
(RD-0x400000,rd,'Tabele: masinile din meniu, distanta de trafic'),
(TT-0x400000,tr,'Cod nou: 9 camioane fara remorca (functie nefolosita)'),
(PR-0x400000,pr,'Cod nou: perechi de ciocnire (functie nefolosita)'),
(BA-0x400000,vb,'Cod nou: marfa comuna, semiremorci ascunse (functie nefolosita)')]
for i,(o,b,w) in enumerate(P):
    for o2,b2,w2 in P[i+1:]: assert o+len(b)<=o2 or o2+len(b2)<=o,(w,w2)
assert O[0x1010:0x1018].hex()=='8b4424208b4c241c' and O[0x37696:0x3769b].hex()=='68e4c46600' and not any(O[0x249ee0:0x249ee0+len(diag)])
assert O[0x222c0:0x222c5].hex()=='538b5c240c' and O[0x21cc3]==0xe8
assert struct.unpack('<i',O[0x21cc4:0x21cc8])[0]+0x421cc8==0x46db70
assert not any(O[0x249e7c:0x249e7c+len(blob)])
L=[]
for o,b,w in P: L.append(dict(offset='%X'%o,old=O[o:o+len(b)].hex().upper(),new=b.hex().upper(),why=w)); d[o:o+len(b)]=b
def mk():
    u=Uc(UC_ARCH_X86,UC_MODE_32); u.mem_map(0x400000,0x400000); u.mem_write(0x401000,bytes(d[0x1000:0x24a000])); u.mem_write(0x7bc000,bytes(d[len(O0):])); u.mem_map(0x10000,0x10000); return u
W=lambda u,a,f,*v: u.mem_write(a,struct.pack(f,*v)); R=lambda u,a,f: struct.unpack(f,u.mem_read(a,struct.calcsize(f)))
for mp,st in ((0,0),(1,0),(1,1)):
    u=mk(); W(u,0x68c27c,'B',mp); W(u,0x68c280,'<I',st); W(u,0x68a900,'<3d',-3022.5,-4615.0,20.0); W(u,0x68c0b8,'<I',7)
    u.reg_write(UC_X86_REG_ESP,0x18000); u.reg_write(UC_X86_REG_EBP,0); u.emu_start(0x42309f,0x415840)
    e=u.reg_read(UC_X86_REG_ESP); print('spawn mp',mp,'st',st,[hex(R(u,e,'<I')[0])],R(u,e+4,'<3i'),R(u,0x68a900,'<3d'),'counter',R(u,0x68c0b8,'<I')[0])
    # dealers
    u=mk(); W(u,0x68c27c,'B',mp); W(u,0x18000,'<3I',0x20000000-0x1ff00000+0,0x11,0x22); W(u,0x18000,'<I',0x640000)
    hit=[]; u.hook_add(UC_HOOK_CODE,lambda uc,a,s,x:(hit.append(a),uc.emu_stop()) if a in(0x640000,0x4222c5) else None)
    u.reg_write(UC_X86_REG_ESP,0x18000); u.reg_write(UC_X86_REG_EBX,0x99); u.emu_start(0x4222c0,0)
    print('  dealers ->',hex(hit[0]),'esp',hex(u.reg_read(UC_X86_REG_ESP)),'ebx',hex(u.reg_read(UC_X86_REG_EBX)))
u=mk(); u.mem_write(0x17000,b'\0'*0x100); W(u,0x18000,'<I',0x17000); u.reg_write(UC_X86_REG_ESP,0x18000); u.emu_start(0x421cc3,0x46db70)
print('dealer flags',[hex(v) for v in R(u,0x17058,'<2I')],'ret',hex(R(u,u.reg_read(UC_X86_REG_ESP),'<I')[0]))

def crt(u,log):
    def h(uc,a,sz,x):
        e=uc.reg_read(UC_X86_REG_ESP); g=lambda k: R(uc,e+4*k,'<I')[0]; cs=lambda p: bytes(uc.mem_read(p,80)).split(b'\0')[0]
        r=None
        if a==0x61c356: r=0x1234
        elif a==0x61c369: t=cs(g(2)).replace(b'%X',b'%X')%g(3); uc.mem_write(g(1),t+b'\0'); r=len(t)
        elif a==0x61c2d7: log.append(cs(g(1)).decode()); r=1
        elif a==0x61c25a: r=0
        elif a==0x477c00: W(uc,g(1),'<I',NODE[0]); r=0
        if r is not None:
            uc.reg_write(UC_X86_REG_EAX,r); uc.reg_write(UC_X86_REG_ECX,0xdead); uc.reg_write(UC_X86_REG_EDX,0xbeef); uc.reg_write(UC_X86_REG_EIP,R(uc,e,'<I')[0]); uc.reg_write(UC_X86_REG_ESP,e+4)
    u.hook_add(UC_HOOK_CODE,h)
NODE=[0]
def mk2():
    u=mk(); u.mem_map(0,0x1000); W(u,4,'<I',0x18200); u.mem_write(0x17f00,b'\0'*0x400); W(u,0x18000+0x24,'<I',0x4d6552); W(u,0x18080,'<I',0x4d66ac); W(u,0x18090,'<I',0x412345); u.reg_write(UC_X86_REG_ESP,0x18000); return u
for node in (0x500000,0x600000):
    log=[]; NODE[0]=node; u=mk2(); W(u,0x68a8f0,'<I',0x600000); crt(u,log); hit=[]
    u.hook_add(UC_HOOK_CODE,lambda uc,a,s,x:(hit.append(a),uc.emu_stop()) if a in(0x4376cf,0x43769b) else None)
    u.emu_start(0x437696,0); print('pos ->',hex(hit[0]),'esi',hex(u.reg_read(UC_X86_REG_ESI)),'esp',hex(u.reg_read(UC_X86_REG_ESP)),'log',''.join(log))
log=[]; u=mk2(); crt(u,log); W(u,0x1801c,'<2I',0x111,0x222); regs=(UC_X86_REG_EBX,UC_X86_REG_ESI,UC_X86_REG_EDI,UC_X86_REG_EBP)
for i,r in enumerate(regs): u.reg_write(r,0x100+i)
u.emu_start(0x401010,0x401018); print('err eax,ecx',hex(u.reg_read(UC_X86_REG_EAX)),hex(u.reg_read(UC_X86_REG_ECX)),'esp',hex(u.reg_read(UC_X86_REG_ESP)),[u.reg_read(r)==0x100+i for i,r in enumerate(regs)],''.join(log))
W(u,0x77ea80,'<I',80); log.clear(); u.reg_write(UC_X86_REG_ESP,0x18000); u.emu_start(0x401010,0x401018); print('limit ok',log==[])
def handler(start):
    u=mk(); W(u,0x18404,'<I',0xabc); u.reg_write(UC_X86_REG_ESP,0x18000); 
    end=0x18000+4+0x40c; W(u,end,'<I',0x640000)
    try: u.emu_start(start,0x640000)
    except UcError as ex: print('err',ex,hex(u.reg_read(UC_X86_REG_EIP)))
    print('handler',hex(start),'eax',u.reg_read(UC_X86_REG_EAX),'eip',hex(u.reg_read(UC_X86_REG_EIP)),'esp',hex(u.reg_read(UC_X86_REG_ESP)))
from capstone import *
md=Cs(CS_ARCH_X86,CS_MODE_32)
for a in (0x46d8d9,0x46d9da,0x46d975): print('\n'.join(f'{i.address:x} {i.mnemonic} {i.op_str}' for i in list(md.disasm(bytes(d[a-0x400000:a-0x400000+30]),a))[:3]))
sha=lambda b: hashlib.sha256(b).hexdigest().upper()
import sys; sys.path[:0]=['t','tools']; from pecheck import check; assert not check(bytes(d)) and len(QOL)<=0x8000,check(bytes(d)); assert int([l for l in subprocess.check_output(['objdump','-h','t/v17.elf'],text=True).splitlines() if '.qolb' in l][0].split()[2],16)<=0x20000
json.dump(dict(version='v23',original_sha256=sha(O0),patched_size=len(O),patched_sha256=sha(bytes(d)),patches=L),open('king-of-the-road-mp/mod/patch.json','w'),indent=2)
open('t/expect.exe','wb').write(d); print('cave used',len(blob))

def jump(start,regs,mem,stops):
    u=mk(); u.mem_write(0x17000,b'\0'*0x100); u.reg_write(UC_X86_REG_ESP,0x18000); u.mem_map(0x20000,0x10000)
    for r,v in regs.items(): u.reg_write(r,v)
    for a,v in mem.items(): W(u,a,'<I',v)
    hit=[]; u.hook_add(UC_HOOK_CODE,lambda uc,a,sz,x:(hit.append(a),uc.emu_stop()) if a in stops else None)
    u.emu_start(start,0); return hex(hit[0]),{n:hex(u.reg_read(r)) for n,r in (('eax',UC_X86_REG_EAX),('ecx',UC_X86_REG_ECX),('esi',UC_X86_REG_ESI),('esp',UC_X86_REG_ESP))}
for carv in (0,0x5555):
    m={0x20000:0x64bbec,0x25460:carv}
    print('fuel',hex(carv),jump(0x597a3b,{UC_X86_REG_ESI:0x20000},m,(0x597ab7,0x597a3f)))
    print('ev F',hex(carv),jump(0x4d8100,{UC_X86_REG_EAX:0x20000},m,(0x4d8121,0x4d8106)))
    print('ev 11',hex(carv),jump(0x4d823b,{UC_X86_REG_EAX:0x20000},m,(0x4d8121,0x4d8241)))
print([hex(x['offset']and int(x['offset'],16)) for x in L])

MG=0x12345678
for fl,pl,mg in ((1,0x21000,MG),(0,0x21000,MG),(0,0x21000,0)):
    print('g1',fl,hex(mg),jump(0x4cf881,{UC_X86_REG_EDI:0x22000,UC_X86_REG_EBX:0x20000},{0x22000:fl,0x2509c:pl,0x21058:mg},(0x4cfb2f,0x4cf88a)))
for mg in (MG,0):
    m={0x2508c:0x21000,0x21058:mg}; h=jump(0x4d0e98,{UC_X86_REG_ESI:0x20000},m,(0x43fd20,0x4d0f0a)); print('g2',hex(mg),h)
u=mk(); u.mem_map(0x20000,0x10000); W(u,0x2508c,'<I',0x21000); W(u,0x21058,'<I',MG); u.reg_write(UC_X86_REG_ESI,0x20000); u.reg_write(UC_X86_REG_ESP,0x18000); u.emu_start(0x4d0e98,0x43fd20); e=u.reg_read(UC_X86_REG_ESP); print('g2 args',[hex(v) for v in R(u,e,'<3I')])

for mode in (0,1,2):
    for fl in (0,1,2): print('trailer mode',mode,'flag',fl,jump(0x57251a,{UC_X86_REG_ECX:0x20000,UC_X86_REG_EBP:0x24000},{0x20514:mode,0x2400c:fl},(0x572527,0x572683))[0])

# ---- v8 teste
import random
def cpu():
    u=mk(); u.mem_map(0x20000,0x20000); u.reg_write(UC_X86_REG_ESP,0x18000); return u
def stubret(u,addr,npop,cb):
    def h(uc,a,sz,x):
        e=uc.reg_read(UC_X86_REG_ESP); args=R(uc,e+4,'<6I'); r=cb(uc,uc.reg_read(UC_X86_REG_ECX),args)
        uc.reg_write(UC_X86_REG_EAX,(r or 0)&0xffffffff); uc.reg_write(UC_X86_REG_EIP,R(uc,e,'<I')[0]); uc.reg_write(UC_X86_REG_ESP,e+4+npop)
    u.hook_add(UC_HOOK_CODE,h,begin=addr,end=addr)
def gen(mp,ids,seed):
    u=cpu(); W(u,0x68c27c,'B',mp); W(u,0x68c268,'<2I',0x20000,0x20000+12*len(ids))
    for i,v in enumerate(ids): W(u,0x20000+12*i,'<3I',1,0,v)
    random.seed(seed); st=[random.getrandbits(32) for _ in range(55)]+[seed%55,(seed+31)%55]; W(u,0x68a928,'<57I',*st)
    out=[]
    def g(uc,c,a): assert a[:2]==(0,0); out.append(R(uc,0x68a928,'<57I'))
    stubret(u,0x41d430,0,g); W(u,0x18000,'<2I',0,0); u.emu_start(0x434ac6,0x434acb)
    assert u.reg_read(UC_X86_REG_ESP)==0x18000 and list(R(u,0x68a928,'<57I'))==st
    return out[0],tuple(st)
a,_=gen(1,[0xA1B2C3D4,0x11223344],1); b,_=gen(1,[0x11223344,0xA1B2C3D4],99); c,_=gen(1,[0x11223344,0xA1B2C3D5],1); d0,s0=gen(0,[1,2],5)
assert a==b and a!=c and d0==s0; print('gen: aceeasi stare pe ambele statii, alta in alta sesiune, neschimbat in single-player, stare refacuta')
# secventa reala 0x4155E0 din starea data: uniforma?
def draw(st,n,mod):
    u=cpu(); W(u,0x68a928,'<57I',*st); o=[]
    for _ in range(n):
        u.reg_write(UC_X86_REG_ESP,0x18000); W(u,0x18000,'<2I',0x640000,mod); u.reg_write(UC_X86_REG_ECX,0x68a928); u.emu_start(0x4155e0,0x640000); o.append(u.reg_read(UC_X86_REG_EAX))
    return o
o=draw(a,2000,10); print('distributie 0-9',[o.count(k) for k in range(10)])
def recv(mp,id_,type_,path):
    u=cpu(); W(u,0x68c27c,'B',mp); ent=0x21000; W(u,ent,'<6I',0,0,0,id_,1,0); W(u,ent+0x18,'<2f',0,0); res=[]
    stubret(u,0x5c2840,4,lambda uc,c,a:ent)
    stubret(u,0x5c2880,16,lambda uc,c,a:res.append((c,a[0],a[1],a[3],round(R(uc,a[2]+0x2c,'<f')[0],3))) or 1)
    for x,y,z in path:
        W(u,0x22000,'<12f',1,0,0,0,1,0,0,0,1,x,y,z); u.reg_write(UC_X86_REG_ESP,0x18000); W(u,0x18000,'<4I',id_,type_,0x22000,0x30); u.reg_write(UC_X86_REG_ECX,0x20777)
        for i,r in enumerate(regs): u.reg_write(r,0x700+i)
        u.emu_start(0x5c3e9f,0x5c3ea4); assert u.reg_read(UC_X86_REG_ESP)==0x18010 and all(u.reg_read(r)==0x700+i for i,r in enumerate(regs)) and (u.reg_read(UC_X86_REG_FPSW)>>11&7)==0
    assert all(r[:4]==(0x20777,id_,type_,0x30) for r in res); return [r[4] for r in res]
P=[(-2812,-4600,22),(-2811,-4600,22),(-2800,-4600,22),(-2795,-4600,22),(-2812,-4600,22)]
tr=(5*101009+500000)*2+1; ca=(5*100009+500000)*2+1
print('recv semiremorca',recv(1,tr,1,P),'camion',recv(1,ca,1,P[:2]),'SP',recv(0,tr,1,P[:2]),'alt tip',recv(1,tr,3,P[:2]))
assert recv(1,tr,1,P)==[14,14,14,22,22] and recv(1,ca,1,P[:2])==[22,22] and recv(0,tr,1,P[:2])==[22,22]
u=cpu(); W(u,0x18000+0x2a4,'<12f',*range(12)); W(u,0x18000+0x2d4,'<I',777); u.emu_start(0x4d877c,0x4d8783); print('low: z',R(u,0x182a4,'<12f')[8:],'edx',u.reg_read(UC_X86_REG_EDX),'esp',hex(u.reg_read(UC_X86_REG_ESP)))
assert R(u,0x182a4,'<12f')[11]==3 and u.reg_read(UC_X86_REG_EDX)==777
for mp,anm in ((1,101001),(1,100001),(0,101001)):
    u=cpu(); W(u,0x68c27c,'B',mp); W(u,0x20168,'<I',anm); n=[]; stubret(u,0x545620,4,lambda uc,c,a:n.append((c,a[0]))); W(u,0x18000,'<I',0x555); u.reg_write(UC_X86_REG_ECX,0x20000); u.emu_start(0x545c5e,0x545c63); print('place',mp,anm,n,hex(u.reg_read(UC_X86_REG_ESP))); assert (n==[])==(mp==1 and anm==101001) and u.reg_read(UC_X86_REG_ESP)==0x18004
for role in (0,1,2):
    u=cpu(); W(u,0x20524,'<I',role); n=[]; hit=[]; stubret(u,0x5686a0,0,lambda uc,c,a:n.append(1)); u.reg_write(UC_X86_REG_EAX,0x20000); u.reg_write(UC_X86_REG_EDI,0)
    u.hook_add(UC_HOOK_CODE,lambda uc,a,sz,x:(hit.append(a),uc.emu_stop()) if a in(0x597758,0x59779e) else None); u.emu_start(0x597750,0); print('panou rol',role,hex(hit[0]),'afisat',n,hex(u.reg_read(UC_X86_REG_ESP)))
for ret in (0x23000,0):
    u=cpu(); L=[]; u.mem_write(0x23000,b'\xff'*32); stubret(u,0x631d33,0,lambda uc,c,a:ret); stubret(u,0x5c2810,4,lambda uc,c,a:L.append((c,a[0]))); W(u,0x18000,'<4I',0x640000,11,1,33); u.reg_write(UC_X86_REG_ECX,0x24000); u.emu_start(0x5c2700,0x640000)
    print('reg',hex(u.reg_read(UC_X86_REG_EAX)),[hex(v) for v in R(u,0x23000,'<8I')],L,hex(u.reg_read(UC_X86_REG_ESP)))

# ---- v9: bucla reala de cadru 0x5E17BF..0x5E1887 cu o lume, un meniu si un ecran false
def frame(exe,mp,shot,wflags,order,n=3):
    u=Uc(UC_ARCH_X86,UC_MODE_32); u.mem_map(0x400000,0x400000); u.mem_write(0x401000,exe[0x1000:0x24a000]); u.mem_write(0x7bc000,bytes(exe[0x2c7000:])); u.mem_map(0x10000,0x10000); u.mem_map(0x20000,0x20000)
    app,wo,me,scr=0x20000,0x21000,0x22000,0x23000; log=[]
    names={wo:'lume',me:'meniu',scr:'ecran',app:'app'}
    for k,o in enumerate((app,wo,me,scr)):
        W(u,o,'<I',0x30000+0x200*k)
        for v in (0x30,0x3c,0xac): W(u,0x30000+0x200*k+v,'<I',0x31000+0x100*k+v)
    seq={'lume-meniu':[scr,wo,me],'meniu-lume':[scr,me,wo]}[order]
    W(u,app+0xf0,'<I',seq[0]); W(u,app+0xfc,'<I',scr); W(u,scr+0x10,'<I',3); W(u,wo+0x10,'<I',wflags); W(u,me+0x10,'<I',3); nxt=dict(zip(seq,seq[1:]+[0]))
    W(u,0x695c00,'<I',wo); W(u,0x68c27c,'B',mp); W(u,0x6cd454,'<I',0x5555 if shot else 0); W(u,0x7206c8,'<I',0)
    def cb(uc,a,sz,x):
        e=uc.reg_read(UC_X86_REG_ESP); ret=R(uc,e,'<I')[0]; c=uc.reg_read(UC_X86_REG_ECX); r=0
        if a==0x602ea0: pass
        elif a==0x5d2730: r=nxt[c]
        elif 0x31000<=a<0x32000:
            v=a&0xff
            if v==0x30: log.append(names[c])
            if v==0xac: log.append('camera' if R(uc,wo+0x10,'<I')[0]&2 else 'fara-camera')
        else: return
        for g,val in ((UC_X86_REG_EAX,r),(UC_X86_REG_ECX,0xdead),(UC_X86_REG_EDX,0xbeef)): uc.reg_write(g,val)
        uc.reg_write(UC_X86_REG_EIP,ret); uc.reg_write(UC_X86_REG_ESP,e+4)
    u.hook_add(UC_HOOK_CODE,cb)
    out=[]
    for _ in range(n):
        log.clear(); u.reg_write(UC_X86_REG_ESP,0x18000); u.reg_write(UC_X86_REG_ESI,app); u.emu_start(0x5e17bf,0x5e1887); out.append(list(log)); assert u.reg_read(UC_X86_REG_ESP)==0x18000 and u.reg_read(UC_X86_REG_ESI)==app
    assert all(x==out[0] for x in out); return out[0],R(u,wo+0x10,'<I')[0]
old=open("/mnt/user-data/uploads/Hard Truck 2/king.exe",'rb').read(); new=bytes(d)
for o in ('lume-meniu','meniu-lume'):
    print('original MP, meniu deschis',o,frame(old,1,1,0,o)); r=frame(new,1,1,0,o); print('v9       MP, meniu deschis',o,r); assert r==(['camera','lume','meniu'],0)
    assert frame(new,0,1,0,o)==frame(old,0,1,0,o) and frame(new,1,0,3,o)==frame(old,1,0,3,o)
print('single-player si joc fara meniu: identic cu originalul')
def bgt(mp_run,shot,arg):
    u=cpu(); W(u,0x77eaf0,'<I',mp_run); W(u,0x6cd454,'<I',shot); W(u,0x18000,'<5I',0x640000,1,0,0,arg); hit=[]
    u.hook_add(UC_HOOK_CODE,lambda uc,a,sz,x:(hit.append(a),uc.emu_stop()) if a in(0x640000,0x5b7d77) else None); u.emu_start(0x5b7d70,0); return hex(hit[0]),u.reg_read(UC_X86_REG_EAX)==arg if hit[0]!=0x640000 else hex(u.reg_read(UC_X86_REG_ESP))
print('fundal: meniu',bgt(1,0x555,0x555),'alta imagine',bgt(1,0x555,0x777),'fara meniu',bgt(0,0x555,0x555),'nul',bgt(1,0,0))
def to(start,mp,ax,stops):
    u=cpu(); W(u,0x68c27c,'B',mp); u.reg_write(UC_X86_REG_EAX,ax); W(u,0x18000,'<I',0x640000); hit=[]
    u.hook_add(UC_HOOK_CODE,lambda uc,a,sz,x:(hit.append(a),uc.emu_stop()) if a in stops else None); u.emu_start(start,0); return hex(hit[0])
print('Pause: SP',to(0x5e1a8c,0,0x13,(0x5e1a92,0x5e1ad7)),'MP',to(0x5e1a8c,1,0x13,(0x5e1a92,0x5e1ad7)),'alta tasta',to(0x5e1a8c,0,0x41,(0x5e1a92,0x5e1ad7)))
print('film: SP',to(0x5271c0,0,0,(0x5271c5,0x640000)),'MP',to(0x5271c0,1,0,(0x5271c5,0x640000)),'F1: SP',to(0x5977e6,0,0,(0x50b860,0x5977eb)),'MP',to(0x5977e6,1,0,(0x50b860,0x5977eb)))
u=cpu(); n=[]; stubret(u,0x5686a0,0,lambda uc,c,a:n.append(1)); u.reg_write(UC_X86_REG_EDI,0); W(u,0x20524,'<I',1); u.reg_write(UC_X86_REG_EAX,0x20000); u.emu_start(0x597750,0x59779e); print('F3 durata',R(u,0x6f2370,'<d')[0],n)
'''nimic'''
