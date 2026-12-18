#!/usr/bin/env python3
"""Check that each table's definition was read correctly: count arrays by brute force
for every n, k with n + k <= 7 and compare with the first 21 terms of the OEIS data
(table read by antidiagonals), as transcribed in inventory/*.json.

Python 3, no third-party packages.  Usage
  python3 data_check.py ../../recurrences.csv inventory/*.json
"""
import csv, json, os, sys
from itertools import product

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import check_recurrence as CR  # automaton for the single-column entries

NEIGH = {
    'king': [(0, -1), (0, 1), (-1, 0), (1, 0), (-1, -1), (-1, 1), (1, -1), (1, 1)],
    'hva':  [(0, -1), (0, 1), (-1, 0), (1, 0), (-1, 1), (1, -1)],
    'hda':  [(0, -1), (0, 1), (-1, -1), (1, 1), (-1, 1), (1, -1)],
    'ha':   [(0, -1), (0, 1), (-1, 1), (1, -1)],
    'hv':   [(0, -1), (0, 1), (-1, 0), (1, 0)],
}


def T(n, k, S, off, unequal):
    """Brute-force count of n x k 0-1 arrays with A[0][0] = 0 and every cell's number of
    equal (or unequal) neighbours in S."""
    cnt = 0
    for bits in product((0, 1), repeat=n * k - 1):
        A = (0,) + bits
        good = True
        for i in range(n):
            for j in range(k):
                v = A[i * k + j]
                c = 0
                for di, dj in off:
                    ii, jj = i + di, j + dj
                    if 0 <= ii < n and 0 <= jj < k:
                        c += (A[ii * k + jj] != v) if unequal else (A[ii * k + jj] == v)
                if c not in S:
                    good = False
                    break
            if not good:
                break
        cnt += good
    return cnt


def main():
    tables = {}
    for r in csv.DictReader(open(sys.argv[1])):
        tables.setdefault(r['table'], (r['neighbours'], set(int(x) for x in r['S'].split()), r['variant'] == 'unequal'))
    inv = {}
    for f in sys.argv[2:]:
        for t in json.load(open(f)):
            if t.get('data_first30') or t.get('column_k') or t['table'] not in inv:
                inv[t['table']] = t
    full = short = bad = missing = 0
    for a in sorted(tables):
        neigh, S, uneq = tables[a]
        t = inv.get(a) or {}
        if t.get('column_k'):
            k = t['column_k']
            col = t['column_data']
            a1, u, Tr, fin = CR.automaton(k, S, CR.offsets(neigh, 'column'), uneq)
            up, M, fp = CR.lump(u, Tr, fin)
            ours = CR.terms(a1, up, M, fp, len(col))
            ok = ours == col
            short += ok
            bad += not ok
            print(a, neigh, sorted(S), 'unequal' if uneq else 'equal', 'single column k =', k, 'terms', len(col), 'MATCH' if ok else 'DIFFER', flush=True)
            continue
        data = t.get('data_first30') or []
        if not data:
            missing += 1
            print(a, 'no data transcribed')
            continue
        off = NEIGH[neigh]
        # antidiagonal s = n + k, read with k decreasing (T(1,s-1) first) and with k increasing
        ours_a, ours_b = [], []
        for s in range(2, 8):
            ours_a += [T(n, s - n, S, off, uneq) for n in range(1, s)]
            ours_b += [T(s - k, k, S, off, uneq) for k in range(1, s)]
        L = min(21, len(data))
        ok = data[:L] in (ours_a[:L], ours_b[:L])
        if ok and L == 21:
            full += 1
        elif ok:
            short += 1
        else:
            bad += 1
        print(a, neigh, sorted(S), 'unequal' if uneq else 'equal', 'terms', L, 'MATCH' if ok else 'DIFFER', flush=True)
    print('tables', len(tables), 'match 21 terms', full, 'match one column', short, 'differ', bad, 'no data', missing)


if __name__ == '__main__':
    main()
