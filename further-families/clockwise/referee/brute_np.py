# Vectorized brute force: enumerate ALL 2^(R*C) arrays, check every 2x2 block.
import sys, numpy as np; sys.path.insert(0,'.')
from ref import TABLES, allowed_set, column
def brute_np(P,n,k):
    A = allowed_set(P); R,C=n+1,k+1; B=R*C
    ok_tab = np.zeros(16,dtype=bool)
    for (a,b,c,d) in A: ok_tab[a*8+b*4+c*2+d]=True
    cnt=0; chunk=1<<22
    for start in range(0,1<<B,chunk):
        x = np.arange(start,min(start+chunk,1<<B),dtype=np.int64)
        bit = lambda i,j: (x>>(i*C+j))&1
        good = np.ones(len(x),dtype=bool)
        for i in range(R-1):
            for j in range(C-1):
                code = bit(i,j)*8+bit(i,j+1)*4+bit(i+1,j+1)*2+bit(i+1,j)
                good &= ok_tab[code]
        cnt += int(good.sum())
    return cnt
bad=0; tot=0
for t,P in TABLES.items():
    for k in range(1,5):
        c=column(P,k,4)
        for n in range(1,5):
            b=brute_np(P,n,k); tot+=1
            if b!=c[n-1]: bad+=1; print('MISMATCH',t,n,k,b,c[n-1])
        print(t,'k=',k,'T(1..4)=',c)
print('checked',tot,'mismatches',bad)
