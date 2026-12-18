# Transfer matrix for Hardin's "(n+1)X(k+1) 0..1 arrays with each 2X2 subblock having clockwise pattern P".
# Clockwise pattern of block [[a,b],[d,c]] read a b c d (TL,TR,BR,BL); a pattern class = all 4 rotations.
# a(n) = number of (n+1) x (k+1) arrays = 1^T M^n 1, M[r][r'] = 1 iff rows r (above) r' (below) compatible.
import sys, json, time
sys.path.insert(0,'/mnt/project-files/crack-attempt/night-2026-12-16/hardin')
sys.path.insert(0,'/mnt/project-files/crack-attempt/shift-2026-12-16-13/matching')
from verify_all import check_rec
from prove_link import minrec, lump

def classes(pats):
    S=set()
    for p in pats:
        s=p
        for _ in range(4):
            S.add(s); s=s[1:]+s[0]
    return S

def build(pats,k):
    w=k+1; ok=classes(pats)
    states=list(range(1<<w)); M=[]
    bit=lambda r,j:(r>>j)&1
    for r in states:
        row={}
        for r2 in states:
            good=True
            for j in range(w-1):
                s='%d%d%d%d'%(bit(r,j),bit(r,j+1),bit(r2,j+1),bit(r2,j))
                if s not in ok: good=False;break
            if good: row[r2]=1
        M.append(row)
    return states,M

def seq(pats,k,N,dolump=True):
    states,M=build(pats,k)
    D0=len(states)
    # a(n) = u M^(n-1) f with u = 1^T M, f = 1. Lump on f (all ones) forward classes: use lump with F=all ones
    # Represent via start vector v = 1^T M (row vector) evolving v <- v M ; a(n) = v.f.
    F=[1]*D0
    if dolump:
        # lump uses class key = (F[i], aggregated transitions into classes) -> right-lumpable: M f-classes preserved
        cls0,Mp,Fp=lump(states,M,F)
        # need start vector in lumped coordinates: u = 1^T M; lumped right-lumping: a(n)=u M^(n-1) f equals
        # sum over classes of (sum_{i in class} u_i) * (Mp^(n-1) Fp)_class ; we recompute class map
        cls=_classes(states,M,F)
        Dp=len(Mp)
        u=[0]*Dp
        for i in range(D0):
            for j,c in M[i].items(): u[cls[j]]+=c
        Mu,Fu=Mp,Fp
    else:
        u=[0]*D0
        for i in range(D0):
            for j,c in M[i].items(): u[j]+=c
        Mu,Fu=M,F; Dp=D0
    # compute a(n)=u Mu^(n-1) Fu  by evolving column vector x = Mu^(n-1) Fu
    x=Fu[:]; a=[]
    for n in range(1,N+1):
        a.append(sum(u[i]*x[i] for i in range(Dp)))
        x=[sum(c*x[j] for j,c in Mu[i].items()) for i in range(Dp)]
    return a,D0,Dp

def _classes(states,M,F):
    D=len(states); cls=[F[i] for i in range(D)]
    while True:
        ids={}; c2=[]
        for i in range(D):
            agg={}
            for j,c in M[i].items(): agg[cls[j]]=agg.get(cls[j],0)+c
            key=(cls[i],tuple(sorted(agg.items())))
            if key not in ids: ids[key]=len(ids)
            c2.append(ids[key])
        if len(set(c2))==len(set(cls)): cls=c2; break
        cls=c2
    ren={}
    for x in cls:
        if x not in ren: ren[x]=len(ren)
    return [ren[x] for x in cls]
