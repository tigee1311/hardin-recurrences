# Referee report: Hardin reciprocal-link recurrences (A220546-A220744)

Entries checked: 79 (every inventory entry with an empirical recurrence, plus A220563).

Proved: 79 / 79. Disproved: 0. Not finished: 0.

Onset correct: 79 / 79. Stated order minimal: 79 / 79.

## Method (code in this folder, written from scratch; no .py or results.json from the parent folder was read)

- `brute.py` enumerates every edge subset of the n x k grid graph and checks degree in {0,1} or {0,2}, no triangles, no straight-through vertex. Used on all 21 edge-set and condition combinations needed (including the transposed ones), all n,k <= 5 with at most 20 candidate edges: 381 cases, 0 mismatches with the transfer matrix (`test_brute.py`).
- `tm.py` is a cell-by-cell broken-profile transfer. Vertices are processed in row-major order. Each vertex picks its forward edges (H right, V down, D down-right, A down-left). The frontier stores, for each pending vertex, the directions of its already chosen incoming edges (from left, up, up-left, up-right), which is all that is needed to check the degree, the collinear rule and every triangle (every king-graph triangle lies in a 2x2 block and is closed by its last-decided edge, checked locally). For conditions without direction rules, sets are collapsed to counts. Composing the k cell steps gives the row matrix M on row-boundary states. a(n) = u M^(n-1) v with u = the empty start state and v = number of ways to finish a last row with no downward edges.
- Row sequences use the transposed edge set (H<->V, D and A unchanged) with width n.
- `lump.py` reduces M by exact lumping (bisimulation by partition refinement), alternating right lumping (v constant on blocks, block-row sums constant) and left lumping (u constant on blocks, block-column sums constant), plus pruning unreachable / non-co-reachable states. Each step is an exact identity u M^j v = u' M'^j v'. It was checked by comparing lumped and unlumped terms up to the last term used.
- `prove.py`: with d the order and Q(x)=x^d-sum q_i x^(d-i), b(n) = u M^(n-1-d) Q(M) v for n >= d+1, so b obeys the characteristic polynomial of M (degree D). b(n)=0 for n0..n0+D-1, n0 = max(d+2, onset+1), proves b(n)=0 for all n >= n0; the n between onset+1 and n0-1 are checked directly with exact integers. All arithmetic is exact Python integers.
- `prove_raw.py` repeats the whole proof with the raw (unlumped) matrix, so the result does not depend on the lumping step. All 79 pass that way too.
- Extra check, order minimality: the d-column Hankel matrix of the tail a(n0..) has full column rank d mod p = 2^61-1, so it has rank d over Q, so no recurrence of order < d holds for all n >= n0. All 79 stated orders are minimal.
- A220644 columns (A220639-A220642) use offset 0 with a(0)=1. For them the stated recurrence (no onset, so n >= d) uses a(0) at n = d; that case was checked directly and holds.
- `check_first12.py`: transfer-matrix values agree with the inventory first12 data for all 79 entries here (and for every other non-external column/row entry of width <= 7; A243314-A243316, widths 8-10, were not checked as they have no recurrence).

## Onsets

- 14 entries state an explicit onset. All 14 are exact: the recurrence holds for every n > onset and fails at n = onset.
- 65 entries state no onset. All hold from the first n at which all terms a(n-d..n) exist (n = d+1 for offset 1, n = d for offset 0), so the null onset is correct.
- Informational only: with the convention a(0)=1 for offset-1 sequences, the recurrence would also hold at n = d for every null-onset entry except A220558, A220631, A220678, A220684. This is not a claim in OEIS and is not counted as a discrepancy.

## Table

| A-number | table | kind | width | edges | order d | stated onset | raw states | lumped states D | zero block | proved | onset correct | order minimal | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A220547 | A220553 | column | 2 | HVA deg1 | 4 | none | 4 | 4 | 6..9 | yes | yes | yes |  |
| A220548 | A220553 | column | 3 | HVA deg1 | 7 | none | 8 | 8 | 9..16 | yes | yes | yes |  |
| A220549 | A220553 | column | 4 | HVA deg1 | 16 | none | 16 | 16 | 18..33 | yes | yes | yes |  |
| A220550 | A220553 | column | 5 | HVA deg1 | 32 | none | 32 | 32 | 34..65 | yes | yes | yes |  |
| A220551 | A220553 | column | 6 | HVA deg1 | 64 | none | 64 | 64 | 66..129 | yes | yes | yes |  |
| A220558 | A220562 | column | 4 | HA deg1 | 4 | none | 8 | 5 | 6..10 | yes | yes | yes |  |
| A220559 | A220562 | column | 5 | HA deg1 | 4 | 5 | 16 | 9 | 6..14 | yes | yes | yes |  |
| A220560 | A220562 | column | 6 | HA deg1 | 8 | 9 | 32 | 18 | 10..27 | yes | yes | yes |  |
| A220561 | A220562 | column | 7 | HA deg1 | 6 | 9 | 64 | 36 | 10..45 | yes | yes | yes |  |
| A220563 | A220562 | row | 2 | AV deg1 | 4 | none | 4 | 4 | 6..9 | yes | yes | yes | not marked Empirical in OEIS |
| A220564 | A220562 | row | 3 | AV deg1 | 7 | none | 8 | 8 | 9..16 | yes | yes | yes |  |
| A220565 | A220562 | row | 4 | AV deg1 | 15 | none | 16 | 16 | 17..32 | yes | yes | yes |  |
| A220566 | A220562 | row | 5 | AV deg1 | 32 | none | 32 | 32 | 34..65 | yes | yes | yes |  |
| A220567 | A220562 | row | 6 | AV deg1 | 64 | none | 64 | 64 | 66..129 | yes | yes | yes |  |
| A220590 | A220595 | column | 2 | HVDA deg2 | 4 | none | 5 | 4 | 6..9 | yes | yes | yes |  |
| A220591 | A220595 | column | 3 | HVDA deg2 | 10 | none | 14 | 10 | 12..21 | yes | yes | yes |  |
| A220592 | A220595 | column | 4 | HVDA deg2 | 25 | none | 41 | 25 | 27..51 | yes | yes | yes |  |
| A220593 | A220595 | column | 5 | HVDA deg2 | 60 | none | 122 | 70 | 62..131 | yes | yes | yes |  |
| A220597 | A220602 | column | 3 | HVA deg2 no 3-loops | 8 | none | 16 | 11 | 10..20 | yes | yes | yes |  |
| A220598 | A220602 | column | 4 | HVA deg2 no 3-loops | 25 | none | 64 | 34 | 27..60 | yes | yes | yes |  |
| A220599 | A220602 | column | 5 | HVA deg2 no 3-loops | 58 | none | 256 | 109 | 60..168 | yes | yes | yes |  |
| A220611 | A220614 | column | 5 | HV deg2 no collinear | 5 | none | 10 | 5 | 7..11 | yes | yes | yes |  |
| A220612 | A220614 | column | 6 | HV deg2 no collinear | 14 | none | 20 | 14 | 16..29 | yes | yes | yes |  |
| A220613 | A220614 | column | 7 | HV deg2 no collinear | 14 | none | 35 | 18 | 16..33 | yes | yes | yes |  |
| A220616 | A220621 | column | 3 | HDA deg1 | 4 | none | 6 | 4 | 6..9 | yes | yes | yes |  |
| A220617 | A220621 | column | 4 | HDA deg1 | 10 | none | 16 | 10 | 12..21 | yes | yes | yes |  |
| A220618 | A220621 | column | 5 | HDA deg1 | 10 | none | 28 | 13 | 12..24 | yes | yes | yes |  |
| A220619 | A220621 | column | 6 | HDA deg1 | 36 | none | 64 | 36 | 38..73 | yes | yes | yes |  |
| A220620 | A220621 | column | 7 | HDA deg1 | 37 | none | 120 | 56 | 39..94 | yes | yes | yes |  |
| A220622 | A220621 | row | 3 | ADV deg1 | 6 | none | 8 | 6 | 8..13 | yes | yes | yes |  |
| A220623 | A220621 | row | 4 | ADV deg1 | 10 | none | 16 | 10 | 12..21 | yes | yes | yes |  |
| A220624 | A220621 | row | 5 | ADV deg1 | 17 | none | 32 | 20 | 19..38 | yes | yes | yes |  |
| A220625 | A220621 | row | 6 | ADV deg1 | 36 | none | 64 | 36 | 38..73 | yes | yes | yes |  |
| A220626 | A220621 | row | 7 | ADV deg1 | 72 | none | 128 | 72 | 74..145 | yes | yes | yes |  |
| A220629 | A220632 | column | 5 | HA deg2 | 5 | none | 8 | 5 | 7..11 | yes | yes | yes |  |
| A220630 | A220632 | column | 6 | HA deg2 | 9 | none | 16 | 9 | 11..19 | yes | yes | yes |  |
| A220631 | A220632 | column | 7 | HA deg2 | 14 | none | 32 | 18 | 16..33 | yes | yes | yes |  |
| A220633 | A220632 | row | 3 | AV deg2 | 3 | 5 | 9 | 5 | 6..10 | yes | yes | yes |  |
| A220634 | A220632 | row | 4 | AV deg2 | 6 | 9 | 27 | 14 | 10..23 | yes | yes | yes |  |
| A220635 | A220632 | row | 5 | AV deg2 | 13 | 17 | 81 | 39 | 18..56 | yes | yes | yes |  |
| A220636 | A220632 | row | 6 | AV deg2 | 27 | 32 | 243 | 111 | 33..143 | yes | yes | yes |  |
| A220637 | A220632 | row | 7 | AV deg2 | 57 | 63 | 729 | 320 | 64..383 | yes | yes | yes |  |
| A220639 | A220644 | column | 3 | HVDA deg1 | 6 | none | 8 | 6 | 8..13 | yes | yes | yes | offset 0, a(0)=1 used at n=d |
| A220640 | A220644 | column | 4 | HVDA deg1 | 9 | none | 16 | 10 | 11..20 | yes | yes | yes | offset 0, a(0)=1 used at n=d |
| A220641 | A220644 | column | 5 | HVDA deg1 | 17 | none | 32 | 20 | 19..38 | yes | yes | yes | offset 0, a(0)=1 used at n=d |
| A220642 | A220644 | column | 6 | HVDA deg1 | 36 | none | 64 | 36 | 38..73 | yes | yes | yes | offset 0, a(0)=1 used at n=d |
| A220647 | A220652 | column | 2 | HVDA deg2 no 3-loops | 4 | none | 8 | 5 | 6..10 | yes | yes | yes |  |
| A220648 | A220652 | column | 3 | HVDA deg2 no 3-loops | 10 | none | 50 | 12 | 12..23 | yes | yes | yes |  |
| A220649 | A220652 | column | 4 | HVDA deg2 no 3-loops | 25 | none | 322 | 34 | 27..60 | yes | yes | yes |  |
| A220676 | A220681 | column | 3 | HVA deg2 no collinear | 7 | none | 15 | 8 | 9..16 | yes | yes | yes |  |
| A220677 | A220681 | column | 4 | HVA deg2 no collinear | 30 | none | 60 | 38 | 32..69 | yes | yes | yes |  |
| A220678 | A220681 | column | 5 | HVA deg2 no collinear | 80 | none | 240 | 142 | 82..223 | yes | yes | yes |  |
| A220683 | A220688 | column | 3 | HVA deg2 | 5 | 6 | 9 | 7 | 7..13 | yes | yes | yes |  |
| A220684 | A220688 | column | 4 | HVA deg2 | 18 | none | 27 | 23 | 20..42 | yes | yes | yes |  |
| A220685 | A220688 | column | 5 | HVA deg2 | 36 | 37 | 81 | 68 | 38..105 | yes | yes | yes |  |
| A220705 | A220708 | column | 5 | HA deg2 no collinear | 6 | none | 6 | 6 | 8..13 | yes | yes | yes |  |
| A220706 | A220708 | column | 6 | HA deg2 no collinear | 10 | none | 10 | 10 | 12..21 | yes | yes | yes |  |
| A220707 | A220708 | column | 7 | HA deg2 no collinear | 20 | none | 20 | 20 | 22..41 | yes | yes | yes |  |
| A220709 | A220708 | row | 4 | AV deg2 no collinear | 6 | 7 | 26 | 8 | 8..15 | yes | yes | yes |  |
| A220710 | A220708 | row | 5 | AV deg2 no collinear | 7 | 11 | 90 | 22 | 12..33 | yes | yes | yes |  |
| A220711 | A220708 | row | 6 | AV deg2 no collinear | 20 | 24 | 317 | 45 | 25..69 | yes | yes | yes |  |
| A220712 | A220708 | row | 7 | AV deg2 no collinear | 26 | 32 | 1144 | 116 | 33..148 | yes | yes | yes |  |
| A220713 | A220718 | column | 2 | HVDA deg2 no collinear | 6 | none | 8 | 6 | 8..13 | yes | yes | yes |  |
| A220714 | A220718 | column | 3 | HVDA deg2 no collinear | 20 | none | 50 | 23 | 22..44 | yes | yes | yes |  |
| A220715 | A220718 | column | 4 | HVDA deg2 no collinear | 83 | none | 322 | 94 | 85..178 | yes | yes | yes |  |
| A220720 | A220725 | column | 3 | HDA deg2 | 5 | none | 6 | 5 | 7..11 | yes | yes | yes |  |
| A220721 | A220725 | column | 4 | HDA deg2 | 12 | none | 18 | 12 | 14..25 | yes | yes | yes |  |
| A220722 | A220725 | column | 5 | HDA deg2 | 25 | none | 54 | 29 | 27..55 | yes | yes | yes |  |
| A220723 | A220725 | column | 6 | HDA deg2 | 90 | none | 162 | 90 | 92..181 | yes | yes | yes |  |
| A220726 | A220725 | row | 2 | ADV deg2 | 4 | none | 5 | 4 | 6..9 | yes | yes | yes |  |
| A220727 | A220725 | row | 3 | ADV deg2 | 10 | none | 14 | 10 | 12..21 | yes | yes | yes |  |
| A220728 | A220725 | row | 4 | ADV deg2 | 25 | none | 41 | 25 | 27..51 | yes | yes | yes |  |
| A220729 | A220725 | row | 5 | ADV deg2 | 60 | none | 122 | 70 | 62..131 | yes | yes | yes |  |
| A220733 | A220738 | column | 3 | HDA deg2 no collinear | 5 | none | 8 | 5 | 7..11 | yes | yes | yes |  |
| A220734 | A220738 | column | 4 | HDA deg2 no collinear | 20 | none | 32 | 20 | 22..41 | yes | yes | yes |  |
| A220735 | A220738 | column | 5 | HDA deg2 no collinear | 72 | none | 128 | 72 | 74..145 | yes | yes | yes |  |
| A220739 | A220738 | row | 2 | ADV deg2 no collinear | 6 | none | 8 | 6 | 8..13 | yes | yes | yes |  |
| A220740 | A220738 | row | 3 | ADV deg2 no collinear | 20 | none | 50 | 23 | 22..44 | yes | yes | yes |  |
| A220741 | A220738 | row | 4 | ADV deg2 no collinear | 78 | none | 322 | 94 | 80..173 | yes | yes | yes |  |

## Anything odd

- Nothing failed. No coefficient list disagrees with its stated order, and the 34 recurrences the inventory notes call unverified (long ones whose order is near the number of transcribed terms) are all proved as transcribed.
- The lumped dimension D is often larger than the order d (e.g. A220637: D=320, d=57), so the proof needed many more terms than the order. That is expected: D bounds the order of the recurrence the matrix satisfies, it is not the minimal order.
- Raw row-boundary states here are the reachable frontiers at a row boundary, so the matrix is mathematically equivalent to a row-of-incoming-directions state, but it is built and pruned cell by cell, and then reduced by lumping; the raw-matrix proof is given as well.
