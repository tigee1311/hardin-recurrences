# Supplementary material for "Proofs of 2,099 Empirical Recurrences in Hardin's Array-Counting Tables"

Ayush Adi, University of California, Berkeley

## First family (neighbor-count arrays, 416 tables)

- recurrences.csv has one row per record, 2,582 rows (1,992 stated in the OEIS, 590 new). Columns give the table, neighborhood, set S, variant, stated and proved order and onset, automaton sizes and which checks passed. The 51 width-6 rows completed later are marked "standalone checker only".
- coefficients.jsonl.gz holds all coefficients and initial terms, one JSON record per row of the CSV.
- code/ holds the main program, the three independent checkers, the transcribed OEIS data, data_check.py (reproduces the OEIS data terms), check_against_oeis.py (compares with the live OEIS text) and check_recurrence.py (standalone checker, no dependencies, applies the window lemma and the Hankel minimality test). code/check_width6.log is the standalone run on the 51 width-6 records (0 problems).

Quick check

    python3 code/check_recurrence.py coefficients.jsonl.gz recurrences.csv

checks a random sample of 25 records. Pass table numbers to check those, or "all" for every record (several hours).

## Further families

- further-families/linking/ covers the 15 linking tables A220553 to A220738 (79 stated, 18 new). RESULTS.md summarizes, results.json and new_recurrences.json hold the data, prove_link.py is the prover, referee/ is the separately written referee, brute.py and crosscheck.py are the brute-force model checks.
- further-families/clockwise/ covers A259250, A259297, A259427, A259515 and A259524 (28 stated, 9 new). recurrences.json holds the 40 refereed records, engine/ is the prover, referee/ is the full-matrix referee.
