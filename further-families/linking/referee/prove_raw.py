"""Second, lumping-free proof: repeat the Cayley-Hamilton argument with the raw (unlumped)
row transfer matrix, whose size is the number of reachable row-boundary states."""
import json, pickle
from config import entries
from tm import Problem, Strip
from lump import seq
rep = json.load(open('report.json'))
byid = {r['anum']: r for r in rep}
allok = True
for E in entries():
    r = byid[E['anum']]
    P = Problem(E['edges'], E['maxdeg'], E['notri'], E['nocol'])
    states, M, ui, v = Strip(P, E['width']).build()
    u = [0] * len(states); u[ui] = 1
    D = len(states)
    q = E['emp']['coeffs']; d = len(q)
    o_eff = r['effective_onset']; n0 = max(d + 2, o_eff + 1)
    N = n0 + D - 1
    a = {n + 1: x for n, x in enumerate(seq(M, u, v, N))}
    if E['offset'] == 0: a[0] = 1
    b = lambda n: a[n] - sum(q[i - 1] * a[n - i] for i in range(1, d + 1))
    ok = all(b(n) == 0 for n in range(o_eff + 1, N + 1))
    mat = pickle.load(open(f"mats/{E['anum']}.pkl", 'rb'))
    lt = seq(mat['M'], mat['u'], mat['v'], N)
    same = lt == [a[n] for n in range(1, N + 1)]
    r['raw_proof'] = dict(states=D, zero_block=[n0, N], proved=ok, lumped_terms_agree_to_N=same)
    allok &= ok and same
    print(E['anum'], 'raw D', D, 'proved', ok, 'lumped agrees', same, flush=True)
json.dump(rep, open('report.json', 'w'), indent=1)
print('ALL OK' if allok else 'SOME FAILED')
