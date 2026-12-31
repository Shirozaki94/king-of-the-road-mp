#!/bin/bash
# reporneste ecranele virtuale si wineserver-ele bancului de test
cd /home/claude/t/g; rm -f A/crash.log B/crash.log; pkill -x v16.exe; pkill -f "[e]xplorer.exe .desktop"; for P in pfx pfxB; do WINEPREFIX=$PWD/$P wineserver -k 2>/dev/null; done; sleep 1; pkill -f "Xvfb :7"; pkill -f "Xvfb :8"; sleep 1; rm -f /tmp/.X7-lock /tmp/.X8-lock
