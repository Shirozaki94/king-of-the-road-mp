# internet.py : legatura de internet simulata intre cele doua jocuri (TUN): intarziere, variatie, upload limitat, pierderi.
#   python3 internet.py DUS_MS VARIATIE_MS KBIT PIERDERE%    (inlocuieste veth-ul din net.sh; ruleaza pana e oprit; KBIT 0 = nelimitat)
import os,sys,fcntl,struct,subprocess,select,time,heapq,random
ms,var,kbit,loss=[float(x) for x in sys.argv[1:5]]; CAP=float(sys.argv[5]) if len(sys.argv)>5 else 200   # CAP: cat tine coada routerului, ms
sh=lambda c: subprocess.run(c,shell=True,check=False,stderr=-3)
def tun(ns,ip,peer):
    nf=os.open('/var/run/netns/'+ns,os.O_RDONLY); import ctypes; L=ctypes.CDLL(None); old=os.open('/proc/self/ns/net',os.O_RDONLY)
    sh(f'ip -n {ns} link set va down; ip -n {ns} link set vb down; ip -n {ns} link del it')
    L.setns(nf,0); f=os.open('/dev/net/tun',os.O_RDWR); fcntl.ioctl(f,0x400454ca,struct.pack('16sH',b'it',0x1001)); L.setns(old,0)
    sh(f'ip -n {ns} addr add {ip} peer {peer} dev it; ip -n {ns} link set it up mtu 1400'); return f
a=tun('ga','192.168.77.1','192.168.77.2'); b=tun('gb','192.168.77.2','192.168.77.1'); to={a:b,b:a}; free={a:0.,b:0.}; Q=[]; n=0; last={a:0.,b:0.}
S={a:[0,0],b:[0,0]}; t1=time.time(); tc=0; PC=open('/tmp/PCAP','wb')
while 1:
    if os.path.exists('/tmp/net.cfg') and time.time()-tc>1: tc=time.time(); ms,var,kbit,loss,CAP=[float(x) for x in open('/tmp/net.cfg').read().split()]
    now=time.time(); w=max(0,Q[0][0]-now) if Q else .5
    for f in select.select([a,b],[],[],w)[0]:
        p=os.read(f,2000); now=time.time()
        if os.path.exists('/tmp/cap'): PC.write(struct.pack('<IB',len(p),f==a)+p); PC.flush()
        elif PC.tell(): PC.seek(0); PC.truncate()
        S[f][0]+=len(p)
        if random.random()*100<loss: continue
        t=max(now,free[f]) 
        if kbit:
            if t-now>CAP/1000: S[f][1]+=1; continue        # coada routerului e plina: pachet pierdut
            t+=len(p)*8/(kbit*1000); free[f]=t
        t=max(t+ms/1000+random.random()*var/1000,last[f]); last[f]=t; n+=1; heapq.heappush(Q,(t,n,to[f],p))
    now=time.time()
    while Q and Q[0][0]<=now: _,_,f,p=heapq.heappop(Q); os.write(f,p)
    if now-t1>10: print('A->B %.0f KB/s, aruncate %d | B->A %.0f KB/s, aruncate %d'%(S[a][0]/10240,S[a][1],S[b][0]/10240,S[b][1]),flush=True); S={a:[0,0],b:[0,0]}; t1=now
