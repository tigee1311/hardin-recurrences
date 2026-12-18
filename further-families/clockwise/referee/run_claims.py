#!/usr/bin/env python3
"""Referee driver: prove each claim (Cayley-Hamilton lemma, D = 2^(k+1)),
test minimality, run mutation tests. Writes referee_results.json."""
import json, sys, time, random
sys.path.insert(0, '.')
from ref import *

CF = sys.argv[1] if len(sys.argv) > 1 else 'claims.json'
OUT = sys.argv[2] if len(sys.argv) > 2 else 'referee_results.json'
claims = json.load(open(CF))
cache = {}
results = []
t0 = time.time()
for idx, cl in enumerate(claims):
    t, k, q = cl['table'], int(cl['k']), [int(x) for x in cl['q']]
    d = len(q)
    D = 1 << (k + 1)
    key = (t, k)
    N = max(d + D, 2 * D + 20, 3 * d + 5)
    if key not in cache or len(cache[key]) < N:
        cache[key] = column(TABLES[t], k, N)
    a = cache[key]
    ok, failn = check_claim(a, q, D)
    if ok:
        mini, why = minimality(a, q)
    else:
        mini, why = None, 'n/a (claim failed)'
    # heuristic cross-check: linear complexity mod 2^61-1 of a(n), n>=d+1.. (terms 2D+20)
    tail = [x % P61 for x in a[d:2 * D + 20]]
    lc = berlekamp_massey(tail, P61)
    r = dict(table=t, k=k, d=d, D=D, proved=ok, fail_at=failn,
             minimal=mini, minimal_reason=why, bm_order_mod_p_tail=lc,
             nterms=len(a))
    results.append(r)
    print(idx, t, k, 'd=%d D=%d' % (d, D), 'PROVED' if ok else 'FAILED at n=%s' % failn,
          'minimal' if mini else 'NOT minimal(%s)' % why, 'BM=%d' % lc,
          '%.1fs' % (time.time() - t0), flush=True)

# mutation tests
random.seed(12345)
mut = []
idxs = random.sample(range(len(claims)), min(8, len(claims)))
for idx in idxs:
    cl = claims[idx]
    t, k, q = cl['table'], int(cl['k']), [int(x) for x in cl['q']]
    D = 1 << (k + 1)
    for pos in sorted(set([0, len(q) - 1, random.randrange(len(q))])):
        for delta in (1, -1):
            q2 = q[:]; q2[pos] += delta
            ok, failn = check_claim(cache[(t, k)], q2, D)
            mut.append(dict(claim=idx, table=t, k=k, pos=pos + 1, delta=delta,
                            accepted=ok, fail_at=failn))
            print('mutation', idx, t, k, 'c_%d%+d' % (pos + 1, delta),
                  'ACCEPTED (bad!)' if ok else 'rejected at n=%d' % failn)
json.dump(dict(results=results, mutations=mut), open(OUT, 'w'), indent=1)
print('PROVED', sum(r['proved'] for r in results), 'FAILED',
      sum(not r['proved'] for r in results), 'minimal',
      sum(bool(r['minimal']) for r in results), 'of', len(results))
print('mutations accepted', sum(m['accepted'] for m in mut), 'of', len(mut))
