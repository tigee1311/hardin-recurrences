# Recurrences for columns 2..6 that the table page does not state (inventories 3..8).
import json, time, sys
from multiprocessing import Pool
import big, uneq, verify_all as V
def T(u,k,S,key,N): return (uneq.terms_u if u else big.terms_lumped)(k,S,key,N)
def job(a):
    table,u,S,adj,k=a; t0=time.time()
    _,D,nc=T(u,k,S,adj,3)
    if nc>2500: return dict(table=table,k=k,skipped=True,lumped=nc)
    seq,_,_=T(u,k,S,adj,3*nc+400)
    q,L=V.minrec(seq); n0,onset=V.check_rec(seq,q,nc)
    return dict(table=table,unequal=u,kind='column',k=k,S=sorted(S),adj=adj,states=D,lumped=nc,my_order=len(q),my_onset=onset,
                proved=n0 is not None,proved_from=n0,stated_order=None,stated_n_gt=None,q=q,first=seq[:12],secs=round(time.time()-t0,1))
if __name__=="__main__":
    jobs=[]
    for i in range(3,9):
        for t in json.load(open(f'inventory{i}.json')):
            S=V.parseS(t['S']); adj=V.adjkey(t['adjacency']); u=bool(t.get('unequal'))
            have={e['k'] for e in t['empirical'] if e.get('kind')=='column' and isinstance(e.get('k'),int)}
            for k in range(2,7):
                if k not in have: jobs.append((t['table'],u,S,adj,k))
    print(len(jobs),flush=True)
    jobs.sort(key=lambda j:j[4]); out=[]
    with Pool(4) as p:
        for r in p.imap_unordered(job,jobs):
            out.append(r); print(json.dumps({x:r[x] for x in r if x not in('q','first')}),flush=True)
            json.dump(out,open('results_new2.json','w'))
