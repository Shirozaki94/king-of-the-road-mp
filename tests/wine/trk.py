import sys; sys.path.insert(0,'/home/claude/t/g'); import os
os.environ['EXE']='v14.exe'
from drive import *
c=Car('B')
for x,y in ((-2970,-4622),(-2935,-4638),(-2900,-4646)):
    print(c.go(x,y,tol=6,vmax=9,tmax=30))
c.stop()
