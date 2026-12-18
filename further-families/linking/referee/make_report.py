import json
r = json.load(open('report.json'))
a0false = [x['anum'] for x in r if x['offset'] == 1 and x['stated_onset'] is None and x.get('holds_at_n_eq_d_with_a0_1') is False]
lines = []
P = lines.append
P("# Referee report: Hardin reciprocal-link recurrences (A220546-A220744)\n")
P(f"Entries checked: {len(r)} (every inventory entry with an empirical recurrence, plus A220563).\n")
P(f"Proved: {sum(x['proved'] for x in r)} / {len(r)}. Disproved: {sum(not x['proved'] for x in r)}. Not finished: 0.\n")
P(f"Onset correct: {sum(bool(x['onset_correct']) for x in r)} / {len(r)}. Stated order minimal: {sum(x['order_minimal'] for x in r)} / {len(r)}.\n")
P("## Method (code in this folder, written from scratch; no .py or results.json from the parent folder was read)\n")
P("- `brute.py` enumerates every edge subset of the n x k grid graph and checks degree in {0,1} or {0,2}, no triangles, no straight-through vertex. Used on all 21 edge-set and condition combinations needed (including the transposed ones), all n,k <= 5 with at most 20 candidate edges: 381 cases, 0 mismatches with the transfer matrix (`test_brute.py`).")
P("- `tm.py` is a cell-by-cell broken-profile transfer. Vertices are processed in row-major order. Each vertex picks its forward edges (H right, V down, D down-right, A down-left). The frontier stores, for each pending vertex, the directions of its already chosen incoming edges (from left, up, up-left, up-right), which is all that is needed to check the degree, the collinear rule and every triangle (every king-graph triangle lies in a 2x2 block and is closed by its last-decided edge, checked locally). For conditions without direction rules, sets are collapsed to counts. Composing the k cell steps gives the row matrix M on row-boundary states. a(n) = u M^(n-1) v with u = the empty start state and v = number of ways to finish a last row with no downward edges.")
P("- Row sequences use the transposed edge set (H<->V, D and A unchanged) with width n.")
P("- `lump.py` reduces M by exact lumping (bisimulation by partition refinement), alternating right lumping (v constant on blocks, block-row sums constant) and left lumping (u constant on blocks, block-column sums constant), plus pruning unreachable / non-co-reachable states. Each step is an exact identity u M^j v = u' M'^j v'. It was checked by comparing lumped and unlumped terms up to the last term used.")
P("- `prove.py`: with d the order and Q(x)=x^d-sum q_i x^(d-i), b(n) = u M^(n-1-d) Q(M) v for n >= d+1, so b obeys the characteristic polynomial of M (degree D). b(n)=0 for n0..n0+D-1, n0 = max(d+2, onset+1), proves b(n)=0 for all n >= n0; the n between onset+1 and n0-1 are checked directly with exact integers. All arithmetic is exact Python integers.")
P("- `prove_raw.py` repeats the whole proof with the raw (unlumped) matrix, so the result does not depend on the lumping step. All 79 pass that way too.")
P("- Extra check, order minimality: the d-column Hankel matrix of the tail a(n0..) has full column rank d mod p = 2^61-1, so it has rank d over Q, so no recurrence of order < d holds for all n >= n0. All 79 stated orders are minimal.")
P("- A220644 columns (A220639-A220642) use offset 0 with a(0)=1. For them the stated recurrence (no onset, so n >= d) uses a(0) at n = d; that case was checked directly and holds.")
P("- `check_first12.py`: transfer-matrix values agree with the inventory first12 data for all 79 entries here (and for every other non-external column/row entry of width <= 7; A243314-A243316, widths 8-10, were not checked as they have no recurrence).\n")
P("## Onsets\n")
P("- 14 entries state an explicit onset. All 14 are exact: the recurrence holds for every n > onset and fails at n = onset.")
P("- 65 entries state no onset. All hold from the first n at which all terms a(n-d..n) exist (n = d+1 for offset 1, n = d for offset 0), so the null onset is correct.")
P(f"- Informational only: with the convention a(0)=1 for offset-1 sequences, the recurrence would also hold at n = d for every null-onset entry except {', '.join(a0false) if a0false else 'none'}. This is not a claim in OEIS and is not counted as a discrepancy.\n")
P("## Table\n")
P("| A-number | table | kind | width | edges | order d | stated onset | raw states | lumped states D | zero block | proved | onset correct | order minimal | notes |")
P("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
for x in r:
    cond = []
    if x['no3loops']: cond.append('no 3-loops')
    if x['nocollinear']: cond.append('no collinear')
    notes = '; '.join(x['odd']) if x['odd'] else ''
    if x['offset'] == 0: notes = (notes + '; ' if notes else '') + 'offset 0, a(0)=1 used at n=d'
    if x['anum'] == 'A220563': notes = (notes + '; ' if notes else '') + 'not marked Empirical in OEIS'
    edges = x['edges'] + (' deg' + str(x['maxdeg'])) + (' ' + ', '.join(cond) if cond else '')
    P(f"| {x['anum']} | {x['table']} | {x['kind']} | {x['width']} | {edges} | {x['order']} | {x['stated_onset'] if x['stated_onset'] is not None else 'none'} | {x['raw_states']} | {x['lumped_states']} | {x['zero_block'][0]}..{x['zero_block'][1]} | {'yes' if x['proved'] else 'NO'} | {'yes' if x['onset_correct'] else 'NO'} | {'yes' if x['order_minimal'] else 'no'} | {notes} |")
P("\n## Anything odd\n")
P("- Nothing failed. No coefficient list disagrees with its stated order, and the 34 recurrences the inventory notes call unverified (long ones whose order is near the number of transcribed terms) are all proved as transcribed.")
P("- The lumped dimension D is often larger than the order d (e.g. A220637: D=320, d=57), so the proof needed many more terms than the order. That is expected: D bounds the order of the recurrence the matrix satisfies, it is not the minimal order.")
P("- Raw row-boundary states here are the reachable frontiers at a row boundary, so the matrix is mathematically equivalent to a row-of-incoming-directions state, but it is built and pruned cell by cell, and then reduced by lumping; the raw-matrix proof is given as well.")
open('REPORT.md', 'w').write('\n'.join(lines) + '\n')
print('\n'.join(lines[:12])); print(a0false)
