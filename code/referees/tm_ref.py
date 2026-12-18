"""Referee transfer matrix (written independently).
State after r rows = (A, B): A = row r-1 (or None if r == 1), B = row r, rows encoded as k-bit ints
(bit j = column j). Invariant: every cell of rows 1..r-1 already satisfies the constraint.
Appending row C is allowed iff every cell of row B is valid given A above and C below.
a(n) = sum_{(A,B)} v_n[(A,B)] * [row B valid with A above, nothing below]; v_1 = (None, B) with bit0 of B = 0.
So a(n) = u M^(n-1) v_1, c = 1."""
import sys
from adj import offsets

def build(k, S, key):
    offs = offsets(key)
    assert all(di in (-1,0,1) for di,dj in offs)
    Sset = set(S)
    rows = list(range(1<<k))
    def bit(R, j):
        return (R >> j) & 1
    cache = {}
    def rowvalid(A, B, C):
        key3 = (A, B, C)
        if key3 in cache: return cache[key3]
        nb = {-1: A, 0: B, 1: C}
        ok = True
        for j in range(k):
            x = bit(B, j); e = 0
            for di, dj in offs:
                R = nb[di]; jj = j + dj
                if R is None or jj < 0 or jj >= k: continue
                if bit(R, jj) == x: e += 1
            if e not in Sset: ok = False; break
        cache[key3] = ok
        return ok
    init = [(None, B) for B in rows if bit(B, 0) == 0]
    # reachable closure
    idx = {}; states = []
    stack = list(init)
    for s in init:
        idx[s] = len(states); states.append(s)
    succ = []
    i = 0
    while i < len(states):
        A, B = states[i]
        lst = []
        for C in rows:
            if rowvalid(A, B, C):
                t = (B, C)
                if t not in idx:
                    idx[t] = len(states); states.append(t)
                lst.append(idx[t])
        succ.append(lst)
        i += 1
    final = [1 if rowvalid(A, B, None) else 0 for (A, B) in states]
    v1 = [0]*len(states)
    for s in init: v1[idx[s]] = 1
    return states, succ, final, v1

def terms(k, S, key, N):
    states, succ, final, v = build(k, S, key)
    D = len(states)
    out = []
    for n in range(1, N+1):
        out.append(sum(x for x, f in zip(v, final) if f and x))
        if n == N: break
        w = [0]*D
        for i, x in enumerate(v):
            if x:
                for t in succ[i]: w[t] += x
        v = w
    return D, out
