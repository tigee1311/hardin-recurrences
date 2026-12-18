import json, sys, subprocess, time
from multiprocessing import Pool
sys.path.insert(0, '.')
from adj import offsets
from tm_ref import terms

RES = '/mnt/project-files/crack-attempt/night-2026-12-16/hardin/results_k5.json'

def brute(k, S, key, nmax):
    offs = offsets(key); smask = sum(1 << s for s in S)
    inp = ''.join('%d %d %d %d %s\n' % (n, k, smask, len(offs), ' '.join('%d %d' % o for o in offs)) for n in range(1, nmax+1))
    out = subprocess.run(['/tmp/refbin/brute'], input=inp, capture_output=True, text=True, check=True).stdout.split()
    return [int(x) for x in out]

def job(arg):
    i, r = arg
    t0 = time.time()
    k, S, key, q, on, first = r['k'], r['S'], r['adj'], r['q'], r['my_onset'], r['first']
    L = len(q)
    nb = 20 // k
    bf = brute(k, S, key, nb)
    # first pass to learn D'
    D, _ = terms(k, S, key, 1)
    N = max(12, on + D + 5, L + 1 + D + 5)
    D2, a = terms(k, S, key, N)
    assert D2 == D
    A = lambda n: a[n-1]
    def b(n): return A(n) - sum(q[j-1]*A(n-j) for j in range(1, L+1))
    rec = dict(idx=i, table=r['table'], kind=r['kind'], k=k, adj=key, S=S, order=L, onset=on, Dp=D, N=N)
    rec['brute_n'] = nb
    rec['brute_ok'] = bf == first[:nb] and bf == a[:nb]
    rec['tm_first_ok'] = a[:12] == first
    c = 1
    n0 = c + L
    notes = []
    if on < n0:
        notes.append('onset < c+len(q); b(n) for n<%d not defined from a(1..)' % n0)
        start = n0
    else:
        start = on
    zero_range = all(b(n) == 0 for n in range(start, on + D + 5 + 1))
    # window of D consecutive zeros beginning at some n >= c+L inside the checked range
    rec['zero_ok'] = zero_range and (on + D + 5 >= max(on, n0) + D - 1)
    if on - 1 >= L + 1:
        rec['sharp_ok'] = b(on - 1) != 0
        rec['sharp_applicable'] = True
    else:
        rec['sharp_ok'] = True
        rec['sharp_applicable'] = False
    # independently computed least onset (from data up to N)
    m = N
    while m - 1 >= L + 1 and b(m - 1) == 0: m -= 1
    rec['my_least_onset'] = m if b(N) == 0 else None
    rec['pass'] = rec['brute_ok'] and rec['tm_first_ok'] and rec['zero_ok'] and rec['sharp_ok']
    rec['notes'] = notes
    rec['secs'] = round(time.time() - t0, 1)
    return rec

if __name__ == '__main__':
    recs = json.load(open(RES))
    kmax = int(sys.argv[1]) if len(sys.argv) > 1 else 5
    todo = [(i, r) for i, r in enumerate(recs) if r['k'] <= kmax]
    todo.sort(key=lambda x: (x[1]['k'], x[1]['states']), reverse=True)  # big first for load balance
    out = []
    with Pool(4) as p:
        for rec in p.imap_unordered(job, todo):
            out.append(rec)
            print(rec['table'], rec['kind'], rec['k'], rec['adj'], 'L=%d on=%d Dp=%d' % (rec['order'], rec['onset'], rec['Dp']),
                  'PASS' if rec['pass'] else 'FAIL', rec['my_least_onset'], rec['secs'], rec['notes'], flush=True)
    out.sort(key=lambda r: r['idx'])
    json.dump(out, open('referee_results_k%d.json' % kmax, 'w'), indent=1)
