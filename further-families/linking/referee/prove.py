"""Rigorous check of each stated recurrence using the lumped transfer matrices in mats/.
For n >= 1, a(n) = u M^(n-1) v exactly (M: D x D after exact lumping).
b(n) = a(n) - sum_{i=1..d} q_i a(n-i).  For n >= d+1, b(n) = u M^(n-1-d) Q(M) v with
Q(x) = x^d - sum q_i x^(d-i), so c(j) = b(d+1+j) = u M^j w satisfies the characteristic
polynomial of M (degree D).  Hence D consecutive zeros b(n0..n0+D-1) with n0 >= d+2 force
b(n) = 0 for every n >= n0.  The finitely many n between the stated onset and n0 are checked
directly.
"""
import json, pickle, sys
from config import entries
from lump import seq

P_BM = (1 << 61) - 1

def rank_mod(A, p):
    A = [r[:] for r in A]
    rk = 0; ncol = len(A[0]) if A else 0
    for c in range(ncol):
        piv = None
        for r in range(rk, len(A)):
            if A[r][c] % p:
                piv = r; break
        if piv is None: continue
        A[rk], A[piv] = A[piv], A[rk]
        inv = pow(A[rk][c], p - 2, p)
        A[rk] = [x * inv % p for x in A[rk]]
        for r in range(len(A)):
            if r != rk and A[r][c]:
                f = A[r][c]
                A[r] = [(x - f * y) % p for x, y in zip(A[r], A[rk])]
        rk += 1
    return rk

def bm_mod(s, p):
    """Berlekamp-Massey over GF(p); returns linear complexity."""
    C = [1]; B = [1]; L = 0; m = 1; b = 1
    for n in range(len(s)):
        d = s[n] % p
        for i in range(1, L + 1):
            d = (d + C[i] * s[n - i]) % p
        if d == 0:
            m += 1; continue
        T = C[:]
        coef = d * pow(b, p - 2, p) % p
        if len(C) < len(B) + m: C += [0] * (len(B) + m - len(C))
        for i in range(len(B)):
            C[i + m] = (C[i + m] - coef * B[i]) % p
        if 2 * L <= n:
            L = n + 1 - L; B = T; b = d; m = 1
        else:
            m += 1
    return L

report = []
for E in entries():
    an = E['anum']
    mat = pickle.load(open(f"mats/{an}.pkl", 'rb'))
    M, u, v = mat['M'], mat['u'], mat['v']
    D = len(M)
    emp = E['emp']
    q = emp['coeffs']; d = emp['order']
    off = E['offset']
    odd = []
    if len(q) != d:
        odd.append(f"coefficient list has {len(q)} entries but order {d}")
        d = len(q)
    stated = emp['onset_n_gt']
    o_eff = stated if stated is not None else off - 1 + d
    n0 = max(d + 2, o_eff + 1)
    N = n0 + 2 * max(D, d) + 20
    terms = seq(M, u, v, N)            # a(1..N)
    a = {n + 1: x for n, x in enumerate(terms)}
    if off == 0:
        a[0] = 1
    # data agreement
    f = E['first12']
    mine = [a[n] for n in range(off, off + len(f))]
    data_ok = (mine == f)
    def b(n):
        return a[n] - sum(q[i - 1] * a[n - i] for i in range(1, d + 1))
    zeros_block = all(b(n) == 0 for n in range(n0, n0 + D))
    gap = list(range(o_eff + 1, n0))
    gap_fail = [n for n in gap if b(n) != 0]
    proved = zeros_block and not gap_fail
    # failures anywhere in computed range (for disproof info)
    first_fail = None
    if not proved:
        for n in range(o_eff + 1, N + 1):
            if b(n) != 0:
                first_fail = n; break
    # onset analysis
    lowest = off + d          # smallest n at which all of a(n-d..n) exist
    onset_info = {}
    if proved:
        # true onset: smallest m with b(n)=0 for all n>m, restricted to n >= lowest
        m = o_eff
        while m >= lowest and b(m) == 0:
            m -= 1
        true_onset = m   # recurrence holds for all n > m (within existing terms)
        if true_onset < lowest:
            true_onset_desc = f"holds for every n >= {lowest} (all n where terms exist)"
        else:
            true_onset_desc = f"holds for n > {true_onset}, fails at n = {true_onset}"
        if stated is None:
            onset_correct = (true_onset < lowest)
            onset_note = ("no onset stated; holds from the first n where all terms exist"
                          if onset_correct else f"no onset stated but recurrence FAILS at n={true_onset}")
        else:
            onset_correct = (true_onset == stated) or (stated < lowest and true_onset < lowest)
            if stated < lowest:
                onset_note = f"stated onset {stated} is below first possible n {lowest}"
            elif true_onset == stated:
                onset_note = f"exact: holds for n > {stated} and fails at n = {stated}"
            else:
                onset_note = f"stated onset {stated} not tight: {true_onset_desc}"
        onset_info = dict(true_onset=(true_onset if true_onset >= lowest else None),
                          onset_correct=onset_correct, note=onset_note)
        # with the convention a(0)=1 for offset-1 sequences (informational only)
        if off == 1:
            a[0] = 1
            onset_info['holds_at_n_eq_d_with_a0_1'] = (b(d) == 0)
            del a[0]
    else:
        onset_info = dict(true_onset=None, onset_correct=None, note=f"recurrence fails; first failure at n={first_fail}")
    # minimal order check (mod p lower bound on Q-linear complexity of tail)
    tail = [a[n] % P_BM for n in range(n0, N + 1)]
    lc = bm_mod(tail, P_BM)
    # rigorous minimality test: d-column Hankel matrix of the tail has full column rank mod p
    # => full rank over Q => no recurrence of order < d holds for all n >= n0.
    H = [[a[n0 + i + j] % P_BM for j in range(d)] for i in range(N - n0 - d + 1)]
    rk = rank_mod(H, P_BM)
    minimal = (rk == d)
    if not minimal:
        odd.append(f"Hankel rank mod p is {rk} < order {d}; BM mod p linear complexity {lc}: stated order may not be minimal")
    rec = dict(anum=an, table=E['table'], kind=E['kind'], width=E['width'], edges=E['edges'],
               maxdeg=E['maxdeg'], no3loops=E['notri'], nocollinear=E['nocol'], offset=off,
               order=d, stated_onset=stated, effective_onset=o_eff,
               raw_states=mat['D0'], lumped_states=D, n0=n0, zero_block=[n0, n0 + D - 1],
               direct_checked=gap, data_first12_match=data_ok, proved=proved,
               first_failure=first_fail, tail_linear_complexity_modp=lc, order_minimal=minimal, odd=odd, **onset_info)
    report.append(rec)
    print(an, 'D', D, 'd', d, 'proved', proved, 'data', data_ok, '|', onset_info.get('note'), '| minimal', minimal, 'lc', lc, odd, flush=True)

json.dump(report, open('report.json', 'w'), indent=1)
# also dump exact terms (first 40) for reference
