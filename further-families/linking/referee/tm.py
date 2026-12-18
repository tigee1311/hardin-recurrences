"""Referee transfer matrix, written from scratch.
Cell-by-cell (broken profile) construction. Vertices processed in row-major order.
Each vertex chooses its forward edges: R (H to right), Dn (V down), DR (D down-right), DL (A down-left).
Frontier records, for each not-yet-processed vertex, the set of directions of its already chosen
incoming edges: L (from left), U (from up), UL (from up-left), UR (from up-right).
"""
from functools import lru_cache

L, U, UL, UR = 1, 2, 4, 8
DUM1, DUM2 = 16, 32   # dummy bits used to encode bare counts when directions do not matter

def popc(x):
    return bin(x).count("1")

class Problem:
    def __init__(self, edges, maxdeg, notri=False, nocol=False):
        # edges: string subset of "HVDA"; maxdeg 1 (degree in {0,1}) or 2 (degree in {0,2})
        self.edges = set(edges)
        self.maxdeg = maxdeg
        self.notri = notri
        self.nocol = nocol
        self.needdir = notri or nocol
    def okdeg(self, d):
        return d == 0 or d == self.maxdeg
    def canon(self, s):
        if self.needdir:
            return s
        c = popc(s)
        return (0, DUM1, DUM1 | DUM2)[c]

def transpose_edges(e):
    m = {'H': 'V', 'V': 'H', 'D': 'D', 'A': 'A'}
    return ''.join(sorted(m[x] for x in e))

class Strip:
    """width k strip; rows are processed one after another."""
    def __init__(self, prob, k):
        self.P = prob
        self.k = k
        self.memo = {}

    def cell_moves(self, c, cur, nxt, left, last):
        """process vertex (r,c). cur: tuple incoming of row r; nxt: tuple incoming of row r+1.
        yields (cur', nxt', left')"""
        P, k = self.P, self.k
        I = cur[c] | (L if left else 0)
        deg_in = popc(I)
        opts = []
        if 'H' in P.edges and c < k - 1: opts.append('R')
        if not last:
            if 'V' in P.edges: opts.append('Dn')
            if 'D' in P.edges and c < k - 1: opts.append('DR')
            if 'A' in P.edges and c > 0: opts.append('DL')
        n = len(opts)
        for m in range(1 << n):
            O = {opts[i] for i in range(n) if m >> i & 1}
            if not P.okdeg(deg_in + len(O)):
                continue
            if P.nocol:
                if (I & L) and 'R' in O: continue
                if (I & U) and 'Dn' in O: continue
                if (I & UL) and 'DR' in O: continue
                if (I & UR) and 'DL' in O: continue
            if P.notri:
                if (I & L) and c >= 1 and (nxt[c-1] & U) and 'DL' in O: continue
                if (I & L) and (nxt[c] & UL) and 'Dn' in O: continue
                if 'R' in O and (I & U) and (cur[c+1] & UL): continue
                if 'R' in O and (I & UR) and (cur[c+1] & U): continue
            nx = list(nxt)
            ok = True
            if 'Dn' in O:
                nx[c] |= U
            if 'DR' in O:
                nx[c+1] |= UL
            if 'DL' in O:
                nx[c-1] |= UR
            for j in (c-1, c, c+1):
                if 0 <= j < k and popc(nx[j]) > P.maxdeg:
                    ok = False
            if not ok:
                continue
            # the next vertex in this row gets L; check capacity later at its processing
            cu = list(cur); cu[c] = 0
            if 'R' in O and popc(cu[c+1]) + 1 > P.maxdeg:
                continue
            yield tuple(cu), tuple(nx), ('R' in O)

    def row(self, start, last):
        """start: tuple incoming-from-above of the row (canonical). returns dict end_state->count
        end_state is canonical incoming-from-above of next row (all zeros if last)."""
        key = (start, last)
        if key in self.memo:
            return self.memo[key]
        k = self.k
        layer = {(start, (0,) * k, False): 1}
        for c in range(k):
            new = {}
            for (cur, nxt, left), cnt in layer.items():
                for cu, nx, lf in self.cell_moves(c, cur, nxt, left, last):
                    # canonicalise entries that are no longer needed in full
                    kk = (cu, nx, lf)
                    new[kk] = new.get(kk, 0) + cnt
            layer = new
        out = {}
        for (cur, nxt, left), cnt in layer.items():
            assert not left
            t = tuple(self.P.canon(x) for x in nxt)
            out[t] = out.get(t, 0) + cnt
        self.memo[key] = out
        return out

    def build(self):
        """returns states list, sparse M (list of dict), u index, v vector."""
        k = self.k
        s0 = (0,) * k
        idx = {s0: 0}
        states = [s0]
        M = []
        i = 0
        while i < len(states):
            s = states[i]
            row = self.row(s, False)
            d = {}
            for t, c in row.items():
                if t not in idx:
                    idx[t] = len(states); states.append(t)
                d[idx[t]] = c
            M.append(d)
            i += 1
        v = [sum(self.row(s, True).values()) for s in states]
        return states, M, 0, v

def count_direct(prob, n, k):
    """a(n) for n x k by direct DP (n>=1)."""
    st = Strip(prob, k)
    layer = {(0,) * k: 1}
    for r in range(n):
        last = (r == n - 1)
        new = {}
        for s, c in layer.items():
            for t, w in st.row(s, last).items():
                new[t] = new.get(t, 0) + c * w
        layer = new
    return sum(layer.values())
