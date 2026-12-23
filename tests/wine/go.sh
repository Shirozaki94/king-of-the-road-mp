#!/bin/bash
# go.sh exe : session up to driving
cd /home/claude/t/g; ./net.sh; rm -f ?/warn.log ?/aimsg.log; ./startmp.sh $1 $2; ./ui.sh A click 330 370; sleep ${3:-45}; ./ui.sh A click 542 337; sleep 4
