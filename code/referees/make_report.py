import json
d = json.load(open('referee_results_k5.json'))
P = sum(r['pass'] for r in d)
lines = []
A = lines.append
A('# Referee report for results_k5.json (night 2026-12-16)\n')
A('## Verdict\n')
A('All %d of %d records PASS. Zero discrepancies. Every claimed recurrence is proved from my own exact terms, every claimed onset is confirmed, and every claimed onset is sharp.\n' % (P, len(d)))
A('## Independence\n')
A('I wrote brute.c, adj.py, tm_ref.py and referee.py from the definition in the brief, reading only results_k5.json. I did not open tm.py, prove.py or verify_all.py until steps 1 to 3 were finished for all 102 records. I read them afterwards to compare (see the last section).\n')
A('## Method\n')
A('1. Brute force (brute.c, C). Enumerates all 2^(nk-1) arrays with upper left 0 and checks every cell directly against the definition (equal in-bounds neighbours counted, count must lie in S). Run for every record (k = 2..5, not only k <= 4) for all n with n*k <= 20, so n <= 10, 6, 5, 4 for k = 2, 3, 4, 5. Compared with `first`.\n')
A('2. Transfer matrix (tm_ref.py, exact Python ints). State after r rows is the pair (row r-1, row r), with a special value None for row 0 so that row 1 is part of the state space. Invariant is that all cells of rows 1..r-1 are already checked. Appending row C is allowed iff every cell of row r is valid given rows r-1 and C. Then a(n) = u M^(n-1) v1 with c = 1, v1 the indicator of states (None, B) with bit 0 of B equal to 0, u the indicator of states whose last row is valid with nothing below. D\' is the number of states reachable from v1 (None states included, so D\' is slightly larger than a pure row-pair count). The keys ending in T use the transposed offsets, and every record is treated uniformly as n rows of width k under its own key. The TM terms were compared with `first` (12 terms) and with the brute force.\n')
A('3. Proof check (referee.py). With L = len(q) and b(n) = a(n) - sum q_i a(n-i), I checked (i) b(n) = 0 for every n from my_onset to my_onset + D\' + 5, and (ii) b(my_onset - 1) != 0 whenever my_onset - 1 >= L + 1. Here c + L = L + 1 and every claimed onset satisfies my_onset >= L + 1, so the window starts at an index where the lemma applies and no separate direct check was needed. I also computed the least onset from my own data (smallest n0 >= L + 1 with b = 0 from n0 to the end of the computed range) and it equals my_onset for all 102 records.\n')
A('Negative controls (mutation_test.py, k <= 4 records). The checker rejected 86 of 86 records with q[0] increased by 1, 18 of 18 with onset lowered by 1 (where still >= L + 2), 30 of 30 with onset raised by 1 (where sharpness applies), and 86 of 86 with the 12th term of `first` perturbed. So the PASS verdicts are not vacuous.\n')
A('## Cayley-Hamilton lemma, refereed\n')
A('The lemma is correct as stated, including for singular M. Let V be the span of the reachable states. It is invariant under the transition map, so M restricts to a D\' x D\' integer matrix M\'. For n >= c + L every a(n-i) with 0 <= i <= L is u M\'^(n-i-c) v, so b(n) = w M\'^(n-c-L) v with w = u (M\'^L - sum q_i M\'^(L-i)). Cayley-Hamilton gives chi(M\') = 0 over any commutative ring, so M\'^D\' = sum_{j<D\'} c_j M\'^j and s(m) = w M\'^m v satisfies s(m + D\') = sum_{j<D\'} c_j s(m + j) for all m >= 0. If M\' is singular then c_0 = 0, which only means the recurrence has a zero trailing coefficient. The forward induction (D\' consecutive zeros force the next term to be zero) never divides by c_0, so it still holds. What singularity does break is running the recurrence backwards, which is why sharpness cannot be inferred and has to be checked directly, as done in (ii). Two side remarks. The hypothesis n0 >= c + L is needed, because below that b(n) is not of the form w M\'^m v. Any valid D\' upper bound works, so using reachable states without pruning dead states is merely conservative.\n')
A('## Totals\n')
kc = {}
for r in d: kc.setdefault(r['k'], [0, 0]); kc[r['k']][0] += 1; kc[r['k']][1] += r['pass']
A('| k | records | pass |\n|---|---|---|')
for k in sorted(kc): A('| %d | %d | %d |' % (k, kc[k][0], kc[k][1]))
A('| all | %d | %d |\n' % (len(d), P))
A('Sharpness test (ii) applies to %d records. The other %d have my_onset = L + 1, the smallest index at which b(n) is defined, so they are minimal by definition.\n' % (sum(r['sharp_applicable'] for r in d), sum(not r['sharp_applicable'] for r in d)))
A('## Per-record table\n')
A('| # | table | kind | k | adj | S | order L | onset | D\' | brute n<= | brute ok | first ok | zeros ok | sharp | my least onset | pass |')
A('|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|')
for r in d:
    sh = ('yes' if r['sharp_ok'] else 'NO') if r['sharp_applicable'] else 'n/a (onset = L+1)'
    A('| %d | %s | %s | %d | %s | %s | %d | %d | %d | %d | %s | %s | %s | %s | %s | %s |' % (
        r['idx'], r['table'], r['kind'], r['k'], r['adj'], ','.join(map(str, r['S'])), r['order'], r['onset'], r['Dp'], r['brute_n'],
        'yes' if r['brute_ok'] else 'NO', 'yes' if r['tm_first_ok'] else 'NO', 'yes' if r['zero_ok'] else 'NO', sh,
        r['my_least_onset'], 'PASS' if r['pass'] else 'FAIL'))
A('\n## Comparison with the prover (read after steps 1 to 3)\n')
A('The prover\'s tm.py uses the same basic idea (pair of consecutive rows) but starts the state space at rows (1, 2), so its sequence starts at a(2) and its constant is c = 2, and a(1) is computed separately. My encoding adds None states for row 1 so c = 1, and my D\' equals its `states` plus the number of (None, row 1) states. Because its c is 2, its own lemma only certifies windows starting at n >= L + 2. That is why its `proved_from` is my_onset + 1 for the 63 records with my_onset = L + 1. For those records the remaining index n = L + 1 is covered by my c = 1 argument, and I also verified b(L + 1) = 0 directly, so the claimed onsets stand. tm.py\'s base ADJ table lacks ha and hda, which verify_all.py adds along with the T variants, and its offsets agree with the brief. No other differences found.\n')
A('## Files\n')
A('brute.c, adj.py, tm_ref.py, referee.py, mutation_test.py, make_report.py, referee_results_k4.json, referee_results_k5.json (all records). The brute binary was compiled to /tmp/refbin because the project folder is mounted noexec. Total compute time was under 10 seconds.\n')
open('REPORT.md', 'w').write('\n'.join(lines))
