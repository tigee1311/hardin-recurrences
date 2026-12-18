import sys, json, time; sys.path.insert(0,'.')
from ref import *
recs=json.load(open('/mnt/project-files/crack-attempt/night-2026-12-16/hardin/results_new2_snap1.json'))
out=[]
for r in recs:
    if not r['unequal'] or r['kind']!='column': continue
    S=r['S']; adj=r['adj']; k=r['k']; q=[int(x) for x in r['q']]; onset=int(r['my_onset']); d=len(q)
    t0=time.time()
    try:
        A=Automaton(k,S,adj); D=A.build(); Dp=A.lump()
        N=max(d+2,onset)+Dp+5
        a=A.terms_lumped(N); af=A.terms_full(min(N,40)); assert af==a[:len(af)]
        ok,det=check_claim(a,q,onset,Dp)
        q1=list(q)
        mut=None
        if q: q1[0]+=1; mut=check_claim(a,q1,onset,Dp)[0]
    except Exception as e:
        ok,det,mut,D,Dp=None,repr(e),None,None,None
    rec=dict(table=r['table'],kind='column',k=k,d=d,onset=onset,D_full=D,D_lumped=Dp,PASS=ok,detail=det,mutation_accepted=mut,secs=round(time.time()-t0,2))
    out.append(rec); print(json.dumps(rec),flush=True)
json.dump(out,open('results_new2_u1.json','w'),indent=1)
print("PASS",sum(o['PASS'] is True for o in out),"FAIL",sum(o['PASS'] is False for o in out),"ERR",sum(o['PASS'] is None for o in out))
