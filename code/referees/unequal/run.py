import sys, json, time; sys.path.insert(0,'.')
from ref import *
recs=json.load(open('/mnt/project-files/crack-attempt/night-2026-12-16/hardin/results_unequal.json'))
TABLES = {'A316808':([0,1,2,3,4,5,6],'king'),'A318214':([1,2,4,5],'hva'),'A303727':([0,1,2,3],'king'),
          'A317525':([0,1,2,3,4,5,6,8],'king'),'A317517':([0,1,2,3,4,5,6,7],'king')}
out=[]
cache={}
for r in recs:
    t0=time.time()
    S,adj=TABLES[r['table']]
    assert sorted(r['S'])==sorted(S) and r['adj']==adj, ("S/adj mismatch with problem statement", r['table'])
    k=r['k']; q=[int(x) for x in r['q']]; onset=int(r['my_onset']); d=len(q)
    assert d==r['my_order']
    key=(r['table'],k)
    A=Automaton(k,S,adj); D=A.build(); Dp=A.lump()
    N=max(d+2,onset)+Dp+5
    a=A.terms_lumped(N)
    af=A.terms_full(min(N,45))
    assert af==a[:len(af)], "full vs lumped mismatch"
    ok,det=check_claim(a,q,onset,Dp)
    mino=onset_minimal(a,q,onset)
    # mutations
    muts={}
    q1=list(q); q1[0]+=1; muts['q[0]+1']=check_claim(a,q1,onset,Dp)[0]
    q2=list(q); q2[-1]-=1; muts['q[-1]-1']=check_claim(a,q2,onset,Dp)[0]
    muts['onset-1']=check_claim(a,q,onset-1,Dp)[0]
    rec=dict(table=r['table'],k=k,d=d,onset=onset,D_full=D,D_lumped=Dp,claimed_states=r.get('states'),
             claimed_lumped=r.get('lumped'),PASS=ok,detail=det,onset_check=mino,
             mutations_accepted=muts,a_first=a[1:9],secs=round(time.time()-t0,2))
    out.append(rec)
    print(r['table'],k,'d=',d,'onset=',onset,'D=',D,'Dp=',Dp,'PASS' if ok else 'FAIL',det,'|',mino,'| mut accepted:',muts,f'{rec["secs"]}s',flush=True)
json.dump(out,open('results.json','w'),indent=1)
print("PASS",sum(o['PASS'] for o in out),"FAIL",sum(not o['PASS'] for o in out))
