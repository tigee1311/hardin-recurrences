import json, sys, time, re
sys.path.insert(0,'.')
import cw
from verify_all import check_rec
from prove_link import minrec
from multiprocessing import Pool

def job(args):
    tab,pats,anum,k,stated_order,coeffs,first,Ftxt=args
    t0=time.time()
    _,D0,Dp=cw.seq(pats,k,2)
    N=2*Dp+80
    a,_,_=cw.seq(pats,k,N)
    data_ok = a[:len(first)]==first if first else None
    q,L=minrec(a)
    n0,onset=check_rec(a,q,Dp)
    r=dict(table=tab,anum=anum,k=k,patterns=pats,states=D0,lumped=Dp,data_ok=data_ok,nterms_checked=len(first or []),
           min_order=len(q),min_onset=onset,min_proved=n0 is not None,q=q,stated_order=stated_order,F=Ftxt)
    if coeffs:
        m0,on2=check_rec(a,coeffs,Dp)
        r.update(stated_coeffs_proved=m0 is not None,stated_true_onset=on2,stated_equals_min=(coeffs==q))
    if stated_order:
        r['stated_order_is_min']= (stated_order==len(q))
        r['onset_ok_default']= onset<=stated_order+1   # holds for all n > order (Hardin's default)
    r['secs']=round(time.time()-t0,1)
    return r

if __name__=="__main__":
    inv=json.load(open('../inventory.json'))
    jobs=[]
    for t in inv:
        for m in t['members']:
            w=m.get('which','')
            mm=re.match(r'k=(\d+)',w)
            if not mm: continue
            k=int(mm.group(1))
            jobs.append((t['anum'],t['patterns'],m['anum'],k,m.get('order'),m.get('coeffs'),m.get('terms'),m.get('F')))
        # also k=1 for A259427 (no member) and k=8,9 new
        have={j[3] for j in jobs if j[0]==t['anum']}
        for k in range(1,10):
            if k not in have: jobs.append((t['anum'],t['patterns'],None,k,None,None,None,None))
    jobs.sort(key=lambda j:j[3])
    out=[]
    with Pool(4) as p:
        for r in p.imap_unordered(job,jobs):
            out.append(r); print(json.dumps({x:r[x] for x in r if x not in('q','F','patterns')}),flush=True)
            json.dump(out,open('results.json','w'))
