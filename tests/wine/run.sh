#!/bin/bash
# run.sh A|B exe
n=$1; exe=$2; cd /home/claude/t/g/$n
if [ $n = A ]; then D=:7; P=pfx; NS=ga; else D=:8; P=pfxB; NS=gb; fi
if ! xdpyinfo -display $D >/dev/null 2>&1; then Xvfb $D -screen 0 1024x768x24 >/dev/null 2>&1 & sleep 1; fi
export DISPLAY=$D WINEPREFIX=/home/claude/t/g/$P WINEARCH=win32 WINEDLLOVERRIDES="mscoree=;mshtml=;winealsa.drv=" WINEDEBUG=${WD:-err+all,fixme-all}
unset HTTP_PROXY HTTPS_PROXY
exec ip netns exec $NS wine explorer /desktop=ht2,1024x768 "Z:\\home\\claude\\t\\g\\$n\\$exe" > /home/claude/t/g/$n.out 2>&1
