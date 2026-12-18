"""Wide referee (k = 6, 7), written independently.

Automaton: state (A, B) = last two rows as k-bit ints (A = NONE for the first row).
Invariant: all cells of rows before B are valid. Appending row C requires every cell of B
valid given A above and C below. Final weight of (A, B) = [row B valid with nothing below].
a(n) = x M^(n-1) g, x = indicator of (NONE, B) with bit0(B) = 0, c = 1.

Reduction: weighted lumping, alternately on (M, g) [forward-stable] and (M^T, x) [backward-stable],
to a fixpoint. See REPORT.md for the exactness argument.
"""
import sys, json, time
import numpy as np
from operator import itemgetter

BASE = {
 'hva': [(0,-1),(0,1),(-1,0),(1,0),(-1,1),(1,-1)],
 'ha':  [(0,-1),(0,1),(-1,1),(1,-1)],
 'hda': [(0,-1),(0,1),(-1,-1),(1,1),(-1,1),(1,-1)],
 'hv':  [(0,-1),(0,1),(-1,0),(1,0)],
 'king':[(a,b) for a in (-1,0,1) for b in (-1,0,1) if (a,b)!=(0,0)],
}
def offsets(key):
    if key in BASE: return BASE[key]
    assert key.endswith('T') and key[:-1] in BASE
    return [(dj,di) for (di,dj) in BASE[key[:-1]]]

def build(k, S, key):
    offs = offsets(key)
    assert all(di in (-1,0,1) and dj in (-1,0,1) for di,dj in offs)
    R = 1 << k; NONE = R
    bits = ((np.arange(R)[:, None] >> np.arange(k)[None, :]) & 1).astype(np.int8)  # R x k
    # contribution of neighbour row X (offset di) to cell j of row B: F[di][B, X, j]
    def contrib(dlist):
        out = np.zeros((R, R + 1, k), dtype=np.int16)  # X = NONE contributes 0
        for dj in dlist:
            for j in range(k):
                jj = j + dj
                if 0 <= jj < k:
                    out[:, :R, j] += (bits[:, j][:, None] == bits[:, jj][None, :])
        return out
    up = contrib([dj for di,dj in offs if di == -1])    # [B, A, j]
    dn = contrib([dj for di,dj in offs if di == 1])     # [B, C, j]
    same = contrib([dj for di,dj in offs if di == 0])   # [B, B', j]
    samed = same[np.arange(R), np.arange(R), :]         # [B, j]
    inS = np.zeros(32, dtype=bool); inS[list(S)] = True
    # valid[A, B, C]
    U = up.transpose(1, 0, 2) + samed[None, :, :]       # [A, B, j], A in 0..R
    valid = np.zeros((R + 1, R, R + 1), dtype=bool)
    for A in range(R + 1):
        tot = U[A][:, None, :] + dn                     # [B, C, j]
        valid[A] = inS[tot].all(axis=2)
    # reachable states
    idx = {}; states = []
    init = [(NONE, B) for B in range(R) if B & 1 == 0]
    for s in init: idx[s] = len(states); states.append(s)
    src = []; dst = []
    i = 0
    while i < len(states):
        A, B = states[i]
        Cs = np.nonzero(valid[A, B, :R])[0]
        for C in Cs.tolist():
            t = (B, C)
            j = idx.get(t)
            if j is None:
                j = len(states); idx[t] = j; states.append(t)
            src.append(i); dst.append(j)
        i += 1
    D = len(states)
    g = np.array([1 if valid[A, B, NONE] else 0 for (A, B) in states], dtype=np.int64)
    x = np.zeros(D, dtype=np.int64); x[:len(init)] = 1
    w = np.ones(len(src), dtype=np.int64)
    return D, np.array(src), np.array(dst), w, x, g

def lump(D, src, dst, w, g):
    """Coarsest partition P with g constant on blocks and, for every block C,
    sum_{t in C} M[s,t] constant on each block (M[s,t] = sum of w over edges s->t)."""
    _, blk = np.unique(g, return_inverse=True)
    nb = blk.max() + 1
    while True:
        # aggregated (s, blk[t]) -> weight
        key = src.astype(np.int64) * (nb + 1) + blk[dst]
        order = np.argsort(key, kind='stable')
        ks = key[order]; ws = w[order]
        uk, start = np.unique(ks, return_index=True)
        agg = np.add.reduceat(ws, start)
        s_of = uk // (nb + 1); b_of = uk % (nb + 1)
        # signature per state
        bounds = np.searchsorted(s_of, np.arange(D + 1))
        bl = b_of.tolist(); al = agg.tolist(); blkl = blk.tolist()
        sigs = {}
        newblk = np.empty(D, dtype=np.int64)
        for s in range(D):
            a0, a1 = bounds[s], bounds[s + 1]
            sig = (blkl[s], tuple(bl[a0:a1]), tuple(al[a0:a1]))
            j = sigs.get(sig)
            if j is None:
                j = len(sigs); sigs[sig] = j
            newblk[s] = j
        if len(sigs) == nb:
            return nb, blk
        blk = newblk; nb = len(sigs)

def quotient(nb, blk, src, dst, w):
    """M'[B, C] = sum_{t in C} M[s, t] for a representative s of B."""
    rep = np.full(nb, -1, dtype=np.int64)
    # first state of each block as representative
    order = np.argsort(blk, kind='stable')
    firsts = np.unique(blk[order], return_index=True)[1]
    rep[blk[order][firsts]] = order[firsts]
    isrep = np.zeros(len(blk), dtype=bool); isrep[rep] = True
    m = isrep[src]
    s2 = blk[src[m]]; t2 = blk[dst[m]]; w2 = w[m]
    key = s2 * nb + t2
    uk, inv = np.unique(key, return_inverse=True)
    agg = np.bincount(inv, weights=w2).astype(np.int64)
    return uk // nb, uk % nb, agg

def reduce_system(D, src, dst, w, x, g):
    """Alternate forward lumping of (M, g) and backward lumping of (M^T, x)."""
    hist = [D]
    while True:
        changed = False
        nb, blk = lump(D, src, dst, w, g)
        if nb < D:
            s2, t2, w2 = quotient(nb, blk, src, dst, w)
            x2 = np.bincount(blk, weights=x, minlength=nb).astype(np.int64)
            g2 = np.zeros(nb, dtype=np.int64); g2[blk] = g
            D, src, dst, w, x, g = nb, s2, t2, w2, x2, g2; changed = True; hist.append(('F', D))
        nb, blk = lump(D, dst, src, w, x)   # transpose: edges reversed, "final" = x
        if nb < D:
            # quotient of the transposed system, then transpose back
            s2, t2, w2 = quotient(nb, blk, dst, src, w)
            g2 = np.bincount(blk, weights=g, minlength=nb).astype(np.int64)
            x2 = np.zeros(nb, dtype=np.int64); x2[blk] = x
            D, src, dst, w, x, g = nb, t2, s2, w2, x2, g2; changed = True; hist.append(('B', D))
        if not changed:
            return D, src, dst, w, x, g, hist

def terms(D, src, dst, w, x, g, N):
    """a(1..N) exactly: row vector v_n = x M^(n-1), a(n) = v_n . g."""
    # group in-edges by target and weight
    order = np.lexsort((src, w, dst))
    ds = dst[order].tolist(); ws = w[order].tolist(); ss = src[order].tolist()
    plan = []  # per target: list of (weight, getter)
    cur = None
    groups = {}
    for t, ww, s in zip(ds, ws, ss):
        groups.setdefault(t, {}).setdefault(ww, []).append(s)
    for t in range(D):
        gl = []
        for ww, lst in groups.get(t, {}).items():
            if len(lst) == 1:
                gl.append((ww, lst[0], None))
            else:
                gl.append((ww, None, itemgetter(*lst)))
        plan.append(gl)
    gidx = [i for i in range(D) if g[i]]
    gw = [int(g[i]) for i in gidx]
    v = [int(a) for a in x]
    out = []
    for n in range(1, N + 1):
        out.append(sum(c * v[i] for c, i in zip(gw, gidx)))
        if n == N: break
        nv = [0] * D
        for t in range(D):
            acc = 0
            for ww, one, get in plan[t]:
                val = v[one] if get is None else sum(get(v))
                acc += val if ww == 1 else ww * val
            nv[t] = acc
        v = nv
    return out

def bval(a, q, n):
    """b(n) = a(n) - sum q_i a(n-i), a is 1-indexed via a[n-1]."""
    s = a[n - 1]
    for i, qi in enumerate(q, 1):
        if qi: s -= qi * a[n - i - 1]
    return s

def check(rec, a, Dpp, c=1):
    q = rec['q']; L = len(q); n0 = rec['my_onset']
    res = {}
    res['first_match'] = (a[:12] == rec['first'])
    lo = max(n0, c + L)
    hi = n0 + Dpp + 3
    res['zero_range'] = [lo, hi]
    res['zeros_ok'] = all(bval(a, q, n) == 0 for n in range(lo, hi + 1))
    # nothing to check below c+L: b undefined there; between n0 and c+L direct check
    res['direct_ok'] = True
    if n0 < c + L:
        res['direct_ok'] = None  # recurrence not defined there; flagged
    if n0 - 1 >= L + 1:
        res['sharp'] = (bval(a, q, n0 - 1) != 0)
    else:
        res['sharp'] = 'n/a'
    return res
