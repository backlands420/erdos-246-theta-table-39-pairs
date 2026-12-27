import numpy as np,sys,re
def run(a,b,t,W):
    el=[]
    ak=1
    while ak<=W:
        v=ak
        while v<=W: el.append(v); v*=b
        ak*=a
    el.sort()
    reach=np.zeros(W+1,dtype=bool); reach[0]=True
    for e in el:
        reach[e:]|=reach[:W+1-e].copy()
    nz=np.nonzero(~reach[1:])[0]+1
    return int(nz.max()), len(nz)
rows=[l.split() for l in open(sys.argv[1]) if 'theta' in l]
ok=True
for r in rows:
    a,b,t=int(r[0]),int(r[1]),int(r[3])
    W=max(8*t,2000)
    W=min(W,120_000_000)
    mx,cnt=run(a,b,t,W)
    print(a,b,t,'indep max nonrep',mx,'count',cnt,'OK' if mx==t else 'MISMATCH',flush=True)
