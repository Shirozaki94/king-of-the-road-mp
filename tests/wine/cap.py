
import socket,time,struct,sys,collections
s=socket.socket(socket.AF_PACKET,socket.SOCK_RAW,socket.htons(3)); s.bind(("va",0)); s.settimeout(1)
s.setsockopt(socket.SOL_SOCKET,33,1<<26)
t=time.time(); F=collections.defaultdict(dict); n=0
while time.time()-t<6:
    try: p=s.recv(65535)
    except socket.timeout: continue
    if p[12:14]!=b"\x08\x00" or p[23]!=6: continue
    ihl=(p[14]&15)*4; tot=struct.unpack(">H",p[16:18])[0]; o=14+ihl; sp,dp,sq=struct.unpack(">HHI",p[o:o+8]); dl=(p[o+12]>>4)*4; d=p[o+dl:14+tot]
    if d: F[sp,dp][sq]=d
import pickle; pickle.dump(dict(F),open("/tmp/cap.pkl","wb"))
