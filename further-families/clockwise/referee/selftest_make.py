# Build self-derived test claims (not the claims under review) to exercise the driver.
import sys, json; sys.path.insert(0,'.')
from ref import *
from fractions import Fraction
def solve(a, d):
    # c from equations a(n)=sum c_i a(n-i), n=d+1..2d, exact
    M=[[Fraction(a[n-i-1]) for i in range(1,d+1)]+[Fraction(a[n-1])] for n in range(d+1,2*d+1)]
    for c in range(d):
        p=next(r for r in range(c,d) if M[r][c]!=0); M[c],M[p]=M[p],M[c]
        for r in range(d):
            if r!=c and M[r][c]!=0:
                f=M[r][c]/M[c][c]; M[r]=[x-f*y for x,y in zip(M[r],M[c])]
    return [M[i][d]/M[i][i] for i in range(d)]
out=[]
for t,P in TABLES.items():
    for k in (1,2,3):
        D=1<<(k+1); a=column(P,k,2*D+40)
        L=berlekamp_massey([x%P61 for x in a],P61)
        q=solve(a,L)
        if all(x.denominator==1 for x in q): out.append(dict(table=t,k=k,q=[int(x) for x in q]))
        else: print('nonintegral',t,k)
json.dump(out,open('selftest_claims.json','w'))
print([(c['table'],c['k'],len(c['q'])) for c in out])
