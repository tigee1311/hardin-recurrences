import json, sys
from multiprocessing import Pool
import verify_all as V, big
def job(a): 
    try: return big.run(*a)
    except Exception as e: return dict(err=repr(e), job=str(a[:5]))
if __name__=="__main__":
    inv=json.load(open('inventory.json'))
    jobs=[]
    for t in inv:
        S=V.parseS(t['S']); adj=V.adjkey(t['adjacency'])
        sym = adj in ('hva','hv','king','hda') and t['table']!='A303456'
        stated={}
        for e in t['empirical']:
            if e.get('order'): stated[(e.get('row_or_col','column'),e['k'])]=e
        cmap={c['k']:c for c in t.get('columns',[])}
        kinds=['column'] if (adj in ('hva','hv','king')) else ['column','row']
        for kind in kinds:
            for k in range(2,8):
                e=stated.get((kind,k))
                if e and k<=5: continue      # done in results_k5
                co=cmap.get(k,{}).get('coeffs') if (kind=='column' and e) else None
                jobs.append((t['table'],S,adj,kind,k,e['order'] if e else None,e.get('n_gt') if e else None,co))
    jobs.sort(key=lambda j:j[4])
    print(len(jobs),'jobs',flush=True)
    out=[]
    with Pool(4) as p:
        for r in p.imap_unordered(job,jobs):
            out.append(r); print(json.dumps({x:r[x] for x in r if x not in('q','first')}),flush=True)
            json.dump(out,open('results_big.json','w'))
