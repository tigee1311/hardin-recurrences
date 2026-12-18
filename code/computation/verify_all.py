import json, sys, time
from multiprocessing import Pool
import tm
from prove import bm, crt_sym, P1, P2

tm.ADJ['ha']  = [(0,-1),(0,1),(-1,1),(1,-1)]
tm.ADJ['hda'] = [(0,-1),(0,1),(-1,-1),(1,1),(-1,1),(1,-1)]
def transpose(key):
    nk = key+'T'
    tm.ADJ[nk] = [(dj,di) for di,dj in tm.ADJ[key]]
    return nk
for k0 in list(tm.ADJ): transpose(k0)

def adjkey(phrase):
    p = phrase.lower()
    if 'king' in p: return 'king'
    if 'vertically' in p and 'antidiag' in p: return 'hva'
    import re
    if re.search(r'(?<!anti)diagonally', p) and 'antidiag' in p and 'vertically' not in p:
        return 'hda'
    if 'antidiag' in p: return 'ha'
    if 'vertically' in p: return 'hv'
    raise ValueError(phrase)

def parseS(s):
    return set(int(x) for x in s.replace('or',',').split(',') if x.strip())

def minrec(a):
    """a = [a(1),...]. returns (q, onset, proved, D-window info)."""
    s = a[1:]
    C1,L1 = bm(s,P1); C2,L2 = bm(s,P2)
    assert L1==L2
    d = max(len(C1),len(C2))-1
    C1+=[0]*(d+1-len(C1)); C2+=[0]*(d+1-len(C2))
    C=[crt_sym(x,y) for x,y in zip(C1,C2)]
    while len(C)>1 and C[-1]==0: C.pop()
    q=[-c for c in C[1:]]; d=len(q)
    return q, L1

def check_rec(a, q, D):
    """returns (proved_from, onset): proved_from is the n0 from which the lemma proves validity
       (None if the D-window test fails); onset = least n0 >= d+1 such that it holds for all n>=n0."""
    d=len(q); N=len(a)
    def b(n): return a[n-1]-sum(q[i-1]*a[n-1-i] for i in range(1,d+1))
    # last failing n within computed range
    fails=[n for n in range(d+1,N+1) if b(n)!=0]
    onset = (max(fails)+1) if fails else d+1
    n0 = max(onset, d+2)
    if n0+D > N: return None, onset
    ok = all(b(n)==0 for n in range(n0, n0+D))
    return (n0 if ok else None), onset

def job(args):
    table, S, adj, kind, k, order, n_gt, coeffs = args
    t0=time.time()
    key = adj if kind=='column' else adj+'T'
    _,D = tm.terms(k,S,key,3)
    N = 3*D+80
    a,_ = tm.terms(k,S,key,N)
    q,L = minrec(a)
    n0, onset = check_rec(a,q,D)
    res = dict(table=table, kind=kind, k=k, S=sorted(S), adj=key, states=D, my_order=len(q), my_onset=onset,
               proved=(n0 is not None), proved_from=n0, stated_order=order, stated_n_gt=n_gt, first=a[:12], q=q)
    # compare
    st_onset = (n_gt+1) if n_gt is not None else (order+1 if order else None)
    res['order_match'] = (order==len(q))
    res['onset_match'] = (st_onset==onset)
    if coeffs:
        res['coeff_match'] = (list(coeffs)==q)
        # also directly test stated recurrence (proved for n >= max(st_onset,d+2) by the lemma)
        if len(coeffs)>0:
            n1, ons2 = check_rec(a, list(coeffs), D)
            res['stated_rec_proved_from']=n1; res['stated_rec_onset']=ons2
    res['secs']=round(time.time()-t0,1)
    return res

_cache={}
def table_value(S,key,n,k):
    ck=(tuple(sorted(S)),key,k)
    if ck not in _cache:
        _cache[ck]=tm.terms(k,S,key,8)[0] if k<=4 else None
    if _cache[ck] is None: return tm.brute(n,k,S,key)
    return _cache[ck][n-1]

if __name__=="__main__":
    KMAX=int(sys.argv[1]) if len(sys.argv)>1 else 5
    inv=json.load(open('inventory.json'))
    jobs=[]; datacheck={}
    for t in inv:
        S=parseS(t['S']); adj=adjkey(t['adjacency'])
        # data check: antidiagonal reading both ways
        data=t.get('data_first30') or []
        A=[];B=[]
        for s in range(2,8):
            for n in range(1,s):
                kk=s-n
                A.append(table_value(S,adj,n,kk))   # T(n,k) with n rising
                B.append(table_value(S,adj,kk,n))
        L=min(len(A),len(data))
        datacheck[t['table']]=dict(n_rising=(A[:L]==data[:L]), k_rising=(B[:L]==data[:L]), L=L)
        cmap={c['k']:c for c in t.get('columns',[])}
        for e in t['empirical']:
            if not e.get('order'): continue
            kind=e.get('row_or_col','column'); k=e['k']
            if k<2 or k>KMAX: continue
            co=None
            c=cmap.get(k)
            if c and kind=='column': co=c.get('coeffs')
            jobs.append((t['table'],S,adj,kind,k,e['order'],e.get('n_gt'),co))
    print(json.dumps(datacheck),flush=True)
    with Pool(4) as p:
        out=[]
        for r in p.imap_unordered(job, jobs):
            out.append(r)
            print(json.dumps({x:r[x] for x in r if x not in('q','first')}),flush=True)
            json.dump(out,open(f'results_k{KMAX}.json','w'))

# adaptive version: CRT over growing set of primes until the lifted integer
# coefficients stabilise (the exact verification afterwards is the actual proof).
def minrec(a):
    import sympy
    s=a[1:]
    primes=[]; p=(1<<127)
    rems=[]; Lref=None; prev=None
    while True:
        p=sympy.nextprime(p); primes.append(p)
        C,L=bm(s,p)
        if Lref is None: Lref=L
        if L!=Lref:   # unlucky prime: restart conservatively with the larger L
            if L<Lref: primes.pop(); continue
            primes=[p]; rems=[]; Lref=L
        rems.append(C)
        d=max(len(c) for c in rems)-1
        M=1; X=[0]*(d+1)
        for c,pp in zip(rems,primes):
            c=c+[0]*(d+1-len(c))
            # CRT combine X mod M with c mod pp
            inv=pow(M,-1,pp)
            X=[x+M*(((ci-x)*inv)%pp) for x,ci in zip(X,c)]
            M*=pp
        Xs=[x-M if x>M//2 else x for x in X]
        while len(Xs)>1 and Xs[-1]==0: Xs.pop()
        if Xs==prev: break
        prev=Xs
    q=[-c for c in Xs[1:]]
    return q, Lref
