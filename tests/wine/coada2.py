# coada2.py : o coada condusa de A, langa B si departe de A -> nu trebuie descarcata
import sys; exec(open('/home/claude/t/g/coada.py').read().split("for k in sorted(I):")[0])
m=I['A']; A=eu(m); V=inc(m); h=m.d(0x68a8f0); n=m.d(h); C=[]
while n!=h:
    nr=m.d(n+0x54)
    if nr in V and m.d(n+0x5c)==2 and not m.r(n+0x61,1)[0]&1 and np.hypot(V[nr][0]-A[0],V[nr][1]-A[1])>1500: C.append((n,nr))
    n=m.d(n)
n,nr=C[len(C)//2]; w=m.d(0x695c00); v=m.d(m.d(m.d(w+0x2c0+400)+4*(nr-100000))+0x1c); p=m.fl(v+0x228,3)
subprocess.run(['python3','mv.py','B',str(p[0]+12),str(p[1]),str(p[2]+1)],stdout=-3); time.sleep(6)
L=[(a,b) for a,b in C if b in inc(m)]; B=eu(I['B']); D={b:round(float(np.hypot(V[b][0]-B[0],V[b][1]-B[1]))) for a,b in L}; lg=[x for x in L if D[x[1]]<400][:6]; dp=[x for x in L if D[x[1]]>700][:3]; L=lg+dp
a=set(inc(m)); pierd=set(); t0=time.time()
while time.time()-t0<4:
    m.w(S['JN'],struct.pack('<%dI'%len(L),*[x for x,_ in L])); m.w(S['jn_'],struct.pack('<I',len(L))); m.w(0x68c098,b'\1'); pierd|=a-set(inc(m)); time.sleep(.03)
m.w(0x68c098,b'\0'); print('langa B:',[(x,D[x]) for _,x in lg],'departe:',[(x,D[x]) for _,x in dp],'| descarcate',sorted(pierd))
