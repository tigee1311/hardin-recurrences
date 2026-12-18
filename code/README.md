# Code

All programs are plain Python 3 (one C file in referees/), with no third-party packages.

- check_recurrence.py. Standalone checker. Rebuilds the automaton for a record, lumps it and proves the recurrence with the window lemma (paper, Lemma 4), including the direct check at n = d+1 when the recurrence starts there.
- minimality.py. Certifies minimal order with a Hankel determinant modulo 2^61-1 (paper, Lemma 6).
- check_all_stated.py, check_all_new.py. Run the checker on every stated or new record. Both passed, 1,992 of 1,992 and 539 of 539 (logs in *.log).
- oeis-check/. Everything needed to recheck what was read from the OEIS.
  - inventory/*.json. What was transcribed from each OEIS table entry (name, S, neighbourhood, stated empirical orders and starting indices, the first 30 data terms). inventory_extra.json adds three entries whose data was missing from the original transcription.
  - data_check.py. Brute-force count of every T(n,k) with n+k <= 7 and comparison with the transcribed OEIS data (414 tables, 21 terms each) or, for the two single-column entries A302736 and A303416, the first ten terms. Output in data_check.log (416 of 416 match).
  - check_against_oeis.py. Downloads the current OEIS text of each table and of its single-column pages, parses every "Empirical" recurrence and compares it with ours. Needs internet access to oeis.org.
- computation/. The programs used for the original computation (tm.py engine, big.py lumping, uneq.py unequal variant, verify_all.py, run_*.py drivers, aggregate.py).
- referees/. The three independently written checking programs and their outputs. The top level is referee 1 (brute.c brute-force counter plus tm_ref.py, its own unlumped transfer matrix with the window lemma), wide/ is referee 2 (automaton with forward and backward lumping), unequal/ is referee 3 (unequal variant). These folders and computation/ are an archive of the run: the scripts contain the absolute paths of the machine they ran on and do not run from this bundle without editing those paths.

Notes on the data
- coefficients.jsonl.gz: q is the coefficient list with a(n) = q[0] a(n-1) + ... + q[d-1] a(n-d) for n >= holds_from_n; first_terms are a(1..12). For the 29 records of the unequal tables A303727, A316808, A317517, A317525 and A318214, first_terms were filled in by check_recurrence.py, since the main run did not store them.
- recurrences.csv: lumped_states for 102 records was filled in by check_recurrence.py, since the main run did not store it; automaton_states agrees for all of them.

Example (run from this folder)
  python3 check_recurrence.py ../coefficients.jsonl.gz ../recurrences.csv A297823
  python3 oeis-check/data_check.py ../recurrences.csv oeis-check/inventory/*.json
