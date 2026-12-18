# Redundant checks: recurrence to n=300 directly; middle-coefficient mutation for every record.
import sys, json; sys.path.insert(0,'.')
from ref import *
recs=json.load(open('/mnt/project-files/crack-attempt/night-2026-12-16/hardin/results_unequal.json'))
bad=0; acc=0
for r in recs:
    A=Automaton(r['k'],r['S'],r['adj']); A.build(); A.lump()
    a=A.terms_lumped(300); q=[int(x) for x in r['q']]; d=len(q)
    ok=all(a[n]==sum(q[i]*a[n-1-i] for i in range(d)) for n in range(r['my_onset'],301))
    bad+= not ok
    qm=list(q); qm[d//2]+=1
    acc+= check_claim(a,qm,r['my_onset'],A.Dp)[0]
    print(r['table'],r['k'],'holds to n=300:',ok)
print('records failing direct check to 300:',bad,'| middle-coef mutations accepted:',acc)
