#!/bin/bash
# trafic.sh sec : octeti pe secunda intre cele doua jocuri
r(){ ip netns exec ga cat /sys/class/net/va/statistics/$1; }; a=$(r tx_bytes); b=$(r rx_bytes); sleep $1; echo "A trimite $(( ($(r tx_bytes)-a)/$1/1024 )) KB/s, primeste $(( ($(r rx_bytes)-b)/$1/1024 )) KB/s"
