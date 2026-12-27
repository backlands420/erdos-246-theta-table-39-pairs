# Independent check for Erdos #246: for each row (a,b,theta,count), build my own sorted element list,
# my own subset-sum bitset, and my own certificate:
#  find n0 with s_n0 > theta? (>=), theta not a subset sum of s_1..s_n0, sums cover [L, P_n0 - L];
#  then s_{n+1} <= P_n - 2L + 1 for all n >= n0 until s_n >= max(a^(2ab), ceil((2L-1)/a)).
import sys,csv,math
def elements_upto(a,b,X):
    out=[];x=1
    while x<=X:
        y=x
        while y<=X: out.append(y); y*=b
        x*=a
    out.sort(); return out
def steps_ok(E,n0,L,cutoff):
    P=sum(E[:n0+1])
    for j in range(n0+1,len(E)):
        if E[j]>P-2*L+1: return None
        P+=E[j]
        if E[j-1]>=cutoff: return j
    return None
def check(a,b,th,cnt):
    L=th+1
    cutoff=max(a**(2*a*b), -(-(2*L-1)//a))
    E=elements_upto(a,b,cutoff*a*b)
    S=1;P=0;counted=False
    for i,s in enumerate(E):
        S|=S<<s; P+=s
        if s<th: continue
        if (S>>th)&1: return 'theta representable'
        if not counted:
            c=sum(1 for x in range(1,L) if not (S>>x)&1); counted=True
            if c!=cnt: return 'count %d'%c
        lo,hi=L,P-L
        if hi<lo: continue
        w=hi-lo+1
        if (S>>lo)&((1<<w)-1)==(1<<w)-1:
            j=steps_ok(E,i,L,cutoff)
            if j: return 'OK n0=%d steps=%d'%(i+1,j)
        if P>40*10**6: return 'gave up (bitset too large)'
    return 'ran out'
want={tuple(map(int,p.split(','))) for p in sys.argv[2:]}
for r in csv.DictReader(open(sys.argv[1])):
    a,b,th,cnt=int(r['a']),int(r['b']),int(r['theta']),int(r['count_nonrepresentable'])
    if want and (a,b) not in want: continue
    print(a,b,th,cnt,check(a,b,th,cnt),flush=True)
