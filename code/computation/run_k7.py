import json
from multiprocessing import Pool
import verify_all as V, big
def job(a):
    try: return big.run(*a)
    except Exception as e: return dict(err=repr(e), job=str(a[:5]))
if __name__=="__main__":
    jobs=[]
    for f in ['inventory.json','inventory2.json']:
        for t in json.load(open(f)):
            S=V.parseS(t['S']); adj=V.adjkey(t['adjacency'])
            for e in t['empirical']:
                kind=e.get('row_or_col',e.get('kind','column'))
                if e.get('order') and e['k']==7:
                    jobs.append((t['table'],S,adj,kind,7,e['order'],e.get('n_gt'),None))
    jobs.sort(key=lambda j:j[5])
    print(len(jobs),'jobs',flush=True)
    out=[]
    with Pool(4) as p:
        for r in p.imap_unordered(job,jobs):
            out.append(r); print(json.dumps({x:r[x] for x in r if x not in('q','first')}),flush=True)
            json.dump(out,open('results_k7.json','w'))
