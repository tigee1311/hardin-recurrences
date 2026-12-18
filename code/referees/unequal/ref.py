"""Independent referee for 'unequal neighbour count' recurrence claims.

T(n,k) = # n x k 0/1 arrays, upper-left 0, every cell's number of in-array
neighbours with a DIFFERENT value lies in S.
"""
import itertools, json, sys, time
import numpy as np

NB = {
    'king': [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)],
    'hva': [(0, -1), (0, 1), (-1, 0), (1, 0), (-1, 1), (1, -1)],
}


# ---------------------------------------------------------------- brute force
def brute(n, k, S, adj):
    S = set(S)
    offs = NB[adj]
    cnt = 0
    for bits in range(1 << (n * k)):
        g = [[(bits >> (i * k + j)) & 1 for j in range(k)] for i in range(n)]
        if g[0][0] != 0:
            continue
        ok = True
        for i in range(n):
            for j in range(k):
                c = 0
                for di, dj in offs:
                    ii, jj = i + di, j + dj
                    if 0 <= ii < n and 0 <= jj < k and g[ii][jj] != g[i][j]:
                        c += 1
                if c not in S:
                    ok = False
                    break
            if not ok:
                break
        if ok:
            cnt += 1
    return cnt


# ------------------------------------------------------------- transfer matrix
class Automaton:
    """State = (previous row a, current row b), rows as k-bit ints, bit j = column j.
    a(1) computed directly; for n >= 2, a(n) = u M^(n-2) f."""

    def __init__(self, k, S, adj):
        self.k, self.S, self.adj = k, set(S), adj
        R = 1 << k
        self.R = R
        offs = NB[adj]
        rows = np.array([[(r >> j) & 1 for j in range(k)] for r in range(R)], dtype=np.int16)  # R x k
        # contribution to row b's cells from a neighbouring row x at row offset di
        def contrib(di):
            out = np.zeros((R, R, k), dtype=np.int16)  # [x, b, j]
            for (oi, oj) in offs:
                if oi != di:
                    continue
                for j in range(k):
                    jj = j + oj
                    if 0 <= jj < k:
                        out[:, :, j] += (rows[:, None, jj] != rows[None, :, j])
            return out
        self.up = contrib(-1)    # [a, b, j]: a is the row above b
        self.dn = contrib(1)     # [c, b, j]: c is the row below b
        hz = np.zeros((R, k), dtype=np.int16)
        for (oi, oj) in offs:
            if oi != 0:
                continue
            for j in range(k):
                jj = j + oj
                if 0 <= jj < k:
                    hz[:, j] += (rows[:, jj] != rows[:, j])
        self.hz = hz
        maxc = len(offs) + 1
        self.Sok = np.array([c in self.S for c in range(maxc + 1)])
        # row-validity tables
        Sok = self.Sok
        self.v_alone = Sok[hz].all(axis=1)                                   # [b]
        self.v_top = Sok[hz[:, None, :] + self.dn.transpose(1, 0, 2)].all(axis=2)  # [b, c]: b top row, c below
        self.v_bot = Sok[hz[None, :, :] + self.up].all(axis=2)              # [a, b]: b bottom row, a above
        # middle: [a, b, c]
        self.v_mid = Sok[self.up[:, :, None, :] + hz[None, :, None, :]
                         + self.dn.transpose(1, 0, 2)[None, :, :, :]].all(axis=3)

    def a1(self):
        return sum(1 for b in range(self.R) if not (b & 1) and self.v_alone[b])

    def build(self):
        R = self.R
        init = [(a, b) for a in range(R) for b in range(R) if not (a & 1) and self.v_top[a, b]]
        idx = {}
        order = []
        stack = []
        for s in init:
            if s not in idx:
                idx[s] = len(order); order.append(s); stack.append(s)
        succ = {}
        while stack:
            a, b = stack.pop()
            cs = np.nonzero(self.v_mid[a, b])[0]
            lst = []
            for c in cs:
                t = (b, int(c))
                if t not in idx:
                    idx[t] = len(order); order.append(t); stack.append(t)
                lst.append(idx[t])
            succ[idx[(a, b)]] = lst
        D = len(order)
        self.states = order
        self.succ = [succ[i] for i in range(D)]
        self.u = [0] * D
        for s in init:
            self.u[idx[s]] += 1
        self.f = [1 if self.v_bot[a, b] else 0 for (a, b) in order]
        self.D = D
        return D

    def terms_full(self, N):
        """a(1..N) using unlumped automaton (exact ints)."""
        res = [None, self.a1()]
        w = list(self.u)
        for n in range(2, N + 1):
            res.append(sum(wi * fi for wi, fi in zip(w, self.f)))
            nw = [0] * self.D
            for s, ws in enumerate(w):
                if ws:
                    for t in self.succ[s]:
                        nw[t] += ws
            w = nw
        return res

    def lump(self):
        """Coarsest partition P with f constant on blocks and, for each state s and block B,
        #(successors of s in B) depending only on block(s). Then M C = C M', f = C f'
        so u M^m f = (uC) M'^m f'. Verified explicitly afterwards."""
        D = self.D
        blk = list(self.f)  # initial partition by f value
        nb = len(set(blk))
        while True:
            sigs = {}
            new = [0] * D
            for s in range(D):
                cnt = {}
                for t in self.succ[s]:
                    cnt[blk[t]] = cnt.get(blk[t], 0) + 1
                sig = (blk[s], tuple(sorted(cnt.items())))
                if sig not in sigs:
                    sigs[sig] = len(sigs)
                new[s] = sigs[sig]
            if len(sigs) == nb:
                blk = new
                break
            blk, nb = new, len(sigs)
        Dp = nb
        # build M' from a representative, then verify for every state
        Mp = [[0] * Dp for _ in range(Dp)]
        rep = {}
        for s in range(D):
            rep.setdefault(blk[s], s)
        for B, s in rep.items():
            for t in self.succ[s]:
                Mp[B][blk[t]] += 1
        for s in range(D):  # verification of M C = C M'
            row = [0] * Dp
            for t in self.succ[s]:
                row[blk[t]] += 1
            assert row == Mp[blk[s]], "lumping verification failed"
        fp = [None] * Dp
        for s in range(D):
            if fp[blk[s]] is None:
                fp[blk[s]] = self.f[s]
            assert fp[blk[s]] == self.f[s]
        up = [0] * Dp
        for s in range(D):
            up[blk[s]] += self.u[s]
        self.Mp, self.fp, self.up_, self.Dp = Mp, fp, up, Dp
        return Dp

    def terms_lumped(self, N):
        res = [None, self.a1()]
        Dp = self.Dp
        nz = [[(t, m) for t, m in enumerate(row) if m] for row in self.Mp]
        w = list(self.up_)
        for n in range(2, N + 1):
            res.append(sum(wi * fi for wi, fi in zip(w, self.fp)))
            nw = [0] * Dp
            for s, ws in enumerate(w):
                if ws:
                    for t, m in nz[s]:
                        nw[t] += ws * m
            w = nw
        return res


def check_claim(a, q, onset, Dp):
    """a: list with a[n] for n>=1. Returns (ok, details).
    b(n) = a(n) - sum q_i a(n-i). For n >= d+2, b(n) = u' M'^(n-2-d) g, so b obeys the
    Cayley-Hamilton recurrence of M' (order Dp). Zero on Dp consecutive n from
    n0 = max(d+2, onset) => zero for all n >= n0. Then check onset <= n < n0 directly."""
    d = len(q)
    if onset < d + 1:
        return False, "onset < d+1: a(n-d) undefined"
    n0 = max(d + 2, onset)
    last = n0 + Dp - 1
    assert len(a) > last
    def b(n):
        return a[n] - sum(q[i] * a[n - 1 - i] for i in range(d))
    bad = [n for n in range(onset, last + 1) if b(n) != 0]
    if bad:
        return False, f"b(n)!=0 at n={bad[:5]}"
    return True, f"b(n)=0 for n in [{onset},{last}] (CH window [{n0},{last}], length {Dp})"


def onset_minimal(a, q, onset):
    d = len(q)
    n = onset - 1
    if n < d + 1:
        return "vacuous (onset-1 < d+1)"
    bn = a[n] - sum(q[i] * a[n - 1 - i] for i in range(d))
    return "minimal (fails at onset-1)" if bn != 0 else "NOT minimal (holds at onset-1)"
