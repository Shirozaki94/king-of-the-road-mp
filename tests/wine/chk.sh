#!/bin/bash
cd /home/claude/t/g; for n in A B; do echo "$n $1: $(grep ' S ' $n/dp.log | tail -n1)"; done
