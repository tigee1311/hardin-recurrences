"""Exact lumping (bisimulation) of a linear representation a(n) = u M^(n-1) v.
All entries are nonnegative integers. Two kinds of exact lumping are applied alternately:
 (R) right lumping: partition with v constant on blocks and, for each state s and block C,
     sum_{t in C} M[s,t] depending only on the block of s.  Then M Pi = Pi Mq, v = Pi vq,
     so u M^j v = (u Pi) Mq^j vq.
 (L) left lumping: the same on the transpose: u constant on blocks and sum_{s in C} M[s,t]
     depending only on the block of t.  Then Pi^T M = Mq Pi^T, u = uq Pi^T,
     so u M^j v = uq Mq^j (Pi^T v).
Both identities are exact, so the lumped system produces the same sequence for every n >= 1.
"""

def refine(n, rows, init_key):
    """rows[s] = dict t->w. returns block id list for coarsest stable partition refining init_key."""
    keys = {}
    blk = []
    for s in range(n):
        k = init_key[s]
        if k not in keys: keys[k] = len(keys)
        blk.append(keys[k])
    nb = len(keys)
    while True:
        sig = {}
        newblk = []
        for s in range(n):
            agg = {}
            for t, w in rows[s].items():
                b = blk[t]
                agg[b] = agg.get(b, 0) + w
            k = (blk[s], tuple(sorted((b, w) for b, w in agg.items() if w != 0)))
            if k not in sig: sig[k] = len(sig)
            newblk.append(sig[k])
        if len(sig) == nb:
            return newblk, nb
        blk, nb = newblk, len(sig)

def right_lump(M, u, v):
    n = len(M)
    blk, nb = refine(n, M, v)
    rep = [None] * nb
    for s in range(n):
        if rep[blk[s]] is None: rep[blk[s]] = s
    Mq = []
    for b in range(nb):
        agg = {}
        for t, w in M[rep[b]].items():
            agg[blk[t]] = agg.get(blk[t], 0) + w
        Mq.append({c: w for c, w in agg.items() if w})
    uq = [0] * nb
    for s in range(n): uq[blk[s]] += u[s]
    vq = [v[rep[b]] for b in range(nb)]
    return Mq, uq, vq

def transpose(M):
    n = len(M)
    T = [dict() for _ in range(n)]
    for s in range(n):
        for t, w in M[s].items():
            T[t][s] = w
    return T

def left_lump(M, u, v):
    T = transpose(M)
    Tq, vq_new, uq_new = right_lump(T, v, u)   # roles: in T-system, "v" is u
    # right_lump(T, uu, vv) returns (Tq, uu_q (sums), vv_q (reps)); here uu = v (summed), vv = u (rep)
    return transpose(Tq), uq_new, vq_new

def prune(M, u, v):
    """drop states unreachable from support(u) or not co-reachable to support(v)."""
    n = len(M)
    fwd = set(i for i in range(n) if u[i]); st = list(fwd)
    while st:
        s = st.pop()
        for t, w in M[s].items():
            if w and t not in fwd: fwd.add(t); st.append(t)
    T = transpose(M)
    bwd = set(i for i in range(n) if v[i]); st = list(bwd)
    while st:
        t = st.pop()
        for s, w in T[t].items():
            if w and s not in bwd: bwd.add(s); st.append(s)
    keep = sorted(fwd & bwd)
    idx = {s: i for i, s in enumerate(keep)}
    M2 = [{idx[t]: w for t, w in M[s].items() if t in idx} for s in keep]
    return M2, [u[s] for s in keep], [v[s] for s in keep]

def full_lump(M, u, v):
    M, u, v = prune(M, u, v)
    while True:
        n0 = len(M)
        M, u, v = right_lump(M, u, v)
        M, u, v = left_lump(M, u, v)
        M, u, v = prune(M, u, v)
        if len(M) == n0:
            return M, u, v

def seq(M, u, v, N):
    """exact a(1..N) by Python big integers (row vector iteration)."""
    out = []
    x = list(u)
    n = len(M)
    for _ in range(N):
        out.append(sum(x[i] * v[i] for i in range(n) if x[i]))
        y = [0] * n
        for s in range(n):
            xs = x[s]
            if xs:
                for t, w in M[s].items():
                    y[t] += xs * w
        x = y
    return out
