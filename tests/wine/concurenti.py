import json,sys,collections,statistics as st
R=[r for f in sys.argv[1:] for r in json.load(open(f))]; H=collections.defaultdict(list)
for r in R: H[r[2],r[3]].append(r)
for (k,n),h in sorted(H.items()):
    if not h[-1][7]&0x80: continue
    v=[(r[0],r[8]) for r in h if r[8] is not None]
    if len(v)<20: continue
    ac=[]; 
    for i in range(len(v)):
        for j in range(i+1,len(v)):
            if v[j][0]-v[i][0]>=2:
                if v[j][0]-v[i][0]<2.6: ac.append((v[j][1]-v[i][1])/3.6/(v[j][0]-v[i][0])); 
                break
    s=[x[1] for x in v]; ac.sort()
    print(k,n,'tech',h[-1][4],'motor',h[-1][5],'probe',len(v),'media',round(st.mean(s)),'fara stat',round(st.mean([x for x in s if x>5] or [0])),'max',max(s),'p90',sorted(s)[int(.9*len(s))],'acc p95 %.1f max %.1f frana %.1f'%(ac[int(.95*len(ac))],ac[-1],ac[0]) if ac else '','dist',min(r[10] for r in h),max(r[10] for r in h),'stat%%%d'%(100*sum(x<=5 for x in s)/len(s)))
