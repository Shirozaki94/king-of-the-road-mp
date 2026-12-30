#!/bin/bash
# retea.sh sec : KB/s trimisi de fiecare joc (A = gazda, B = client)
f(){ for x in "ga va" "gb vb"; do set -- $x; ip netns exec $1 awk -v d="$2:" '$1==d{print $10}' /proc/net/dev; done; }
a=($(f)); sleep $1; b=($(f)); for i in 0 1; do echo "$i $(( (${b[$i]}-${a[$i]})/$1/1024 )) KB/s"; done
