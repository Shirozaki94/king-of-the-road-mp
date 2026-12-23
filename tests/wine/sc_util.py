import subprocess
def fr():
    o=[]
    for n in 'AB':
        l=open('/home/claude/t/g/'+n+'/dp.log').read().strip().split('\n'); l=[x for x in l if ' S ' in x][-3:]; o.append(n+':'+'/'.join(x.split()[3] for x in l)+' snt '+l[-1].split()[5]+' q'+l[-1].split()[11])
    return ' '.join(o)
def key(k,q,d=.3): subprocess.run(['/home/claude/t/g/ui.sh',k,'key',q,str(d)])
