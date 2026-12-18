import json,sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from wref import *
recs=[r for r in json.load(open('/mnt/project-files/crack-attempt/night-2026-12-16/hardin/results_inv6.json')) if not r['unequal']]
out=[]
for r in recs:
    k,S,key=r['k'],r['S'],r['adj']; q=r['q']; n0=r['my_onset']; d=len(q)
    if d==0:
        # zero sequence: check by brute force that no n x k array (n<=12) qualifies
        offs=offsets(key); import itertools
        def bf(n):
            c=0
            for bits in range(1<<(n*k)):
                if bits&1: continue
                M=[[(bits>>(i*k+j))&1 for j in range(k)] for i in range(n)]
                if all(sum(1 for di,dj in offs if 0<=i+di<n and 0<=j+dj<k and M[i+di][j+dj]==M[i][j]) in S for i in range(n) for j in range(k)): c+=1
            return c
        ok=all(bf(n)==0 for n in range(1,13)) and all(v==0 for v in r['first'])
        o=dict(table=r['table'],kind=r['kind'],k=k,d=0,onset=n0,Dpp=0,PASS=ok,mutation_accepted=None,note='zero column, brute force n<=12'); out.append(o); print(o,flush=True); continue
    D,s,dd,w,x,g=build(k,S,key); Dp,s2,d2,w2,x2,g2,h=reduce_system(D,s,dd,w,x,g)
    st=max(n0,d+2); N=max(st+Dp+3,14)
    a=terms(Dp,s2,d2,w2,x2,g2,N)
    ok=all(bval(a,q,n)==0 for n in range(n0,N+1)) and a[:12]==r['first']
    qm=list(q); qm[0]+=1; mut=all(bval(a,qm,n)==0 for n in range(n0,N+1))
    o=dict(table=r['table'],kind=r['kind'],k=k,d=d,onset=n0,Dpp=int(Dp),PASS=ok,mutation_accepted=mut); out.append(o); print(o,flush=True)
json.dump(out,open('inv6_equal_results.json','w'))
