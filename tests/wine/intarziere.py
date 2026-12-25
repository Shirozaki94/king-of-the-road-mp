# intarziere.py ip_gazda ms : intermediar pe portul 47624 care intarzie datele si le opreste din cand in cand, ca internetul
import socket,sys,threading,time,random,queue
def pipe(a,b,ms):
    q=queue.Queue()
    def w():
        while True:
            t,d=q.get()
            time.sleep(max(0,t-time.time()))
            if d is None: b.close(); return
            if random.random()<.01: time.sleep(.25)
            b.sendall(d)
    threading.Thread(target=w,daemon=True).start()
    try:
        while d:=a.recv(65536): q.put((time.time()+ms/1000*random.uniform(.9,1.3),d))
    except OSError: pass
    q.put((0,None))
l=socket.create_server(('',47624))
while True:
    c,_=l.accept(); h=socket.create_connection((sys.argv[1],47624))
    for s in (c,h): s.setsockopt(6,1,1)
    for a,b in ((c,h),(h,c)): threading.Thread(target=pipe,args=(a,b,float(sys.argv[2])),daemon=True).start()
