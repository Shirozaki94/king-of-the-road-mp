#!/bin/bash
# tarziu.sh exe : B da JOIN, gazda A porneste abia dupa 25 s
cd /home/claude/t/g; ./rst.sh >/dev/null 2>&1; ./net.sh; python3 mk.py ../$1 v16.exe; for n in A B; do cp v16.exe $n/; (./run.sh $n v16.exe >/dev/null 2>&1 &); done; sleep 30
for m in A B; do ./ui.sh $m click 711 264; done; sleep 4
./ui.sh A click 385 365; sleep 1; ./ui.sh A click 402 453; sleep 3
./ui.sh B click 385 365; sleep 1; ./ui.sh B click 502 453; sleep 4; ./ui.sh B click 402 376
sleep 22; ./shot.sh; cp ab.png t0.png; ./ui.sh A click 450 437; sleep 14; ./shot.sh; convert t0.png ab.png -append -resize 1000x tz_$1.png
