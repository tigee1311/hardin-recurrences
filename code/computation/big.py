# Widths 6-7: same proof, but the automaton is first reduced by exact lumping
# (states merged when they have the same final weight and the same number of
# successors in every class; then M^n f is constant on classes, so
# a(n) = u' M'^(n-2) f' exactly, and D' = #classes bounds the recurrence order).
import sys, json, time
import tm, verify_all as V
from prove import bm, crt_sym, P1, P2

def okrows(k,S,adj):
    A = tm.ADJ[adj]; R=1<<k
    # precompute neighbour-equal counts by components: contribution from above, same, below
    def contrib(cur, other, di):
        out=[]
        for j in range(k):
            v=(cur>>j)&1; c=0
            for a,dj in A:
                if a!=di: continue
                jj=j+dj
                if other is None or jj<0 or jj>=k: continue
                if ((other>>jj)&1)==v: c+=1
            out.append(c)
        return out
    same=[contrib(c,c,0) for c in range(R)]
    up={}; 
    upc=[[contrib(c,p,-1) for p in range(R)] for c in range(R)]
    dnc=[[contrib(c,d,1) for d in range(R)] for c in range(R)]
    return same, upc, dnc

def build_lumped(k,S,adj):
    R=1<<k; same,upc,dnc=okrows(k,S,adj)
    Sset=set(S)
    zero=[0]*k
    def ok(p,c,d):
        s=same[c]; u=upc[c][p] if p is not None else zero; w=dnc[c][d] if d is not None else zero
        for j in range(k):
            if s[j]+u[j]+w[j] not in Sset: return False
        return True
    start=[(a,b) for a in range(R) if a&1==0 for b in range(R) if ok(None,a,b)]
    a1=sum(1 for a in range(R) if a&1==0 and ok(None,a,None))
    seen=set(start); stack=list(start); trans={}
    while stack:
        p,c=stack.pop()
        nx=[(c,d) for d in range(R) if ok(p,c,d)]
        trans[(p,c)]=nx
        for s in nx:
            if s not in seen: seen.add(s); stack.append(s)
    states=sorted(seen); idx={s:i for i,s in enumerate(states)}
    T=[[idx[t] for t in trans[s]] for s in states]
    fin=[1 if ok(p,c,None) else 0 for (p,c) in states]
    D=len(states)
    if D==0: return a1,[],[],[],0,0
    cls=fin[:]
    while True:
        sig={}
        new=[]
        for i in range(D):
            cnt={}
            for t in T[i]: cnt[cls[t]]=cnt.get(cls[t],0)+1
            key=(cls[i],tuple(sorted(cnt.items())))
            if key not in sig: sig[key]=len(sig)
            new.append(sig[key])
        if len(sig)==len(set(cls)): cls=new; break
        cls=new
    nc=max(cls)+1
    Mp=[dict() for _ in range(nc)]; done=[False]*nc; fp=[0]*nc
    for i in range(D):
        c=cls[i]
        if done[c]: continue
        done[c]=True; fp[c]=fin[i]
        for t in T[i]: Mp[c][cls[t]]=Mp[c].get(cls[t],0)+1
    u=[0]*nc
    for s in start: u[cls[idx[s]]]+=1
    return a1,u,[list(m.items()) for m in Mp],fp,D,nc

def terms_lumped(k,S,adj,N):
    a1,u,Mp,fp,D,nc=build_lumped(k,S,adj)
    out=[a1]; v=u
    for n in range(2,N+1):
        out.append(sum(x*f for x,f in zip(v,fp)))
        if n==N: break
        w=[0]*nc
        for i,x in enumerate(v):
            if x:
                for t,m in Mp[i]: w[t]+=x*m
        v=w
    return out,D,nc

def run(table,S,adj,kind,k,order,n_gt,coeffs):
    t0=time.time()
    key=adj if kind=='column' else adj+'T'
    _,D,nc=terms_lumped(k,S,key,3)
    a,_,_=terms_lumped(k,S,key,3*nc+400)
    q,L=V.minrec(a)
    n0,onset=V.check_rec(a,q,nc)
    st_on=(n_gt+1) if n_gt is not None else ((order+1) if order else None)
    r=dict(table=table,kind=kind,k=k,S=sorted(S),adj=key,states=D,lumped=nc,my_order=len(q),my_onset=onset,
           proved=n0 is not None,proved_from=n0,stated_order=order,stated_n_gt=n_gt,
           order_match=(order==len(q)) if order else None, onset_match=(st_on==onset) if order else None,
           first=a[:12],q=q,secs=round(time.time()-t0,1))
    if coeffs: r['coeff_match']=(list(coeffs)==q)
    return r

if __name__=="__main__":
    k=int(sys.argv[1]); S=set(map(int,sys.argv[2].split(','))); adj=sys.argv[3]
    t=time.time(); _,D,nc=terms_lumped(k,S,adj,3); print(k,S,adj,'states',D,'lumped',nc, round(time.time()-t,1),'s')
