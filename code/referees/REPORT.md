# Referee report for results_k5.json (night 2026-12-16)

## Verdict

All 102 of 102 records PASS. Zero discrepancies. Every claimed recurrence is proved from my own exact terms, every claimed onset is confirmed, and every claimed onset is sharp.

## Independence

I wrote brute.c, adj.py, tm_ref.py and referee.py from the definition in the brief, reading only results_k5.json. I did not open tm.py, prove.py or verify_all.py until steps 1 to 3 were finished for all 102 records. I read them afterwards to compare (see the last section).

## Method

1. Brute force (brute.c, C). Enumerates all 2^(nk-1) arrays with upper left 0 and checks every cell directly against the definition (equal in-bounds neighbours counted, count must lie in S). Run for every record (k = 2..5, not only k <= 4) for all n with n*k <= 20, so n <= 10, 6, 5, 4 for k = 2, 3, 4, 5. Compared with `first`.

2. Transfer matrix (tm_ref.py, exact Python ints). State after r rows is the pair (row r-1, row r), with a special value None for row 0 so that row 1 is part of the state space. Invariant is that all cells of rows 1..r-1 are already checked. Appending row C is allowed iff every cell of row r is valid given rows r-1 and C. Then a(n) = u M^(n-1) v1 with c = 1, v1 the indicator of states (None, B) with bit 0 of B equal to 0, u the indicator of states whose last row is valid with nothing below. D' is the number of states reachable from v1 (None states included, so D' is slightly larger than a pure row-pair count). The keys ending in T use the transposed offsets, and every record is treated uniformly as n rows of width k under its own key. The TM terms were compared with `first` (12 terms) and with the brute force.

3. Proof check (referee.py). With L = len(q) and b(n) = a(n) - sum q_i a(n-i), I checked (i) b(n) = 0 for every n from my_onset to my_onset + D' + 5, and (ii) b(my_onset - 1) != 0 whenever my_onset - 1 >= L + 1. Here c + L = L + 1 and every claimed onset satisfies my_onset >= L + 1, so the window starts at an index where the lemma applies and no separate direct check was needed. I also computed the least onset from my own data (smallest n0 >= L + 1 with b = 0 from n0 to the end of the computed range) and it equals my_onset for all 102 records.

Negative controls (mutation_test.py, k <= 4 records). The checker rejected 86 of 86 records with q[0] increased by 1, 18 of 18 with onset lowered by 1 (where still >= L + 2), 30 of 30 with onset raised by 1 (where sharpness applies), and 86 of 86 with the 12th term of `first` perturbed. So the PASS verdicts are not vacuous.

## Cayley-Hamilton lemma, refereed

The lemma is correct as stated, including for singular M. Let V be the span of the reachable states. It is invariant under the transition map, so M restricts to a D' x D' integer matrix M'. For n >= c + L every a(n-i) with 0 <= i <= L is u M'^(n-i-c) v, so b(n) = w M'^(n-c-L) v with w = u (M'^L - sum q_i M'^(L-i)). Cayley-Hamilton gives chi(M') = 0 over any commutative ring, so M'^D' = sum_{j<D'} c_j M'^j and s(m) = w M'^m v satisfies s(m + D') = sum_{j<D'} c_j s(m + j) for all m >= 0. If M' is singular then c_0 = 0, which only means the recurrence has a zero trailing coefficient. The forward induction (D' consecutive zeros force the next term to be zero) never divides by c_0, so it still holds. What singularity does break is running the recurrence backwards, which is why sharpness cannot be inferred and has to be checked directly, as done in (ii). Two side remarks. The hypothesis n0 >= c + L is needed, because below that b(n) is not of the form w M'^m v. Any valid D' upper bound works, so using reachable states without pruning dead states is merely conservative.

## Totals

| k | records | pass |
|---|---|---|
| 2 | 28 | 28 |
| 3 | 30 | 30 |
| 4 | 28 | 28 |
| 5 | 16 | 16 |
| all | 102 | 102 |

Sharpness test (ii) applies to 39 records. The other 63 have my_onset = L + 1, the smallest index at which b(n) is defined, so they are minimal by definition.

## Per-record table

| # | table | kind | k | adj | S | order L | onset | D' | brute n<= | brute ok | first ok | zeros ok | sharp | my least onset | pass |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | A300215 | column | 2 | king | 0,1,2,3,4,5,7,8 | 1 | 2 | 18 | 10 | yes | yes | yes | n/a (onset = L+1) | 2 | PASS |
| 1 | A300472 | column | 2 | hva | 0,1,2,3 | 4 | 5 | 18 | 10 | yes | yes | yes | n/a (onset = L+1) | 5 | PASS |
| 2 | A300215 | column | 3 | king | 0,1,2,3,4,5,7,8 | 8 | 9 | 68 | 6 | yes | yes | yes | n/a (onset = L+1) | 9 | PASS |
| 3 | A300472 | column | 3 | hva | 0,1,2,3 | 7 | 8 | 64 | 6 | yes | yes | yes | n/a (onset = L+1) | 8 | PASS |
| 4 | A300472 | column | 4 | hva | 0,1,2,3 | 22 | 23 | 236 | 5 | yes | yes | yes | n/a (onset = L+1) | 23 | PASS |
| 5 | A300506 | column | 2 | hva | 0,1,3,4 | 7 | 8 | 18 | 10 | yes | yes | yes | n/a (onset = L+1) | 8 | PASS |
| 6 | A300506 | column | 3 | hva | 0,1,3,4 | 26 | 32 | 62 | 6 | yes | yes | yes | yes | 32 | PASS |
| 7 | A300215 | column | 4 | king | 0,1,2,3,4,5,7,8 | 24 | 25 | 264 | 5 | yes | yes | yes | n/a (onset = L+1) | 25 | PASS |
| 8 | A300539 | column | 2 | hva | 0,2,3,4 | 6 | 7 | 16 | 10 | yes | yes | yes | n/a (onset = L+1) | 7 | PASS |
| 9 | A300539 | column | 3 | hva | 0,2,3,4 | 22 | 25 | 66 | 6 | yes | yes | yes | yes | 25 | PASS |
| 10 | A300506 | column | 4 | hva | 0,1,3,4 | 93 | 104 | 247 | 5 | yes | yes | yes | yes | 104 | PASS |
| 11 | A300646 | column | 2 | hva | 2,3,4,5 | 3 | 4 | 12 | 10 | yes | yes | yes | n/a (onset = L+1) | 4 | PASS |
| 12 | A300646 | column | 3 | hva | 2,3,4,5 | 15 | 16 | 54 | 6 | yes | yes | yes | n/a (onset = L+1) | 16 | PASS |
| 13 | A300646 | column | 4 | hva | 2,3,4,5 | 49 | 50 | 218 | 5 | yes | yes | yes | n/a (onset = L+1) | 50 | PASS |
| 14 | A300776 | column | 2 | hva | 2,3,4,6 | 3 | 4 | 12 | 10 | yes | yes | yes | n/a (onset = L+1) | 4 | PASS |
| 15 | A300776 | column | 3 | hva | 2,3,4,6 | 15 | 16 | 54 | 6 | yes | yes | yes | n/a (onset = L+1) | 16 | PASS |
| 16 | A300539 | column | 4 | hva | 0,2,3,4 | 75 | 79 | 262 | 5 | yes | yes | yes | yes | 79 | PASS |
| 17 | A300804 | column | 2 | hva | 0,1,2,3,4 | 1 | 2 | 18 | 10 | yes | yes | yes | n/a (onset = L+1) | 2 | PASS |
| 18 | A300804 | column | 3 | hva | 0,1,2,3,4 | 3 | 4 | 68 | 6 | yes | yes | yes | n/a (onset = L+1) | 4 | PASS |
| 19 | A300776 | column | 4 | hva | 2,3,4,6 | 56 | 58 | 218 | 5 | yes | yes | yes | yes | 58 | PASS |
| 20 | A300804 | column | 4 | hva | 0,1,2,3,4 | 11 | 12 | 264 | 5 | yes | yes | yes | n/a (onset = L+1) | 12 | PASS |
| 21 | A300811 | column | 2 | hva | 0,1,2,3,5 | 4 | 5 | 18 | 10 | yes | yes | yes | n/a (onset = L+1) | 5 | PASS |
| 22 | A300811 | column | 3 | hva | 0,1,2,3,5 | 13 | 14 | 68 | 6 | yes | yes | yes | n/a (onset = L+1) | 14 | PASS |
| 23 | A300811 | column | 4 | hva | 0,1,2,3,5 | 40 | 41 | 264 | 5 | yes | yes | yes | n/a (onset = L+1) | 41 | PASS |
| 24 | A300888 | column | 2 | hva | 0,1,3,4,5 | 7 | 8 | 18 | 10 | yes | yes | yes | n/a (onset = L+1) | 8 | PASS |
| 25 | A300888 | column | 3 | hva | 0,1,3,4,5 | 21 | 26 | 68 | 6 | yes | yes | yes | yes | 26 | PASS |
| 26 | A300888 | column | 4 | hva | 0,1,3,4,5 | 96 | 101 | 264 | 5 | yes | yes | yes | yes | 101 | PASS |
| 27 | A300923 | column | 3 | hva | 0,2,3,4,5 | 21 | 23 | 66 | 6 | yes | yes | yes | yes | 23 | PASS |
| 28 | A300923 | column | 4 | hva | 0,2,3,4,5 | 66 | 69 | 262 | 5 | yes | yes | yes | yes | 69 | PASS |
| 29 | A300944 | column | 2 | hva | 0,1,3,4,6 | 7 | 8 | 18 | 10 | yes | yes | yes | n/a (onset = L+1) | 8 | PASS |
| 30 | A300944 | column | 3 | hva | 0,1,3,4,6 | 31 | 33 | 68 | 6 | yes | yes | yes | yes | 33 | PASS |
| 31 | A300966 | column | 2 | hva | 0,2,3,4,6 | 6 | 7 | 16 | 10 | yes | yes | yes | n/a (onset = L+1) | 7 | PASS |
| 32 | A300966 | column | 3 | hva | 0,2,3,4,6 | 22 | 25 | 66 | 6 | yes | yes | yes | yes | 25 | PASS |
| 33 | A300966 | column | 4 | hva | 0,2,3,4,6 | 75 | 79 | 262 | 5 | yes | yes | yes | yes | 79 | PASS |
| 34 | A301400 | column | 2 | hva | 2,3,4,5,6 | 3 | 4 | 12 | 10 | yes | yes | yes | n/a (onset = L+1) | 4 | PASS |
| 35 | A301400 | column | 3 | hva | 2,3,4,5,6 | 15 | 16 | 54 | 6 | yes | yes | yes | n/a (onset = L+1) | 16 | PASS |
| 36 | A301400 | column | 4 | hva | 2,3,4,5,6 | 45 | 46 | 218 | 5 | yes | yes | yes | n/a (onset = L+1) | 46 | PASS |
| 37 | A301443 | column | 2 | hva | 0,1,2,3,4,6 | 1 | 2 | 18 | 10 | yes | yes | yes | n/a (onset = L+1) | 2 | PASS |
| 38 | A301443 | column | 3 | hva | 0,1,2,3,4,6 | 3 | 4 | 68 | 6 | yes | yes | yes | n/a (onset = L+1) | 4 | PASS |
| 39 | A301443 | column | 4 | hva | 0,1,2,3,4,6 | 11 | 12 | 264 | 5 | yes | yes | yes | n/a (onset = L+1) | 12 | PASS |
| 40 | A300472 | column | 5 | hva | 0,1,2,3 | 58 | 60 | 880 | 4 | yes | yes | yes | yes | 60 | PASS |
| 41 | A301498 | column | 2 | hva | 0,1,3,4,5,6 | 7 | 8 | 18 | 10 | yes | yes | yes | n/a (onset = L+1) | 8 | PASS |
| 42 | A301498 | column | 3 | hva | 0,1,3,4,5,6 | 19 | 24 | 68 | 6 | yes | yes | yes | yes | 24 | PASS |
| 43 | A301498 | column | 4 | hva | 0,1,3,4,5,6 | 77 | 82 | 264 | 5 | yes | yes | yes | yes | 82 | PASS |
| 44 | A301531 | column | 2 | hva | 0,2,3,4,5,6 | 6 | 7 | 16 | 10 | yes | yes | yes | n/a (onset = L+1) | 7 | PASS |
| 45 | A301531 | column | 3 | hva | 0,2,3,4,5,6 | 20 | 22 | 66 | 6 | yes | yes | yes | yes | 22 | PASS |
| 46 | A301531 | column | 4 | hva | 0,2,3,4,5,6 | 60 | 63 | 262 | 5 | yes | yes | yes | yes | 63 | PASS |
| 47 | A301662 | column | 2 | hv | 0,1,4 | 3 | 4 | 12 | 10 | yes | yes | yes | n/a (onset = L+1) | 4 | PASS |
| 48 | A301662 | column | 3 | hv | 0,1,4 | 4 | 5 | 30 | 6 | yes | yes | yes | n/a (onset = L+1) | 5 | PASS |
| 49 | A301662 | column | 4 | hv | 0,1,4 | 5 | 6 | 74 | 5 | yes | yes | yes | n/a (onset = L+1) | 6 | PASS |
| 50 | A301662 | column | 5 | hv | 0,1,4 | 11 | 12 | 184 | 4 | yes | yes | yes | n/a (onset = L+1) | 12 | PASS |
| 51 | A301784 | column | 2 | hv | 0,1,2,3 | 1 | 2 | 18 | 10 | yes | yes | yes | n/a (onset = L+1) | 2 | PASS |
| 52 | A301784 | column | 3 | hv | 0,1,2,3 | 2 | 3 | 68 | 6 | yes | yes | yes | n/a (onset = L+1) | 3 | PASS |
| 53 | A301784 | column | 4 | hv | 0,1,2,3 | 4 | 5 | 264 | 5 | yes | yes | yes | n/a (onset = L+1) | 5 | PASS |
| 54 | A300804 | column | 5 | hva | 0,1,2,3,4 | 27 | 30 | 1040 | 4 | yes | yes | yes | yes | 30 | PASS |
| 55 | A301790 | column | 2 | ha | 0,1 | 2 | 3 | 14 | 10 | yes | yes | yes | n/a (onset = L+1) | 3 | PASS |
| 56 | A301790 | column | 3 | ha | 0,1 | 1 | 2 | 32 | 6 | yes | yes | yes | n/a (onset = L+1) | 2 | PASS |
| 57 | A301790 | column | 4 | ha | 0,1 | 4 | 5 | 76 | 5 | yes | yes | yes | n/a (onset = L+1) | 5 | PASS |
| 58 | A301790 | column | 5 | ha | 0,1 | 4 | 5 | 180 | 4 | yes | yes | yes | n/a (onset = L+1) | 5 | PASS |
| 59 | A301790 | row | 2 | haT | 0,1 | 3 | 6 | 13 | 10 | yes | yes | yes | yes | 6 | PASS |
| 60 | A301790 | row | 3 | haT | 0,1 | 3 | 6 | 33 | 6 | yes | yes | yes | yes | 6 | PASS |
| 61 | A301790 | row | 4 | haT | 0,1 | 3 | 6 | 88 | 5 | yes | yes | yes | yes | 6 | PASS |
| 62 | A301790 | row | 5 | haT | 0,1 | 3 | 6 | 237 | 4 | yes | yes | yes | yes | 6 | PASS |
| 63 | A301884 | column | 2 | ha | 0,1,3 | 2 | 3 | 14 | 10 | yes | yes | yes | n/a (onset = L+1) | 3 | PASS |
| 64 | A301884 | column | 3 | ha | 0,1,3 | 3 | 4 | 52 | 6 | yes | yes | yes | n/a (onset = L+1) | 4 | PASS |
| 65 | A301884 | column | 4 | ha | 0,1,3 | 8 | 9 | 168 | 5 | yes | yes | yes | n/a (onset = L+1) | 9 | PASS |
| 66 | A301884 | column | 5 | ha | 0,1,3 | 7 | 10 | 594 | 4 | yes | yes | yes | yes | 10 | PASS |
| 67 | A301884 | row | 2 | haT | 0,1,3 | 7 | 8 | 16 | 10 | yes | yes | yes | n/a (onset = L+1) | 8 | PASS |
| 68 | A301884 | row | 3 | haT | 0,1,3 | 24 | 26 | 68 | 6 | yes | yes | yes | yes | 26 | PASS |
| 69 | A301964 | column | 2 | ha | 0,1,4 | 2 | 3 | 14 | 10 | yes | yes | yes | n/a (onset = L+1) | 3 | PASS |
| 70 | A301964 | column | 3 | ha | 0,1,4 | 3 | 4 | 36 | 6 | yes | yes | yes | n/a (onset = L+1) | 4 | PASS |
| 71 | A301964 | column | 4 | ha | 0,1,4 | 3 | 5 | 88 | 5 | yes | yes | yes | yes | 5 | PASS |
| 72 | A301964 | column | 5 | ha | 0,1,4 | 6 | 9 | 220 | 4 | yes | yes | yes | yes | 9 | PASS |
| 73 | A301964 | row | 2 | haT | 0,1,4 | 3 | 6 | 13 | 10 | yes | yes | yes | yes | 6 | PASS |
| 74 | A301964 | row | 3 | haT | 0,1,4 | 4 | 7 | 37 | 6 | yes | yes | yes | yes | 7 | PASS |
| 75 | A301964 | row | 4 | haT | 0,1,4 | 7 | 10 | 112 | 5 | yes | yes | yes | yes | 10 | PASS |
| 76 | A301964 | row | 5 | haT | 0,1,4 | 14 | 18 | 324 | 4 | yes | yes | yes | yes | 18 | PASS |
| 77 | A302010 | column | 2 | ha | 0,1,2,3 | 1 | 2 | 18 | 10 | yes | yes | yes | n/a (onset = L+1) | 2 | PASS |
| 78 | A302010 | column | 3 | ha | 0,1,2,3 | 2 | 3 | 68 | 6 | yes | yes | yes | n/a (onset = L+1) | 3 | PASS |
| 79 | A302010 | column | 4 | ha | 0,1,2,3 | 4 | 5 | 264 | 5 | yes | yes | yes | n/a (onset = L+1) | 5 | PASS |
| 80 | A300215 | column | 5 | king | 0,1,2,3,4,5,7,8 | 89 | 90 | 1040 | 4 | yes | yes | yes | n/a (onset = L+1) | 90 | PASS |
| 81 | A302081 | column | 2 | ha | 0,1,3,4 | 2 | 3 | 14 | 10 | yes | yes | yes | n/a (onset = L+1) | 3 | PASS |
| 82 | A302081 | column | 3 | ha | 0,1,3,4 | 3 | 4 | 52 | 6 | yes | yes | yes | n/a (onset = L+1) | 4 | PASS |
| 83 | A302081 | column | 4 | ha | 0,1,3,4 | 8 | 9 | 168 | 5 | yes | yes | yes | n/a (onset = L+1) | 9 | PASS |
| 84 | A302081 | column | 5 | ha | 0,1,3,4 | 7 | 10 | 616 | 4 | yes | yes | yes | yes | 10 | PASS |
| 85 | A302081 | row | 2 | haT | 0,1,3,4 | 7 | 8 | 16 | 10 | yes | yes | yes | n/a (onset = L+1) | 8 | PASS |
| 86 | A302081 | row | 3 | haT | 0,1,3,4 | 26 | 28 | 68 | 6 | yes | yes | yes | yes | 28 | PASS |
| 87 | A302081 | row | 4 | haT | 0,1,3,4 | 92 | 94 | 262 | 5 | yes | yes | yes | yes | 94 | PASS |
| 88 | A302265 | column | 3 | hda | 0,1,2,3 | 5 | 7 | 64 | 6 | yes | yes | yes | yes | 7 | PASS |
| 89 | A302265 | column | 4 | hda | 0,1,2,3 | 17 | 19 | 234 | 5 | yes | yes | yes | yes | 19 | PASS |
| 90 | A301443 | column | 5 | hva | 0,1,2,3,4,6 | 31 | 32 | 1040 | 4 | yes | yes | yes | n/a (onset = L+1) | 32 | PASS |
| 91 | A302965 | column | 2 | hda | 0,1,2,3,6 | 1 | 2 | 18 | 10 | yes | yes | yes | n/a (onset = L+1) | 2 | PASS |
| 92 | A302965 | column | 3 | hda | 0,1,2,3,6 | 5 | 7 | 68 | 6 | yes | yes | yes | yes | 7 | PASS |
| 93 | A302965 | column | 4 | hda | 0,1,2,3,6 | 19 | 21 | 262 | 5 | yes | yes | yes | yes | 21 | PASS |
| 94 | A302265 | column | 5 | hda | 0,1,2,3 | 70 | 72 | 862 | 4 | yes | yes | yes | yes | 72 | PASS |
| 95 | A303456 | column | 2 | hda | 0,1,2,3,4,6 | 1 | 2 | 18 | 10 | yes | yes | yes | n/a (onset = L+1) | 2 | PASS |
| 96 | A303456 | column | 3 | hda | 0,1,2,3,4,6 | 5 | 6 | 68 | 6 | yes | yes | yes | n/a (onset = L+1) | 6 | PASS |
| 97 | A303456 | column | 4 | hda | 0,1,2,3,4,6 | 15 | 16 | 264 | 5 | yes | yes | yes | n/a (onset = L+1) | 16 | PASS |
| 98 | A301784 | column | 5 | hv | 0,1,2,3 | 8 | 9 | 1040 | 4 | yes | yes | yes | n/a (onset = L+1) | 9 | PASS |
| 99 | A302965 | column | 5 | hda | 0,1,2,3,6 | 80 | 82 | 994 | 4 | yes | yes | yes | yes | 82 | PASS |
| 100 | A302010 | column | 5 | ha | 0,1,2,3 | 6 | 7 | 1040 | 4 | yes | yes | yes | n/a (onset = L+1) | 7 | PASS |
| 101 | A303456 | column | 5 | hda | 0,1,2,3,4,6 | 47 | 48 | 1040 | 4 | yes | yes | yes | n/a (onset = L+1) | 48 | PASS |

## Comparison with the prover (read after steps 1 to 3)

The prover's tm.py uses the same basic idea (pair of consecutive rows) but starts the state space at rows (1, 2), so its sequence starts at a(2) and its constant is c = 2, and a(1) is computed separately. My encoding adds None states for row 1 so c = 1, and my D' equals its `states` plus the number of (None, row 1) states. Because its c is 2, its own lemma only certifies windows starting at n >= L + 2. That is why its `proved_from` is my_onset + 1 for the 63 records with my_onset = L + 1. For those records the remaining index n = L + 1 is covered by my c = 1 argument, and I also verified b(L + 1) = 0 directly, so the claimed onsets stand. tm.py's base ADJ table lacks ha and hda, which verify_all.py adds along with the T variants, and its offsets agree with the brief. No other differences found.

## Files

brute.c, adj.py, tm_ref.py, referee.py, mutation_test.py, make_report.py, referee_results_k4.json, referee_results_k5.json (all records). The brute binary was compiled to /tmp/refbin because the project folder is mounted noexec. Total compute time was under 10 seconds.
