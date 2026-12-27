import sys,math,json,time
def elems(a,b,limit):
    out=[]
    ak=1
    while ak<=limit:
        v=ak
        while v<=limit: out.append(v); v*=b
        ak*=a
    return sorted(out)
def theta(a,b,M=4*10**6):
    while True:
        E=elems(a,b,M); S=1
        for e in E: S|=S<<e
        mask=(1<<(M//4+1))-1
        x=(~S)&mask
        if x==0: return None
        t=x.bit_length()-1
        if t< M//8:
            break
        M*=4
        if M>10**9: return None
    # prefix certificate: smallest n with s_n>=t, covering [L,P_n-L], t not in S_n
    L=t+1
    S=1;P=0
    for i,e in enumerate(E):
        S|=S<<e; P+=e
        if e<t: continue
        if (S>>t)&1: return None
        lo=L; hi=P-L
        if hi<lo: continue
        w=hi-lo+1
        if ((S>>lo)&((1<<w)-1))==(1<<w)-1:
            ok,st=certify(a,b,t,i+1,None)
            if ok: return t,i,E,S,P
    return None
def certify(a,b,t,n0,E_unused):
    L=t+1
    # n0-th element s_n0 >= t required (checked by caller). step checks
    E=elems(a,b,max(1,2*L))   # small elements for prefix
    Pn=0;n=0;cur=1
    # generate sorted elements lazily via heap
    import heapq
    h=[1]; seen={1}; P=0; idx=0
    cutoff=max(a**(2*a*b),(2*L-1)//a+1)
    while True:
        s=heapq.heappop(h)
        for m in (a,b):
            v=s*m
            if v not in seen: seen.add(v); heapq.heappush(h,v)
        idx+=1
        P+=s
        if idx>n0 and s>=cutoff: return True,idx
        if idx>=n0:
            nxt=h[0]
            if not (nxt<=P-2*L+1): return False,idx
def census(a,b,N):
    E=elems(a,b,N)
    S=1
    for e in E: S|=S<<e
    return sum(1 for x in range(1,N+1) if not (S>>x)&1)
if __name__=='__main__':
    pairs=[(int(p.split(',')[0]),int(p.split(',')[1])) for p in sys.argv[1:]]
    res={}
    for a,b in pairs:
        t0=time.time()
        r=theta(a,b)
        if r is None: print(a,b,'no'); continue
        t,i,E,S,Pn=r
        ok,steps=certify(a,b,t,i+1,E)
        res[(a,b)]=(t,i+1,steps)
        print(a,b,'theta',t,'n0',i+1,'cert',ok,steps,f'{time.time()-t0:.1f}s',flush=True)
