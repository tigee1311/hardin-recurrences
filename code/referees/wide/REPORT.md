# Wide referee report (k = 6 and 7)

Independent referee, written from scratch in this folder (`wref.py`, `run.py`). The prover's code in `../../hardin/` was not read. Brute force reuses `../brute.c` (compiled to /tmp).

## Result

**64 of 64 records PASS.** No failures. Mutation control rejects every perturbed recurrence (q[0] plus or minus 1 on 5 records via the full checker, see `mutation.log`, and q[0]+1 on all 64 records inside the main run). Total CPU about 397 s on 4 processes.

## Method

1. Automaton. State (A, B) is the last two rows as k-bit integers, with A = NONE for the first row. Invariant: every cell above row B is valid. Appending row C is allowed iff every cell of B has its equal-neighbour count in S given A above and C below (cells outside the array ignored). Final weight of (A, B) is 1 iff row B is valid with nothing below. Initial vector x = indicator of (NONE, B) with bit 0 of B equal to 0 (upper left entry 0). Then a(n) = x M^(n-1) g, so c = 1. Validity of all triples (A, B, C) is computed by splitting the count into the contributions from the row above, the same row and the row below (numpy). Only states reachable from x are kept. My state count is the prover's count plus 2^(k-1) because the first-row states (NONE, B) are separate.

2. Exact reduction by alternating lumping.
   * Forward lumping of (M, g). Start from the partition by g value and refine by the signature (current block, multiset of (block of successor, summed weight)) until the number of blocks is stable. The fixpoint P satisfies, for every pair of blocks B and C, that sum over t in C of M[s,t] is the same for all s in B, and g is constant on blocks. With V the 0/1 state-by-block matrix this says M V = V M' and g = V g', hence M^m g = V M'^m g' and a(n) = (x V) M'^(n-1) g'. Exact identity, no approximation.
   * Backward lumping is the same construction applied to (M^T, x). It gives M^T V = V N and x = V x', so a(n) = g^T (M^T)^(n-1) x = (V^T g)^T N^(n-1) x', which is again a representation of the same sequence with matrix N^T.
   * The two are alternated until neither changes the dimension. D'' is the final dimension. Each step is an exact identity between integer linear representations, so the composition is exact.
   * Independent consistency check: the first 20 terms (or all computed terms if fewer) from the unreduced automaton equal those from the reduced one for every record.

3. Proof criterion. With a(n) = u M''^(n-1) f of dimension D'' and L = len(q), for n >= L+1 we have b(n) = u M''^(n-1-L) Q(M'') f with Q(z) = z^L - sum q_i z^(L-i). So b(n), n >= L+1, is u M''^m z with m = n-1-L, which satisfies the characteristic-polynomial recurrence of M'' of order D'' forward from m = 0. Hence D'' consecutive zeros of b starting at some n0 >= L+1 force b(n) = 0 for all n >= n0. For every record my_onset >= L+1, so the range between my_onset and c+L is empty and no extra direct check was needed.

4. Checks per record, exact Python integers throughout.
   * a(1..12) from the reduced automaton equal `first`.
   * Brute force (`brute.c`) for all n with n*k <= 21 (n = 1..3 for both k = 6 and k = 7) equals the transfer-matrix values.
   * b(n) = 0 for every n in [my_onset, my_onset + D'' + 3], that is D''+4 consecutive zeros.
   * Sharpness b(my_onset - 1) != 0 whenever my_onset - 1 >= L + 1. In 11 records my_onset = L + 1, the first index where b is defined, so sharpness is n/a and the onset is trivially least.
   * Mutation: recurrence with q[0]+1 must give a nonzero b somewhere in the checked range.

## Notes

* D'' exceeds the prover's `lumped` by 1 for 3 records (A302081 row, A301884 row, A300944 column; D'' = 2048, 2048, 2049 vs 2047, 2047, 2048). This only lengthens my check range and does not affect validity. Usually my D'' is smaller than `lumped` because of the extra backward pass.
* One harness bug was found and fixed during the run. For A301790 column k=6 the unreduced-versus-reduced comparison compared 20 terms against a list of only 17, so it reported a spurious mismatch. After the fix the record passes (the 17 computed terms agree with the unreduced automaton and with tm_ref.py from the earlier referee, checked to n = 20).

## Per-record table

Columns: i (index in wide_claims.json), states (reachable, mine), D'' (my reduced dimension), lumped (prover), L = len(q), onset = my_onset, zero range checked, first12, brute force (number of n checked), reduced vs unreduced, zeros, sharpness, mutation q[0]+1, verdict, seconds.

| i | table | kind | k | S | adj | states | D'' | lumped | L | onset | zeros checked | first12 | brute | red | zeros | sharp | mut | verdict | s |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | A300472 | column | 6 | 0123 | hva | 3308 | 302 | 420 | 167 | 170 | 170..475 | ok | ok (3) | ok | ok | ok | rej | PASS | 0.7 |
| 1 | A300215 | column | 6 | 01234578 | king | 4128 | 385 | 436 | 319 | 320 | 320..708 | ok | ok (3) | ok | ok | n/a | rej | PASS | 2.0 |
| 2 | A300646 | column | 6 | 2345 | hva | 3442 | 563 | 796 | 438 | 442 | 442..1008 | ok | ok (3) | ok | ok | ok | rej | PASS | 1.7 |
| 3 | A300804 | column | 6 | 01234 | hva | 4128 | 163 | 190 | 85 | 88 | 88..254 | ok | ok (3) | ok | ok | ok | rej | PASS | 0.6 |
| 4 | A300776 | column | 6 | 2346 | hva | 3442 | 835 | 1109 | 587 | 590 | 590..1428 | ok | ok (3) | ok | ok | ok | rej | PASS | 3.8 |
| 5 | A300811 | column | 6 | 01235 | hva | 4128 | 666 | 920 | 410 | 415 | 415..1084 | ok | ok (3) | ok | ok | ok | rej | PASS | 2.9 |
| 6 | A300506 | column | 6 | 0134 | hva | 3887 | 1741 | 1784 | 1422 | 1432 | 1432..3176 | ok | ok (3) | ok | ok | ok | rej | PASS | 16.8 |
| 7 | A300923 | column | 6 | 02345 | hva | 4126 | 879 | 1134 | 669 | 676 | 676..1558 | ok | ok (3) | ok | ok | ok | rej | PASS | 8.7 |
| 8 | A300539 | column | 6 | 0234 | hva | 4126 | 1432 | 1686 | 925 | 931 | 931..2366 | ok | ok (3) | ok | ok | ok | rej | PASS | 24.2 |
| 9 | A301400 | column | 6 | 23456 | hva | 3442 | 471 | 638 | 351 | 356 | 356..830 | ok | ok (3) | ok | ok | ok | rej | PASS | 1.1 |
| 10 | A301443 | column | 6 | 012346 | hva | 4128 | 161 | 227 | 97 | 99 | 99..263 | ok | ok (3) | ok | ok | ok | rej | PASS | 0.6 |
| 11 | A300888 | column | 6 | 01345 | hva | 4128 | 1675 | 1845 | 1241 | 1248 | 1248..2926 | ok | ok (3) | ok | ok | ok | rej | PASS | 27.7 |
| 12 | A301531 | column | 6 | 023456 | hva | 4126 | 711 | 904 | 529 | 536 | 536..1250 | ok | ok (3) | ok | ok | ok | rej | PASS | 4.7 |
| 13 | A301662 | column | 6 | 014 | hv | 460 | 20 | 21 | 18 | 19 | 19..42 | ok | ok (3) | ok | ok | n/a | rej | PASS | 0.1 |
| 14 | A301784 | column | 6 | 0123 | hv | 4128 | 21 | 21 | 20 | 21 | 21..45 | ok | ok (3) | ok | ok | n/a | rej | PASS | 0.7 |
| 15 | A301790 | column | 6 | 01 | ha | 428 | 7 | 15 | 6 | 7 | 7..17 | ok | ok (3) | ok | ok | n/a | rej | PASS | 0.0 |
| 16 | A301790 | row | 6 | 01 | haT | 655 | 30 | 44 | 3 | 7 | 7..40 | ok | ok (3) | ok | ok | ok | rej | PASS | 0.1 |
| 17 | A301884 | column | 6 | 013 | ha | 2412 | 71 | 154 | 32 | 34 | 34..108 | ok | ok (3) | ok | ok | ok | rej | PASS | 0.1 |
| 18 | A301498 | column | 6 | 013456 | hva | 4128 | 1367 | 1630 | 900 | 907 | 907..2277 | ok | ok (3) | ok | ok | ok | rej | PASS | 13.5 |
| 19 | A301964 | column | 6 | 014 | ha | 552 | 20 | 34 | 11 | 13 | 13..36 | ok | ok (3) | ok | ok | ok | rej | PASS | 0.1 |
| 20 | A301964 | row | 6 | 014 | haT | 955 | 82 | 122 | 27 | 33 | 33..118 | ok | ok (3) | ok | ok | ok | rej | PASS | 0.1 |
| 21 | A302010 | column | 6 | 0123 | ha | 4128 | 25 | 29 | 10 | 13 | 13..41 | ok | ok (3) | ok | ok | ok | rej | PASS | 0.6 |
| 22 | A302010 | row | 6 | 0123 | haT | 4128 | 68 | 164 | 32 | 37 | 37..108 | ok | ok (3) | ok | ok | ok | rej | PASS | 0.6 |
| 23 | A302081 | column | 6 | 0134 | ha | 2508 | 75 | 189 | 32 | 34 | 34..112 | ok | ok (3) | ok | ok | ok | rej | PASS | 0.1 |
| 24 | A300966 | column | 6 | 02346 | hva | 4126 | 1429 | 1706 | 968 | 973 | 973..2405 | ok | ok (3) | ok | ok | ok | rej | PASS | 27.0 |
| 25 | A302265 | column | 6 | 0123 | hda | 3203 | 301 | 405 | 262 | 266 | 266..570 | ok | ok (3) | ok | ok | ok | rej | PASS | 0.6 |
| 26 | A300944 | column | 6 | 01346 | hva | 4128 | 2049 | 2048 | 2048 | 2049 | 2049..4101 | ok | ok (3) | ok | ok | n/a | rej | PASS | 35.1 |
| 27 | A302265 | row | 6 | 0123 | hdaT | 4128 | 842 | 932 | 824 | 826 | 826..1671 | ok | ok (3) | ok | ok | ok | rej | PASS | 6.8 |
| 28 | A302965 | column | 6 | 01236 | hda | 3799 | 350 | 473 | 285 | 289 | 289..642 | ok | ok (3) | ok | ok | ok | rej | PASS | 0.8 |
| 29 | A303456 | column | 6 | 012346 | hda | 4128 | 189 | 223 | 143 | 144 | 144..336 | ok | ok (3) | ok | ok | n/a | rej | PASS | 0.8 |
| 30 | A303456 | row | 6 | 012346 | hdaT | 4128 | 412 | 499 | 267 | 269 | 269..684 | ok | ok (3) | ok | ok | ok | rej | PASS | 2.1 |
| 31 | A302965 | row | 6 | 01236 | hdaT | 4128 | 840 | 931 | 822 | 824 | 824..1667 | ok | ok (3) | ok | ok | ok | rej | PASS | 6.9 |
| 32 | A301884 | row | 6 | 013 | haT | 4126 | 2048 | 2047 | 2038 | 2040 | 2040..4091 | ok | ok (3) | ok | ok | ok | rej | PASS | 25.7 |
| 33 | A302081 | row | 6 | 0134 | haT | 4126 | 2048 | 2047 | 1524 | 1526 | 1526..3577 | ok | ok (3) | ok | ok | ok | rej | PASS | 28.5 |
| 34 | A300472 | column | 7 | 0123 | hva | 12484 | 1025 | 1492 | 514 | 517 | 517..1545 | ok | ok (3) | ok | ok | ok | rej | PASS | 19.5 |
| 35 | A300215 | column | 7 | 01234578 | king | 16448 | 1469 | 1694 | 1166 | 1167 | 1167..2639 | ok | ok (3) | ok | ok | n/a | rej | PASS | 113.2 |
| 36 | A301906 | column | 6 | 023 | ha | 518 | 43 | 86 | 20 | 22 | 22..68 | ok | ok (3) | ok | ok | ok | rej | PASS | 0.0 |
| 37 | A301951 | column | 6 | 123 | ha | 3104 | 72 | 88 | 26 | 29 | 29..104 | ok | ok (3) | ok | ok | ok | rej | PASS | 0.2 |
| 38 | A301407 | column | 6 | 012345 | hva | 4128 | 39 | 50 | 22 | 24 | 24..66 | ok | ok (3) | ok | ok | ok | rej | PASS | 0.8 |
| 39 | A302163 | column | 6 | 013 | hda | 438 | 45 | 52 | 15 | 27 | 27..75 | ok | ok (3) | ok | ok | ok | rej | PASS | 0.1 |
| 40 | A302150 | column | 6 | 0234 | ha | 676 | 44 | 59 | 7 | 10 | 10..57 | ok | ok (3) | ok | ok | ok | rej | PASS | 0.1 |
| 41 | A302163 | row | 6 | 013 | hdaT | 674 | 70 | 78 | 35 | 46 | 46..119 | ok | ok (3) | ok | ok | ok | rej | PASS | 0.0 |
| 42 | A302515 | column | 6 | 0145 | hda | 212 | 19 | 22 | 8 | 13 | 13..35 | ok | ok (3) | ok | ok | ok | rej | PASS | 0.1 |
| 43 | A302515 | row | 6 | 0145 | hdaT | 397 | 42 | 51 | 23 | 30 | 30..75 | ok | ok (3) | ok | ok | ok | rej | PASS | 0.1 |
| 44 | A302623 | column | 6 | 0126 | hda | 969 | 51 | 64 | 21 | 28 | 28..82 | ok | ok (3) | ok | ok | ok | rej | PASS | 0.1 |
| 45 | A302623 | row | 6 | 0126 | hdaT | 1733 | 63 | 84 | 29 | 36 | 36..102 | ok | ok (3) | ok | ok | ok | rej | PASS | 0.1 |
| 46 | A302415 | row | 6 | 0125 | hdaT | 2336 | 141 | 207 | 79 | 87 | 87..231 | ok | ok (3) | ok | ok | ok | rej | PASS | 0.2 |
| 47 | A302635 | column | 6 | 0136 | hda | 576 | 81 | 88 | 54 | 66 | 66..150 | ok | ok (3) | ok | ok | ok | rej | PASS | 0.1 |
| 48 | A299654 | column | 6 | 0123456 | king | 4128 | 134 | 139 | 89 | 90 | 90..227 | ok | ok (3) | ok | ok | n/a | rej | PASS | 0.8 |
| 49 | A302635 | row | 6 | 0136 | hdaT | 931 | 119 | 136 | 81 | 87 | 87..209 | ok | ok (3) | ok | ok | ok | rej | PASS | 0.1 |
| 50 | A303182 | row | 6 | 01256 | hdaT | 2400 | 144 | 225 | 84 | 91 | 91..238 | ok | ok (3) | ok | ok | ok | rej | PASS | 0.1 |
| 51 | A303421 | column | 6 | 012345 | hda | 4128 | 47 | 47 | 31 | 32 | 32..82 | ok | ok (3) | ok | ok | n/a | rej | PASS | 0.7 |
| 52 | A303421 | row | 6 | 012345 | hdaT | 4128 | 62 | 68 | 44 | 45 | 45..110 | ok | ok (3) | ok | ok | n/a | rej | PASS | 0.7 |
| 53 | A301906 | column | 7 | 023 | ha | 2172 | 110 | 292 | 30 | 34 | 34..147 | ok | ok (3) | ok | ok | ok | rej | PASS | 0.3 |
| 54 | A302150 | column | 7 | 0234 | ha | 2880 | 175 | 279 | 51 | 55 | 55..233 | ok | ok (3) | ok | ok | ok | rej | PASS | 0.4 |
| 55 | A302163 | column | 7 | 013 | hda | 963 | 64 | 82 | 27 | 40 | 40..107 | ok | ok (3) | ok | ok | ok | rej | PASS | 0.3 |
| 56 | A302163 | row | 7 | 013 | hdaT | 1722 | 136 | 175 | 80 | 90 | 90..229 | ok | ok (3) | ok | ok | ok | rej | PASS | 0.3 |
| 57 | A302515 | column | 7 | 0145 | hda | 454 | 31 | 37 | 15 | 22 | 22..56 | ok | ok (3) | ok | ok | ok | rej | PASS | 0.2 |
| 58 | A302515 | row | 7 | 0145 | hdaT | 896 | 75 | 95 | 50 | 56 | 56..134 | ok | ok (3) | ok | ok | ok | rej | PASS | 0.2 |
| 59 | A302623 | column | 7 | 0126 | hda | 2703 | 96 | 128 | 35 | 44 | 44..143 | ok | ok (3) | ok | ok | ok | rej | PASS | 0.4 |
| 60 | A301951 | column | 7 | 123 | ha | 12352 | 211 | 264 | 43 | 48 | 48..262 | ok | ok (3) | ok | ok | ok | rej | PASS | 2.1 |
| 61 | A302623 | row | 7 | 0126 | hdaT | 5828 | 130 | 193 | 51 | 63 | 63..196 | ok | ok (3) | ok | ok | ok | rej | PASS | 0.5 |
| 62 | A301407 | column | 7 | 012345 | hva | 16448 | 99 | 126 | 45 | 48 | 48..150 | ok | ok (3) | ok | ok | ok | rej | PASS | 4.8 |
| 63 | A303421 | column | 7 | 012345 | hda | 16448 | 113 | 119 | 58 | 59 | 59..175 | ok | ok (3) | ok | ok | n/a | rej | PASS | 4.9 |

Totals: 64 PASS, 0 FAIL out of 64.
