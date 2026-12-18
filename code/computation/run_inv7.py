import json, sys, time
from multiprocessing import Pool
import tm, big, uneq, verify_all as V
def T(unequal,k,S,key,N):
    return (uneq.terms_u if unequal else big.terms_lumped)(k,S,key,N)
def job(a):
    table,unequal,S,adj,kind,k,order,n_gt,coeffs=a
    t0=time.time(); key=adj if kind=='column' else adj+'T'
    _,D,nc=T(unequal,k,S,key,3)
    seq,_,_=T(unequal,k,S,key,3*nc+400)
    q,L=V.minrec(seq); n0,onset=V.check_rec(seq,q,nc)
    st_on=(n_gt+1) if n_gt is not None else order+1
    r=dict(table=table,unequal=unequal,kind=kind,k=k,S=sorted(S),adj=key,states=D,lumped=nc,my_order=len(q),my_onset=onset,
           proved=n0 is not None,proved_from=n0,stated_order=order,stated_n_gt=n_gt,order_match=order==len(q),
           onset_match=onset==st_on,q=q,first=seq[:12])
    if coeffs:
        r['coeff_match']=list(coeffs)==q
    r['secs']=round(time.time()-t0,1); return r
if __name__=="__main__":
    inv=json.load(open('inventory7.json')); jobs=[]; dc={}
    for t in inv:
        S=V.parseS(t['S']); adj=V.adjkey(t['adjacency']); u=bool(t.get('unequal'))
        cache={}
        def tv(n,k):
            if k not in cache: cache[k]=T(u,k,S,adj,8)[0]
            return cache[k][n-1]
        A=[];B=[]
        for s in range(2,8):
            for n in range(1,s):
                kk=s-n; A.append(tv(n,kk)); B.append(tv(kk,n))
        d=t['data_first30']; L=min(21,len(d))
        dc[t['table']]=dict(adj=adj,unequal=u,n_rising=A[:L]==d[:L],k_rising=B[:L]==d[:L])
        print(t['table'],dc[t['table']],flush=True)
        for e in [e for e in t['empirical'] if e.get('kind') in ('column','row') and isinstance(e.get('k'),int) and e.get('order')]:
            jobs.append((t['table'],u,S,adj,e['kind'],e['k'],e['order'],e.get('n_gt'),e.get('coeffs')))
    json.dump(dc,open('datacheck_inv7.json','w'))
    jobs.sort(key=lambda j:j[5])
    out=[]
    with Pool(4) as p:
        for r in p.imap_unordered(job,jobs):
            out.append(r); print(json.dumps({x:r[x] for x in r if x not in('q','first')}),flush=True)
            json.dump(out,open('results_inv7.json','w'))
