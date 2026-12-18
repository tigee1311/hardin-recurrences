# Referee report, clockwise 2x2 rotation tables (A259250, A259297, A259427, A259515, A259524)

## Status

claims.json was never written to this folder. I polled for about 30 minutes (00:28 to 00:57 UTC Dec 17) and it did not appear. No claim under review has been checked yet. I did not read engine/, inventory.json, notes.md or any results file.

Everything is built and tested. Once claims.json is in this folder, run

    cd referee && python3 run_claims.py            # reads claims.json, writes referee_results.json

and it prints PROVED/FAILED, minimal yes/no and mutation results for every claim.

## Method (written from the definition only)

ref.py

1. Allowed blocks are every cyclic shift of every string in P. A block [[a,b],[d,c]] is read as (a,b,c,d).
2. Brute force. brute() (pure Python) and brute_np.py (numpy, every one of the 2^((n+1)(k+1)) arrays, every 2x2 block checked).
3. Transfer matrix. The state is the full current row, 2^(k+1) states, no lumping. Row r may be followed by row s when every block (r[j], r[j+1], s[j+1], s[j]) is allowed. a(n) = 1^T M^n 1 = u M^(n-1) f with u = all ones and f = M 1, in exact Python integers.
4. Proof of a claim with coefficients c_1..c_d. For n >= d+1, b(n) = a(n) - sum c_i a(n-i) = u M^(n-1-d) g with g = (M^d - sum c_i M^(d-i)) f. So b(n), n >= d+1, satisfies the characteristic polynomial recurrence of M, which has order D = 2^(k+1). The checker verifies b(n) = 0 exactly for n = d+1 .. d+D. That gives b(n) = 0 for all n >= d+1.
5. Minimality, a rigorous argument. Let H(m) = [a(m+i+j)] for i,j = 0..d-1. For m >= 1 the recurrence gives H(m+1) = H(m) Comp, where det Comp = (-1)^(d-1) c_d. So if c_d != 0 and det H(1) != 0, then det H(m) != 0 for every m >= 1. A recurrence of order e < d holding for all n >= N would force rank H(m) <= e for m >= N. So the claim is minimal from every starting point. det H(1) is computed mod 2^61-1, where nonzero is a proof, with an exact Fraction fallback. As an extra heuristic cross-check, Berlekamp-Massey mod 2^61-1 runs on the terms n = d+1 .. 2D+20.
6. Mutation test. For 8 random claims, c_1, c_d and one random coefficient are each shifted by +1 and by -1, and the checker must reject every one.

## Validation done

* The sanity data matches exactly. A259250, A259297, A259515 and A259524 at k=1 for n = 1..6, and A259427 at k=2 for n = 1..6 (sanity.py).
* Numpy brute force against the transfer matrix for all five tables, every n,k <= 4. That is 80 values, including the 2^25 arrays at n=k=4, with 0 mismatches (brute_np.out).
* Self-test on recurrences I derived myself, not the claims (selftest_claims.json). That covers 15 columns, k = 1..3, for all five tables. All 15 are PROVED and minimal. Orders: A259250 2,4,4. A259297 2,3,6. A259427 2,6,8. A259515 3,4,10. A259524 3,5,10. All 40 mutations were rejected (selftest_results.json). These orders are my own and are not checked against anyone's claims.
* Speed. Building the transfer matrix plus 2D+20 terms takes 0.8 s at k=7 (D=256) and 8 s at k=8 (D=512). k=9 is feasible in a few minutes. k >= 10 would need a faster builder.

## Claims table

Pending. claims.json is missing.

## Files

ref.py (core), sanity.py, brute_np.py and brute_np.out, run_claims.py (driver), selftest_make.py, selftest_claims.json, selftest_results.json
