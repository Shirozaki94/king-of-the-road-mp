#!/bin/bash
# ui.sh A|B click x y | key K [ms] | down K | up K
case $1 in A) export DISPLAY=:7;; B) export DISPLAY=:8;; esac
case $2 in
 click) xdotool mousemove $3 $4; sleep 0.5; xdotool mousedown 1; sleep 0.15; xdotool mouseup 1;;
 key) xdotool keydown $3; sleep ${4:-0.15}; xdotool keyup $3;;
 down) xdotool keydown $3;; up) xdotool keyup $3;; type) xdotool type --delay 120 "$3";;
esac
