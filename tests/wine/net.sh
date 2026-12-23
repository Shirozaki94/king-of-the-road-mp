#!/bin/bash
mkdir -p -m 700 /run/user/0
ip netns exec ga ping -c1 -W1 192.168.77.2 >/dev/null 2>&1 && exit 0
umount /run/netns/ga /run/netns/gb 2>/dev/null; ip netns del ga 2>/dev/null; ip netns del gb 2>/dev/null
ip netns add ga; ip netns add gb; ip link add va type veth peer name vb; ip link set va netns ga; ip link set vb netns gb
ip -n ga addr add 192.168.77.1/24 dev va; ip -n gb addr add 192.168.77.2/24 dev vb
for x in "ga va" "gb vb" "ga lo" "gb lo"; do set -- $x; ip -n $1 link set $2 up; done
