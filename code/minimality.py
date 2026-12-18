#!/usr/bin/env python3
"""Certify that each proved recurrence has minimal order among all recurrences that
hold from some point on (paper, Lemma 6).

If the order-d recurrence q (with q_d != 0) holds for n >= s, and a recurrence of
order d' < d held from some point on, then it holds for all n >= s + d', so the d x d
Hankel matrix H = (a(m+i+j)), 0 <= i,j < d, with m = s + d is singular. Hence
det H != 0 modulo one prime certifies minimality.

Usage  python3 minimality.py coefficients.jsonl.gz recurrences.csv [max_order]
"""
import csv, gzip, json, sys
from multiprocessing import Pool
import check_recurrence as C

P = (1 << 61) - 1


def det_nonzero_mod(H, p):
    n = len(H)
    A = [[x % p for x in row] for row in H]
    for c in range(n):
        piv = next((r for r in range(c, n) if A[r][c]), None)
        if piv is None:
            return False
        A[c], A[piv] = A[piv], A[c]
        inv = pow(A[c][c], p - 2, p)
        for r in range(c + 1, n):
            if A[r][c]:
                f = A[r][c] * inv % p
                A[r] = [(x - f * y) % p for x, y in zip(A[r], A[c])]
    return True


def job(args):
    row, rec = args
    q = rec['q']
    d = len(q)
    if d == 0:
        return rec['table'], rec['direction'], rec['index'], d, True
    if q[-1] == 0:
        return rec['table'], rec['direction'], rec['index'], d, False
    k = int(row['index'])
    S = set(int(x) for x in row['S'].split())
    off = C.offsets(row['neighbours'], row['direction'])
    a1, u, T, fin = C.automaton(k, S, off, row['variant'] == 'unequal')
    up, M, fp = C.lump(u, T, fin)
    s = rec['holds_from_n']
    m = s + d
    a = C.terms(a1, up, M, fp, m + 2 * d)
    H = [[a[m + i + j - 1] for j in range(d)] for i in range(d)]
    return rec['table'], rec['direction'], rec['index'], d, det_nonzero_mod(H, P)


def main():
    rows = {(r['table'], r['direction'], r['index']): r for r in csv.DictReader(open(sys.argv[2]))}
    maxd = int(sys.argv[3]) if len(sys.argv) > 3 else 10 ** 9
    jobs = []
    for l in gzip.open(sys.argv[1], 'rt'):
        r = json.loads(l)
        row = rows[(r['table'], r['direction'], str(r['index']))]
        if len(r['q']) <= maxd and (row['status'] == 'stated' or len(sys.argv) > 4):
            jobs.append((row, r))
    good = 0
    with Pool(2) as pool:
        for t, dirn, k, d, ok in pool.imap_unordered(job, jobs, chunksize=4):
            good += ok
            if not ok:
                print('NOT CERTIFIED', t, dirn, k, d, flush=True)
    print('checked', len(jobs), 'minimal', good)


if __name__ == '__main__':
    main()
