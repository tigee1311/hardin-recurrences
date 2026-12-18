#!/usr/bin/env python3
"""Independent referee for Hardin 'clockwise 2x2 rotation' tables.

Written from the problem definition only.
T(n,k) = number of (n+1) x (k+1) 0/1 arrays where every 2x2 block
[[a,b],[d,c]] read clockwise "abcd" is a rotation of some string in P.
"""
import itertools, json, sys, time
from fractions import Fraction

TABLES = {
    'A259250': ['0000', '0011', '0111'],
    'A259297': ['0001', '0101', '0111'],
    'A259427': ['0000', '0001', '0011', '0111'],
    'A259515': ['0000', '0001', '0101', '0111'],
    'A259524': ['0000', '0001', '0011', '0101', '1111'],
}


def allowed_set(P):
    S = set()
    for s in P:
        for r in range(4):
            S.add(s[r:] + s[:r])
    return {tuple(int(ch) for ch in s) for s in S}


def block_ok(A, a, b, c, d):
    return (a, b, c, d) in A


# ---------- 1. brute force ----------
def brute(P, n, k):
    A = allowed_set(P)
    R, C = n + 1, k + 1
    cnt = 0
    for bits in itertools.product((0, 1), repeat=R * C):
        g = [bits[i * C:(i + 1) * C] for i in range(R)]
        ok = True
        for i in range(R - 1):
            for j in range(C - 1):
                if (g[i][j], g[i][j + 1], g[i + 1][j + 1], g[i + 1][j]) not in A:
                    ok = False
                    break
            if not ok:
                break
        if ok:
            cnt += 1
    return cnt


# ---------- 2. transfer matrix, state = full row ----------
def rows(k):
    C = k + 1
    return [tuple((r >> (C - 1 - j)) & 1 for j in range(C)) for r in range(1 << C)]


def transfer(P, k):
    """adjacency list: succ[r] = list of rows s that may follow row r."""
    A = allowed_set(P)
    R = rows(k)
    C = k + 1
    succ = []
    for r in R:
        lst = []
        for si, s in enumerate(R):
            if all((r[j], r[j + 1], s[j + 1], s[j]) in A for j in range(C - 1)):
                lst.append(si)
        succ.append(lst)
    return succ


def column(P, k, N, succ=None):
    """a(n) = T(n,k) for n = 1..N, exact; a(n) = 1^T M^n 1 = u M^(n-1) f
    with u = all-ones row, f = M * ones."""
    if succ is None:
        succ = transfer(P, k)
    D = len(succ)
    # pred lists so v_{t+1}[s] = sum_{r: r->s} v_t[r]
    pred = [[] for _ in range(D)]
    for r, lst in enumerate(succ):
        for s in lst:
            pred[s].append(r)
    v = [1] * D  # number of arrays with 1 row ending in each state
    out = []
    for n in range(1, N + 1):
        v = [sum(v[r] for r in pred[s]) for s in range(D)]
        out.append(sum(v))
    return out  # out[n-1] = a(n)


# ---------- 3. proof of a claim ----------
def check_claim(a, q, D):
    """a: list with a[n-1] = a(n) for n=1..len(a). q = c_1..c_d.
    Lemma: for n >= d+1, b(n) = u M^(n-1-d) g with g = (M^d - sum c_i M^(d-i)) f,
    so (b(n))_{n>=d+1} satisfies the characteristic-polynomial recurrence of M
    (order D). Zero on n = d+1 .. d+D  ==>  zero for all n >= d+1."""
    d = len(q)
    need = d + D
    assert len(a) >= need, (len(a), need)
    for n in range(d + 1, d + D + 1):
        b = a[n - 1] - sum(q[i - 1] * a[n - i - 1] for i in range(1, d + 1))
        if b != 0:
            return False, n
    return True, None


# ---------- 4. minimality ----------
P61 = (1 << 61) - 1


def det_mod(Mat, p):
    M = [[x % p for x in row] for row in Mat]
    n = len(M)
    det = 1
    for c in range(n):
        piv = next((r for r in range(c, n) if M[r][c]), None)
        if piv is None:
            return 0
        if piv != c:
            M[c], M[piv] = M[piv], M[c]
            det = -det
        det = det * M[c][c] % p
        inv = pow(M[c][c], p - 2, p)
        for r in range(c + 1, n):
            if M[r][c]:
                f = M[r][c] * inv % p
                M[r] = [(x - f * y) % p for x, y in zip(M[r], M[c])]
    return det % p


def det_exact(Mat):
    n = len(Mat)
    M = [[Fraction(x) for x in row] for row in Mat]
    det = Fraction(1)
    for c in range(n):
        piv = next((r for r in range(c, n) if M[r][c] != 0), None)
        if piv is None:
            return Fraction(0)
        if piv != c:
            M[c], M[piv] = M[piv], M[c]
            det = -det
        det *= M[c][c]
        for r in range(c + 1, n):
            if M[r][c] != 0:
                f = M[r][c] / M[c][c]
                M[r] = [x - f * y for x, y in zip(M[r], M[c])]
    return det


def berlekamp_massey(s, p):
    """linear complexity of s over GF(p)."""
    C = [1]; B = [1]; L = 0; m = 1; b = 1
    for n in range(len(s)):
        dlt = s[n]
        for i in range(1, L + 1):
            dlt = (dlt + C[i] * s[n - i]) % p
        if dlt == 0:
            m += 1
            continue
        T = C[:]
        coef = dlt * pow(b, p - 2, p) % p
        if len(C) < len(B) + m:
            C += [0] * (len(B) + m - len(C))
        for i in range(len(B)):
            C[i + m] = (C[i + m] - coef * B[i]) % p
        if 2 * L <= n:
            L = n + 1 - L; B = T; b = dlt; m = 1
        else:
            m += 1
    return L


def minimality(a, q):
    """Proof: H(m) = [a(m+i+j)]_{i,j=0..d-1}. For m >= 1 every entry of the
    last column of H(m+1) is a(m+i+d) with m+i+d >= d+1, so by the (proved)
    recurrence H(m+1) = H(m) * Comp, det(Comp) = (-1)^(d-1) c_d. Hence if
    c_d != 0 and det H(1) != 0 then det H(m) != 0 for every m >= 1.
    A recurrence of order e < d holding for all n >= N would force rank
    H(m) <= e < d for m >= N (each column j >= e is a combination of the
    previous e). So no recurrence of smaller order holds from any point.
    (If c_d = 0 the claim trivially is not minimal.)"""
    d = len(q)
    if q[-1] == 0:
        return False, 'c_d = 0'
    H = [[a[(1 + i + j) - 1] for j in range(d)] for i in range(d)]
    dm = det_mod(H, P61)
    if dm != 0:
        return True, 'det H(1) != 0 mod 2^61-1'
    de = det_exact(H)
    if de != 0:
        return True, 'det H(1) != 0 exactly'
    return False, 'det H(1) = 0'
