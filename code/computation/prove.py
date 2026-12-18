# Rigorous proof of linear recurrences for columns of Hardin tables.
# Lemma: a(n) = u M^(n-2) f for n>=2 with M a DxD matrix. For any polynomial
# q, b(n) = a(n) - sum_{i=1..d} q_i a(n-i) is, for n >= d+2, of the form u M^(n-2-d) g,
# so b obeys the Cayley-Hamilton recurrence of M (order D) for n >= d+2.
# Hence b(n)=0 for D consecutive n starting at n0 >= d+2 implies b(n)=0 for all n>=n0.
import sys
from tm import terms

P1 = (1<<127)-1
P2 = (1<<89)-1

def bm(seq, p):
    # Berlekamp-Massey mod p. returns C with C[0]=1, s[n] + sum C[i] s[n-i] = 0
    C=[1]; B=[1]; L=0; m=1; b=1
    for n in range(len(seq)):
        d = seq[n]
        for i in range(1,L+1): d = (d + C[i]*seq[n-i]) % p
        if d==0: m+=1; continue
        coef = d*pow(b,p-2,p)%p
        T=C[:]
        if len(C)<len(B)+m: C=C+[0]*(len(B)+m-len(C))
        for i in range(len(B)): C[i+m]=(C[i+m]-coef*B[i])%p
        if 2*L<=n: L=n+1-L; B=T; b=d; m=1
        else: m+=1
    return C, L

def crt_sym(r1,r2):
    M=P1*P2
    x = (r1 + P1*((r2-r1)*pow(P1,-1,P2) % P2)) % M
    return x - M if x > M//2 else x

def find_and_prove(a, D, label=""):
    # a is list a(1..N); work on n>=2
    s = a[1:]
    C1,L1 = bm(s,P1); C2,L2 = bm(s,P2)
    assert L1==L2, (L1,L2)
    d = max(len(C1),len(C2))-1
    C1+= [0]*(d+1-len(C1)); C2+=[0]*(d+1-len(C2))
    C = [crt_sym(x,y) for x,y in zip(C1,C2)]
    while len(C)>1 and C[-1]==0: C.pop()
    d = len(C)-1
    q = [-c for c in C[1:]]          # a(n) = sum q_i a(n-i)
    def b(n): return a[n-1] - sum(q[i-1]*a[n-1-i] for i in range(1,d+1))
    N = len(a)
    n0 = d+2
    need = n0 + D
    assert N >= need+5, (N, need)
    ok = all(b(n)==0 for n in range(n0+ (L1-d), n0+(L1-d)+D))
    # find true onset: last n with b(n)!=0
    start = n0 + (L1-d)
    bad = [n for n in range(d+2, start) if b(n)!=0]
    onset = (max(bad)+1) if bad else d+2
    # confirm the D-window from onset as well
    ok2 = all(b(n)==0 for n in range(onset, onset+D))
    return dict(order=d, L=L1, q=q, onset=onset, proved=ok and ok2, D=D)

if __name__=="__main__":
    k=int(sys.argv[1]); S=set(map(int,sys.argv[2].split(','))); adj=sys.argv[3]
    _,D = terms(k,S,adj,3)
    a,D = terms(k,S,adj,3*D+60)
    r = find_and_prove(a,D)
    print(k, sorted(S), adj, "states",D, "order",r['order'], "LFSR len",r['L'], "holds for n>=",r['onset'], "PROVED" if r['proved'] else "FAIL")
    print("q =", r['q'])
