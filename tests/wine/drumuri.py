# drumuri.py : reteaua de drumuri din ENV/*.way (segmente cu puncte) si trasee intre doua locuri
import struct,glob,math,heapq,collections
GR=(b'WTWR',b'GDAT',b'GROM',b'RSEG',b'RNOD')
def walk(d,o,e,cb):
    while o+8<=e:
        t=d[o:o+4]; l=struct.unpack_from('<I',d,o+4)[0]
        if not t.isalnum() or o+8+l>e+3: break
        cb(t,d,o+8,l)
        if t in GR: walk(d,o+8,o+8+l,cb)
        o+=8+((l+3)&~3)
def segmente():
    S=[]
    for f in sorted(glob.glob('/home/claude/t/g/A/ENV/*.way')):
        d=open(f,'rb').read(); cur={}
        def cb(t,d,o,l):
            if t==b'RSEG': cur.clear(); cur['f']=f[-6:-4]; S.append(cur.copy()); cur['i']=len(S)-1
            elif cur and t in(b'VDAT',b'ATTR',b'WDTH',b'RTEN') : S[cur['i']][t.decode()]=d[o:o+l]
        walk(d,0,len(d),cb)
    for s in S:
        v=s.get('VDAT',b''); n=struct.unpack_from('<I',v,0)[0] if len(v)>=4 else 0
        s['p']=[struct.unpack_from('<3d',v,4+24*i) for i in range(n)] if 4+24*n<=len(v) else []
    return [s for s in S if len(s['p'])>1]
if __name__=='__main__':
    S=segmente(); print('segmente',len(S),'km',round(sum(math.dist(a,b) for s in S for a,b in zip(s['p'],s['p'][1:]))/1000,1)); print(S[0]['f'],S[0]['p'][:3],S[0].get('ATTR',b'').hex(' ',4),S[0].get('WDTH',b'').hex(' ',4)); print(collections.Counter(s.get('ATTR',b'').hex(' ',4) for s in S).most_common(8))
