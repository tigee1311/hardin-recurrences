import json, sys, time, subprocess, os
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from wref import *

CLAIMS = '/mnt/project-files/crack-attempt/night-2026-12-16/referee/wide_claims.json'
OUT = '/mnt/project-files/crack-attempt/night-2026-12-16/referee/wide/results.jsonl'
BRUTE = '/tmp/wref/brute'

def brute(n, k, S, key):
    offs = offsets(key)
    smask = sum(1 << s for s in S)
    line = f"{n} {k} {smask} {len(offs)} " + " ".join(f"{a} {b}" for a, b in offs) + "\n"
    r = subprocess.run([BRUTE], input=line, capture_output=True, text=True)
    return int(r.stdout.strip())

def work(i):
    rec = json.load(open(CLAIMS))[i]
    t0 = time.time()
    k, S, key = rec['k'], rec['S'], rec['adj']
    D, s, d, w, x, g = build(k, S, key)
    Dp, s2, d2, w2, x2, g2, hist = reduce_system(D, s, d, w, x, g)
    L = len(rec['q']); n0 = rec['my_onset']
    N = n0 + Dp + 3
    a = terms(Dp, s2, d2, w2, x2, g2, N)
    # reduction consistency: unreduced automaton, first 20 terms
    a_un = terms(D, s, d, w, x, g, 20)
    m = min(20, len(a)); red_ok = (a_un[:m] == a[:m])
    # brute force n*k <= 21
    bf = {}
    for n in range(1, 13):
        if n * k > 21: break
        bf[n] = brute(n, k, S, key)
    bf_ok = all(a[n - 1] == v for n, v in bf.items())
    res = check(rec, a, Dp)
    # mutation control data: recurrence with q[0]+1 must fail somewhere in the zero range
    qm = list(rec['q']); qm[0] += 1
    mut_rej = not all(bval(a, qm, n) == 0 for n in range(res['zero_range'][0], res['zero_range'][1] + 1))
    out = dict(i=i, table=rec['table'], kind=rec['kind'], k=k, S=S, adj=key, L=L, onset=n0,
               states=D, Dpp=Dp, lumped=rec['lumped'], hist=[str(h) for h in hist],
               bf=bf, bf_ok=bf_ok, red_ok=red_ok, mut_rejects=mut_rej,
               secs=round(time.time() - t0, 1), **res)
    out['PASS'] = bool(res['first_match'] and bf_ok and red_ok and res['zeros_ok'] and
                       res['direct_ok'] is not None and res['sharp'] in (True, 'n/a'))
    with open(OUT, 'a') as f:
        f.write(json.dumps(out) + '\n'); f.flush()
    return out

if __name__ == '__main__':
    recs = json.load(open(CLAIMS))
    done = set()
    if os.path.exists(OUT):
        for line in open(OUT):
            done.add(json.loads(line)['i'])
    order = sorted(range(len(recs)), key=lambda i: recs[i]['my_onset'] + recs[i]['lumped'])
    order = [i for i in order if i not in done]
    with Pool(4) as p:
        for o in p.imap_unordered(work, order):
            print(o['table'], o['kind'], o['k'], 'D=', o['Dpp'], 'PASS' if o['PASS'] else 'FAIL', o['secs'], flush=True)
