#!/usr/bin/env python3
"""Standalone checker for the recurrences in recurrences.csv / coefficients.jsonl.gz.

For a Hardin table (neighbourhood type, set S, equal or unequal variant) and a
direction (column = fixed width k, row = fixed height k), it builds the row-pair
transfer automaton, shrinks it by exact forward lumping, and proves the recurrence
a(n) = q1 a(n-1) + ... + qd a(n-d) for all n >= n_start using the window lemma
(the window lemma of the paper): with D the lumped size, it suffices that the recurrence holds for
D consecutive n starting at some n0 >= d+2, plus a direct check for n_start <= n < n0.

Exact integer arithmetic only. Python 3, no third-party packages.

Usage
  python3 check_recurrence.py coefficients.jsonl.gz recurrences.csv [TABLE ...]
With no TABLE arguments it checks a random sample of 25 records; with "all" it checks
every record (several hours for the largest orders).
"""
import csv, gzip, json, random, sys

NEIGH = {
    'king': [(0, -1), (0, 1), (-1, 0), (1, 0), (-1, -1), (-1, 1), (1, -1), (1, 1)],
    'hva':  [(0, -1), (0, 1), (-1, 0), (1, 0), (-1, 1), (1, -1)],   # antidiagonal = NE and SW
    'hda':  [(0, -1), (0, 1), (-1, -1), (1, 1), (-1, 1), (1, -1)],
    'ha':   [(0, -1), (0, 1), (-1, 1), (1, -1)],
    'hv':   [(0, -1), (0, 1), (-1, 0), (1, 0)],
}


def offsets(neigh, direction):
    off = NEIGH[neigh]
    # a row of the table is a column of the transposed array
    return off if direction == 'column' else [(dj, di) for di, dj in off]


def row_ok(above, cur, below, k, S, off, unequal):
    rows = {-1: above, 0: cur, 1: below}
    for j in range(k):
        v = (cur >> j) & 1
        c = 0
        for di, dj in off:
            r = rows[di]
            jj = j + dj
            if r is None or jj < 0 or jj >= k:
                continue
            same = ((r >> jj) & 1) == v
            c += (not same) if unequal else same
        if c not in S:
            return False
    return True


def automaton(k, S, off, unequal):
    R = range(1 << k)
    a1 = sum(1 for a in R if a & 1 == 0 and row_ok(None, a, None, k, S, off, unequal))
    start = [(a, b) for a in R if a & 1 == 0 for b in R if row_ok(None, a, b, k, S, off, unequal)]
    seen, stack, trans = set(start), list(start), {}
    while stack:
        p, c = stack.pop()
        nxt = [(c, d) for d in R if row_ok(p, c, d, k, S, off, unequal)]
        trans[(p, c)] = nxt
        for s in nxt:
            if s not in seen:
                seen.add(s)
                stack.append(s)
    states = sorted(seen)
    idx = {s: i for i, s in enumerate(states)}
    T = [[idx[t] for t in trans[s]] for s in states]
    fin = [1 if row_ok(p, c, None, k, S, off, unequal) else 0 for p, c in states]
    u = [0] * len(states)
    for s in start:
        u[idx[s]] += 1
    return a1, u, T, fin


def lump(u, T, fin):
    """Coarsest partition with constant final weight and constant transition counts
    into every block. Returns the lumped (u', M', f') with u M^m f = u' M'^m f'."""
    n = len(T)
    block = fin[:]
    nb = len(set(block))
    while True:
        sig = {}
        new = [0] * n
        for i in range(n):
            cnt = {}
            for t in T[i]:
                cnt[block[t]] = cnt.get(block[t], 0) + 1
            key = (block[i], tuple(sorted(cnt.items())))
            new[i] = sig.setdefault(key, len(sig))
        stable = len(sig) == nb
        block, nb = new, len(sig)
        if stable:
            break
    rep = {}
    for i in range(n):
        rep.setdefault(block[i], i)
    M = [None] * nb
    for b, i in rep.items():
        cnt = {}
        for t in T[i]:
            cnt[block[t]] = cnt.get(block[t], 0) + 1
        M[b] = list(cnt.items())
    up = [0] * nb
    fp = [0] * nb
    for i in range(n):
        up[block[i]] += u[i]
        fp[block[i]] = fin[i]
    return up, M, fp


def terms(a1, u, M, f, N):
    out = [a1]
    v = u
    for n in range(2, N + 1):
        out.append(sum(x * y for x, y in zip(v, f)))
        if n == N:
            break
        w = [0] * len(v)
        for i, x in enumerate(v):
            if x:
                for t, m in M[i]:
                    w[t] += x * m
        v = w
    return out


def check(table_row, rec):
    k = int(table_row['index'])
    S = set(int(x) for x in table_row['S'].split())
    off = offsets(table_row['neighbours'], table_row['direction'])
    unequal = table_row['variant'] == 'unequal'
    a1, u, T, fin = automaton(k, S, off, unequal)
    up, M, fp = lump(u, T, fin)
    D = len(up)
    q = rec['q']
    d = len(q)
    n_start = rec['holds_from_n']
    n0 = max(n_start, d + 2)
    N = n0 + D
    a = terms(a1, up, M, fp, N)

    def b(n):
        return a[n - 1] - sum(q[i - 1] * a[n - 1 - i] for i in range(1, d + 1))

    ok = all(b(n) == 0 for n in range(max(n_start, d + 1), N + 1))
    # sharpness is meaningful only when n_start > d + 1 (else index d would need a(0))
    sharp = n_start <= d + 1 or b(n_start - 1) != 0
    # compares with the main program's terms, not with the OEIS data
    first = rec.get('first_terms') or []
    data = a[:len(first)] == first[:len(a)]
    return ok, sharp, data, D


def main():
    coef, table = sys.argv[1], sys.argv[2]
    want = sys.argv[3:]
    rows = {(r['table'], r['direction'], r['index']): r for r in csv.DictReader(open(table))}
    recs = [json.loads(l) for l in gzip.open(coef, 'rt')]
    if want == ['all']:
        pick = recs
    elif want:
        pick = [r for r in recs if r['table'] in want]
    else:
        random.seed(1)
        pick = random.sample(recs, 25)
    bad = 0
    for r in pick:
        row = rows[(r['table'], r['direction'], str(r['index']))]
        ok, sharp, data, D = check(row, r)
        bad += not (ok and sharp and data)
        print(r['table'], r['direction'], r['index'], 'order', len(r['q']), 'from n =', r['holds_from_n'],
              'lumped', D, 'PROVED' if ok else 'FAILED', 'onset sharp' if sharp else 'onset NOT sharp',
              'terms match' if data else 'terms DIFFER', flush=True)
    print('checked', len(pick), 'problems', bad)
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
