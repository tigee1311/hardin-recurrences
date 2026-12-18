# Prove stated "Empirical" recurrences of Hardin's linking tables (and find recurrences for
# columns with none stated). Lemma (as Dec 16 night, prove.py): if a(n) = u M'^(n-1) f for n>=1
# with M' of size D, then b(n) = a(n) - sum q_i a(n-i) obeys M's Cayley-Hamilton recurrence for
# n >= d+1, so b(n)=0 for D consecutive n >= d+2 gives b(n)=0 for all later n.
import json, sys, time
sys.path.insert(0,'/mnt/project-files/crack-attempt/night-2026-12-16/hardin')
from multiprocessing import Pool
import link
from verify_all import check_rec, bm
import sympy
def minrec(a,nprimes=60):
    s=a[1:]; p=1<<127; rems=[]; ps=[]; L0=None
    prev=None
    while len(ps)<nprimes:
        p=sympy.nextprime(p); C,L=bm(s,p)
        if L0 is None or L>L0: L0=L; rems=[]; ps=[]; prev=None
        if L<L0: continue
        rems.append(C); ps.append(p)
        if len(ps)>=4:
            X=_lift(rems,ps)
            if X==prev: break
            prev=X
    X=_lift(rems,ps)
    return [-c for c in X[1:]], L0
def _lift(rems,ps):
    d=max(len(c) for c in rems)-1; M=1; X=[0]*(d+1)
    for c,pp in zip(rems,ps):
        c=c+[0]*(d+1-len(c)); inv=pow(M,-1,pp)
        X=[x+M*(((ci-x)*inv)%pp) for x,ci in zip(X,c)]; M*=pp
    X=[x-M if x>M//2 else x for x in X]
    while len(X)>1 and X[-1]==0: X.pop()
    return X

def lump(states,M,F):
    D=len(states)
    cls=[F[i] for i in range(D)]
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
    # renumber
    ren={}; 
    for x in cls:
        if x not in ren: ren[x]=len(ren)
    cls=[ren[x] for x in cls]; Dp=len(ren)
    rep=[None]*Dp
    for i in range(D):
        if rep[cls[i]] is None: rep[cls[i]]=i
    Mp=[]; Fp=[]
    for c in range(Dp):
        i=rep[c]; row={}
        for j,v in M[i].items(): row[cls[j]]=row.get(cls[j],0)+v
        Mp.append(row); Fp.append(F[i])
    return cls[0],Mp,Fp

def seq(fam,k,N):
    states,M,F=link.build(fam,k)
    s0,Mp,Fp=lump(states,M,F)
    D=len(Mp); v=[0]*D; v[s0]=1; a=[]
    for n in range(1,N+1):
        a.append(sum(v[i]*Fp[i] for i in range(D) if v[i]))
        if n==N: break
        w=[0]*D
        for i in range(D):
            vi=v[i]
            if vi:
                for j,c in Mp[i].items(): w[j]+=vi*c
        v=w
    return a,len(states),D

def job(rec):
    t0=time.time()
    tab,anum,kind,k,off,first12,emp=rec
    fam=link.fam_for(tab,kind)
    _,S,D=seq(fam,k,2)
    if D>CAP: return dict(anum=anum,table=tab,kind=kind,k=k,states=S,lumped=D,skipped=True)
    order=emp['order'] if emp else 0
    N=2*D+60
    a,_,_=seq(fam,k,N)
    oeis=([1] if off==0 else [])+a      # OEIS-indexed list starting at index off (0 or 1)
    data_ok = oeis[:len(first12)]==first12 if first12 else None
    q,L=minrec(a)
    n0,onset=check_rec(a,q,D)
    r=dict(anum=anum,table=tab,kind=kind,k=k,offset=off,states=S,lumped=D,data_ok=data_ok,
           min_order=len(q),min_onset_mine=onset,min_proved=n0 is not None,q=q)
    if emp and emp.get('coeffs'):
        qs=emp['coeffs']; d=len(qs)
        m0,on2=check_rec(a,qs,D)
        # stated onset in OEIS indexing: holds for n > onset_n_gt (or n > off-1+d)
        def bO(n): return oeis[n-off]-sum(qs[i-1]*oeis[n-i-off] for i in range(1,d+1))
        fails=[n for n in range(off+d,off+len(oeis)) if bO(n)!=0]
        true_onset_gt=(max(fails) if fails else off+d-1)
        stated_gt=emp.get('onset_n_gt')
        if stated_gt is None: stated_gt=off+d-1
        r.update(stated_order=d,stated_proved=m0 is not None,stated_true_onset_gt=true_onset_gt,
                 stated_onset_gt=stated_gt,stated_onset_ok=true_onset_gt<=stated_gt,
                 stated_is_minimal=(len(q)==d))
    r['secs']=round(time.time()-t0,1); r['first']=oeis[:14]
    return r

CAP=int(sys.argv[1]) if len(sys.argv)>1 else 1500
if __name__=="__main__":
    inv=json.load(open('inventory.json'))
    jobs=[]
    for t in inv:
        if t['table'] not in link.FAMS: continue
        for c in t['columns']:
            if c.get('external') or c['kind'] not in('column','row'): continue
            if not c['anum'].startswith('A2206') and not c['anum'].startswith('A2207') and not c['anum'].startswith('A2205'): continue
            off=int(str(c['offset']).split(',')[0]) if c.get('offset') else 1
            jobs.append((t['table'],c['anum'],c['kind'],c['k'],off,c.get('first12'),c.get('empirical')))
    done=set()
    try:
        out=json.load(open('results.json')); done={r['anum'] for r in out if not r.get('skipped') and (r.get('min_proved') or 'stated_order' in r)}
        out=[r for r in out if r['anum'] in done]
    except Exception: out=[]
    jobs=[j for j in jobs if j[1] not in done]
    print(len(jobs),'jobs',flush=True)
    with Pool(3) as p:
        for r in p.imap_unordered(job,jobs):
            out.append(r); print(json.dumps({x:r[x] for x in r if x not in('q','first')}),flush=True)
            json.dump(out,open('results.json','w'))
