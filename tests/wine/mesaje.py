# mesaje.py : ce trimite fiecare joc, pe tipuri (din /tmp/cap.pkl: capturat cu cap.py)
import struct,collections,pickle,subprocess,sys
if len(sys.argv)<2: subprocess.run(['ip','netns','exec','ga','python3','-I','/home/claude/t/g/cap.py'])
F=pickle.load(open('/tmp/cap.pkl','rb'))
for k,S in F.items():
    q=sorted(S); buf=b''.join(S[x] for x in q); C=collections.Counter(); N=collections.Counter(); X=collections.Counter()
    # sincronizare: tip 1..4, lungime mica
    i=0
    def ok(i): 
        for _ in range(4):
            if i+16>len(buf): return True
            t,a,b,l=struct.unpack('<4I',buf[i:i+16])
            if not(1<=t<=4 and l<60000 and b<0x40000000): return False
            i+=16+l
        return True
    while i<len(buf) and not ok(i): i+=1
    while i+16<=len(buf):
        t,a,b,l=struct.unpack('<4I',buf[i:i+16]); d=buf[i+16:i+16+l]; i+=16+l
        if t!=3 or len(d)<8: C[t,'']+=l; N[t,'']+=1; continue
        n0,ty=struct.unpack('<2I',d[:8]); C[t,ty]+=l+16; N[t,ty]+=1
        if len(d)>=12: X[ty,l,struct.unpack('<I',d[8:12])[0]]+=1
    T=sum(C.values()); print(k,'total',T); 
    for c,v in C.most_common(8): print('   ',c,v*100//T,'%  mesaje',N[c],'medie',v//N[c])
    print('   cele mai dese:',[(hex(a),l,b,n) for (a,l,b),n in X.most_common(8)])
