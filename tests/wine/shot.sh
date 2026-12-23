#!/bin/bash
DISPLAY=:7 import -window root /home/claude/t/g/a.png 2>/dev/null; DISPLAY=:8 import -window root /home/claude/t/g/b.png 2>/dev/null
cd /home/claude/t/g; [ -f b.png ] && convert a.png -crop 800x600+0+0 +repage b.png -crop 800x600+0+0 +repage +append ab.png
