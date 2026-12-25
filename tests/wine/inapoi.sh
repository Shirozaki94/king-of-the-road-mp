#!/bin/bash
cd /home/claude/t/g; export DISPLAY=:7 WINEPREFIX=$PWD/pfx WINEARCH=win32 WINEDEBUG=-all; timeout 20 ip netns exec ga wine explorer /desktop=ht2,1024x768 "Z:\\home\\claude\\t\\g\\act.exe" 2>/dev/null; timeout 10 ip netns exec ga wine act.exe 2>/dev/null
