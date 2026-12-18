import json,sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from wref import *
recs=[r for r in json.load(open('/mnt/project-files/crack-attempt/night-2026-12-16/hardin/results_inv3.json')) if r['table']=='A303314']
out=[]
for r in recs:
    k,S,key=r['k'],r['S'],r['adj']; q=r['q']; n0=r['my_onset']; d=len(q)
    D,s,dd,w,x,g=build(k,S,key); Dp,s2,d2,w2,x2,g2,h=reduce_system(D,s,dd,w,x,g)
    st=max(n0,d+2); N=max(st+Dp+3,14)
    a=terms(Dp,s2,d2,w2,x2,g2,N)
    ok=all(bval(a,q,n)==0 for n in range(n0,N+1)) and a[:12]==r['first']
    qm=list(q); qm[0]+=1; mut=all(bval(a,qm,n)==0 for n in range(n0,N+1))
    o=dict(table='A303314',kind=r['kind'],k=k,d=d,onset=n0,Dpp=int(Dp),PASS=ok,mutation_accepted=mut); out.append(o); print(o,flush=True)
json.dump(out,open('a303314_results.json','w'))
