from config import entries
from tm import Problem, Strip
from lump import full_lump, seq
import time, pickle, os, sys
os.makedirs('mats', exist_ok=True)
for E in entries():
    t0 = time.time()
    fn = f"mats/{E['anum']}.pkl"
    P = Problem(E['edges'], E['maxdeg'], E['notri'], E['nocol'])
    st = Strip(P, E['width'])
    states, M, ui, v = st.build()
    u = [0]*len(states); u[ui] = 1
    D0 = len(states)
    Mq, uq, vq = full_lump(M, u, v)
    # sanity: same sequence for first 30 terms
    s1 = seq(M, u, v, 30); s2 = seq(Mq, uq, vq, 30)
    assert s1 == s2, E['anum']
    pickle.dump(dict(D0=D0, M=Mq, u=uq, v=vq), open(fn, 'wb'))
    print(E['anum'], E['kind'], 'w', E['width'], E['edges'], 'order', E['emp']['order'], 'onset', E['emp']['onset_n_gt'],
          'raw states', D0, 'lumped', len(Mq), 'nnz', sum(len(r) for r in Mq), 'maxw', max(max(r.values()) for r in Mq if r),
          f"{time.time()-t0:.1f}s", flush=True)
