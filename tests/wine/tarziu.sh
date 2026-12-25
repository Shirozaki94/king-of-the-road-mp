#!/bin/bash
# tarziu.sh exe : B da JOIN, gazda A porneste abia dupa 25 s
cd /home/claude/t/g; ./rst.sh >/dev/null 2>&1; ./net.sh; python3 mk.py ../$1 v16.exe; for n in A B; do cp v16.exe $n/; (./run.sh $n v16.exe >/dev/null 2>&1 &); done; sleep 30
for m in A B; do ./ui.sh $m click 711 264; done; sleep 4
./ui.sh A click 385 365; sleep 1; ./ui.sh A click 402 453; sleep 3
./ui.sh B click 385 365; sleep 1; ./ui.sh B click 502 453; sleep 4; for c in 1 9 2 period 1 6 8 period 7 7 period 1; do ./ui.sh B key $c; sleep 0.15; done; ./ui.sh B click 402 376
sleep 22; ./shot.sh; cp ab.png t0.png; [ -n "$STR" ] && (ip netns exec gb python3 -c "
import socket,time
time.sleep(1)
for d in (b'GET / HTTP/1.0\r\n\r\n'+b'x'*40,b'',b'KOTR'+(1).to_bytes(4,'little')+bytes(8)):
    try:
        s=socket.create_connection(('192.168.77.1',47624),3); d and s.sendall(d); time.sleep(.2); d or time.sleep(1); s.close()
    except OSError as e: print(e)
" &) ; ./ui.sh A click 450 437; sleep 20; ./shot.sh; convert t0.png ab.png -append -resize 1000x tz_$1.png
