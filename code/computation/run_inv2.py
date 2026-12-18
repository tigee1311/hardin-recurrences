import json, sys
from multiprocessing import Pool
import verify_all as V, big
def datacheck(t):
    S=V.parseS(t['S']); adj=V.adjkey(t['adjacency']); d=t.get('data_first30') or []
    A=[]; cache={}
    for s in range(2,8):
        for n in range(1,s):
            k=s-n
            if k not in cache: cache[k]=big.terms_lumped(k,S,adj,7)[0]
            A.append(cache[k][n-1])
    L=min(len(A),len(d)); return A[:L]==d[:L], L
def job(a):
    try: return big.run(*a)
    except Exception as e: return dict(err=repr(e), job=str(a[:5]))
if __name__=="__main__":
    inv=json.load(open(sys.argv[1])); outname=sys.argv[2]
    jobs=[]; dc={}
    for t in inv:
        try: S=V.parseS(t['S']); adj=V.adjkey(t['adjacency'])
        except Exception as e: dc[t['table']]='PARSE '+repr(e); continue
        dc[t['table']]=datacheck(t)
        for e in t['empirical']:
            if not e.get('order') or e['k']<2 or e['k']>7: continue
            jobs.append((t['table'],S,adj,e.get('kind','column'),e['k'],e['order'],e.get('n_gt'),None))
    print(json.dumps(dc),flush=True)
    jobs.sort(key=lambda j:j[4]); print(len(jobs),'jobs',flush=True)
    out=[]
    with Pool(3) as p:
        for r in p.imap_unordered(job,jobs):
            out.append(r); print(json.dumps({x:r[x] for x in r if x not in('q','first')}),flush=True)
            json.dump(out,open(outname,'w'))
