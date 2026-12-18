# Second check of the new (unstated) recurrences using the referee's independently written
# transfer matrix (referee/tm.py + referee/lump.py), not link.py.
import sys, json, time
import os; R=os.path.abspath('referee'); sys.path.insert(0,R); os.chdir(R)
from config import entries
from tm import Problem, Strip
from lump import full_lump, seq
mine={r['anum']:r for r in json.load(open('../results.json'))}
out=[]
for E in entries(all_entries=True):
    r=mine.get(E['anum'])
    if not r or 'stated_order' in r or r.get('skipped') or not r.get('min_proved'): continue
    t0=time.time()
    P=Problem(E['edges'],E['maxdeg'],E['notri'],E['nocol']); st=Strip(P,E['width'])
    states,M,ui,v=st.build(); u=[0]*len(states); u[ui]=1
    Mq,uq,vq=full_lump(M,u,v); D=len(Mq)
    q=r['q']; d=len(q)
    n0=max(d+2, r['min_onset_mine'])
    a=seq(Mq,uq,vq,n0+D+5)
    b=lambda n: a[n-1]-sum(q[i-1]*a[n-1-i] for i in range(1,d+1))
    ok=all(b(n)==0 for n in range(n0,n0+D))
    first=(a[:len(E['first12'])]==E['first12']) if E['first12'] else None
    rec=dict(anum=E['anum'],kind=E['kind'],width=E['width'],order=d,holds_from_n=n0,referee_states=len(states),referee_lumped=D,proved=ok,data_ok=first,secs=round(time.time()-t0,1))
    print(json.dumps(rec),flush=True); out.append(rec)
json.dump(out,open('../new_recheck.json','w'),indent=1)
