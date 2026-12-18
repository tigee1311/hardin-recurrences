# Independent referee report, unequal-neighbour tables (29 records)

Code written independently (ref.py, sanity.py, run.py, extra.py). Only hardin/results_unequal.json was read from hardin/. Nothing from referee/ outside this folder was read.

## Method

- Automaton: state = (previous row, current row) as k-bit masks. The top row (with upper-left bit 0) is checked against the row below. Each appended row validates the middle row against both of its neighbouring rows. f checks the last row against the row above. a(1) is counted directly. For n >= 2, a(n) = u M^(n-2) f. D_full = number of states reachable from the initial states.
- Exact forward lumping: coarsest partition with f constant on blocks and successor-counts-per-block constant within each block (partition refinement). M C = C M' and f = C f' are re-verified state by state, so u M^m f = (uC) M'^m f'. Lumped terms were also cross-checked against the unlumped automaton for n <= 45.
- Proof: b(n) = a(n) - sum q_i a(n-i) = u' M'^(n-2-d) g for n >= d+2. So b satisfies the Cayley-Hamilton recurrence of M' (order D_lumped, also valid for singular M'). b = 0 on the D_lumped consecutive n starting at n0 = max(d+2, onset) gives b = 0 for all n >= n0. The n with onset <= n < n0 were checked directly. All arithmetic uses exact Python ints.
- Sanity: brute force equals the automaton for all n,k <= 4 in all 5 tables. All 5 tables are transpose-symmetric for n,k <= 4. The first 21 antidiagonal terms of A303727 match the OEIS data exactly.
- Redundant check: each recurrence holds directly for all n from onset to 300.

## Per-record results

| table | k | order d | onset | D_full | D_lumped | verified window | result | onset minimal? |
|---|---|---|---|---|---|---|---|---|
| A316808 | 1 | 1 | 2 | 4 | 1 | n in [2,3] (1 CH terms) | PASS | vacuous (onset-1 < d+1) |
| A316808 | 2 | 1 | 2 | 16 | 1 | n in [2,3] (1 CH terms) | PASS | vacuous (onset-1 < d+1) |
| A316808 | 3 | 4 | 5 | 64 | 4 | n in [5,9] (4 CH terms) | PASS | vacuous (onset-1 < d+1) |
| A316808 | 4 | 7 | 8 | 256 | 11 | n in [8,19] (11 CH terms) | PASS | vacuous (onset-1 < d+1) |
| A316808 | 5 | 22 | 23 | 1024 | 42 | n in [23,65] (42 CH terms) | PASS | vacuous (onset-1 < d+1) |
| A316808 | 6 | 59 | 60 | 4096 | 138 | n in [60,198] (138 CH terms) | PASS | vacuous (onset-1 < d+1) |
| A318214 | 1 | 2 | 3 | 4 | 2 | n in [3,5] (2 CH terms) | PASS | vacuous (onset-1 < d+1) |
| A318214 | 2 | 8 | 9 | 15 | 8 | n in [9,17] (8 CH terms) | PASS | vacuous (onset-1 < d+1) |
| A318214 | 3 | 32 | 34 | 64 | 32 | n in [34,65] (32 CH terms) | PASS | minimal (fails at onset-1) |
| A303727 | 1 | 1 | 2 | 4 | 1 | n in [2,3] (1 CH terms) | PASS | vacuous (onset-1 < d+1) |
| A303727 | 2 | 4 | 6 | 16 | 4 | n in [6,9] (4 CH terms) | PASS | minimal (fails at onset-1) |
| A303727 | 3 | 6 | 10 | 38 | 9 | n in [10,18] (9 CH terms) | PASS | minimal (fails at onset-1) |
| A303727 | 4 | 6 | 9 | 113 | 12 | n in [9,20] (12 CH terms) | PASS | minimal (fails at onset-1) |
| A303727 | 5 | 8 | 13 | 340 | 19 | n in [13,31] (19 CH terms) | PASS | minimal (fails at onset-1) |
| A303727 | 6 | 9 | 16 | 1026 | 31 | n in [16,46] (31 CH terms) | PASS | minimal (fails at onset-1) |
| A303727 | 7 | 10 | 19 | 3168 | 53 | n in [19,71] (53 CH terms) | PASS | minimal (fails at onset-1) |
| A317525 | 1 | 1 | 2 | 4 | 1 | n in [2,3] (1 CH terms) | PASS | vacuous (onset-1 < d+1) |
| A317525 | 2 | 1 | 2 | 16 | 1 | n in [2,3] (1 CH terms) | PASS | vacuous (onset-1 < d+1) |
| A317525 | 3 | 4 | 5 | 64 | 4 | n in [5,9] (4 CH terms) | PASS | vacuous (onset-1 < d+1) |
| A317525 | 4 | 7 | 8 | 256 | 11 | n in [8,19] (11 CH terms) | PASS | vacuous (onset-1 < d+1) |
| A317525 | 5 | 22 | 23 | 1024 | 42 | n in [23,65] (42 CH terms) | PASS | vacuous (onset-1 < d+1) |
| A317525 | 6 | 59 | 60 | 4096 | 138 | n in [60,198] (138 CH terms) | PASS | vacuous (onset-1 < d+1) |
| A317517 | 1 | 1 | 2 | 4 | 1 | n in [2,3] (1 CH terms) | PASS | vacuous (onset-1 < d+1) |
| A317517 | 2 | 1 | 2 | 16 | 1 | n in [2,3] (1 CH terms) | PASS | vacuous (onset-1 < d+1) |
| A317517 | 3 | 3 | 4 | 64 | 3 | n in [4,7] (3 CH terms) | PASS | vacuous (onset-1 < d+1) |
| A317517 | 4 | 3 | 4 | 256 | 4 | n in [4,8] (4 CH terms) | PASS | vacuous (onset-1 < d+1) |
| A317517 | 5 | 8 | 9 | 1024 | 9 | n in [9,18] (9 CH terms) | PASS | vacuous (onset-1 < d+1) |
| A317517 | 6 | 15 | 16 | 4096 | 17 | n in [16,33] (17 CH terms) | PASS | vacuous (onset-1 < d+1) |
| A317517 | 7 | 34 | 35 | 16384 | 37 | n in [35,72] (37 CH terms) | PASS | vacuous (onset-1 < d+1) |

**PASS 29, FAIL 0**

## Mutation control

I ran four mutations on every record: q[0]+1, q[-1]-1, q[d//2]+1 and onset moved one earlier. The checker rejected all of them, 116 of 116.
- For 8 records (A303727 k=2..7, A318214 k=3, and implicitly the minimality test) the onset-1 rejection is substantive, because the recurrence really fails at n = onset-1.
- For the other 21 records onset = d+1. Moving the onset earlier would need a(0), so that rejection is only definitional. For these the minimality test is vacuous. The claim at n = d+1 itself uses a(1), and a(1) was brute-force verified.

## Notes

- My D_full and D_lumped equal the 'states' and 'lumped' fields in the claims file for every record. That is expected, because the state design is the natural one and the coarsest forward lumping is canonical. Still, it is agreement on design, not extra independent evidence.
- A318214 has T(1,1)=0, because a lone cell has 0 differing neighbours and 0 is not in S. This is consistent with OEIS.
