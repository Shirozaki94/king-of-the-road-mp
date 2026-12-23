cd /home/claude/t/g; python3 mk.py ../$1 v16.exe; for n in A B; do cp v16.exe $n/; done; timeout 240 ./go.sh v16.exe >/tmp/go.log 2>&1; ./chk.sh
