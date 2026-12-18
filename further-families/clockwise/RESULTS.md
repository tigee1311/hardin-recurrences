# Hardin clockwise 2X2 pattern tables (A259214..A259524): proof results

Engine engine/cw.py + engine/prove_cw.py (lumped transfer matrix, window lemma). Independent referee referee/ (unlumped 2^(k+1) states, brute force, Hankel minimality, 46 mutations all rejected). Data match = my terms equal the OEIS terms on the page.

| table | column | k | stated order | proved (mine) | proved (referee) | minimal | holds for n > order | data match | status |
|---|---|---|---|---|---|---|---|---|---|
| A259250 | A259243 | 1 | - | True | True | True | True | True (20 terms) | low column, also on Left to Solve |
| A259250 | A259244 | 2 | - | True | True | True | True | True (20 terms) | new (no formula on OEIS) |
| A259250 | A259245 | 3 | 4 | True | True | True | True | True (20 terms) | stated, newly proved |
| A259250 | A259246 | 4 | 11 | True | True | True | True | True (19 terms) | stated, newly proved |
| A259250 | A259247 | 5 | 17 | True | True | True | True | True (18 terms) | stated, newly proved |
| A259250 | A259248 | 6 | 31 | True | True | True | True | True (17 terms) | stated, newly proved |
| A259250 | A259249 | 7 | 54 | True | True | True | True | True (15 terms) | stated, newly proved |
| A259250 | - | 8 | - | True | True | True | True | None (0 terms) | new (no formula on OEIS) |
| A259297 | A259290 | 1 | 2 | True | True | True | True | True (20 terms) | low column, also on Left to Solve |
| A259297 | A259291 | 2 | 3 | True | True | True | True | True (20 terms) | stated, newly proved |
| A259297 | A259292 | 3 | 6 | True | True | True | True | True (20 terms) | stated, newly proved |
| A259297 | A259293 | 4 | 9 | True | True | True | True | True (18 terms) | stated, newly proved |
| A259297 | A259294 | 5 | 20 | True | True | True | True | True (17 terms) | stated, newly proved |
| A259297 | A259295 | 6 | 36 | True | True | True | True | True (15 terms) | stated, newly proved |
| A259297 | A259296 | 7 | 72 | True | True | True | True | True (14 terms) | stated, newly proved |
| A259297 | - | 8 | - | True | True | True | True | None (0 terms) | new (no formula on OEIS) |
| A259427 | - | 1 | - | True | True | True | True | None (0 terms) | equals A003688(n+2), known |
| A259427 | A259421 | 2 | 6 | True | True | True | True | True (19 terms) | stated, newly proved |
| A259427 | A259422 | 3 | 8 | True | True | True | True | True (17 terms) | stated, newly proved |
| A259427 | A259423 | 4 | 20 | True | True | True | True | True (15 terms) | stated, newly proved |
| A259427 | A259424 | 5 | 32 | True | True | True | True | True (14 terms) | stated, newly proved |
| A259427 | A259425 | 6 | 62 | True | True | True | True | True (13 terms) | stated, newly proved |
| A259427 | A259426 | 7 | - | True | True | True | True | True (11 terms) | new (no formula on OEIS) |
| A259427 | - | 8 | - | True | True | True | True | None (0 terms) | new (no formula on OEIS) |
| A259515 | A259508 | 1 | 3 | True | True | True | True | True (20 terms) | stated, newly proved |
| A259515 | A259509 | 2 | 4 | True | True | True | True | True (20 terms) | stated, newly proved |
| A259515 | A259510 | 3 | 10 | True | True | True | True | True (19 terms) | stated, newly proved |
| A259515 | A259511 | 4 | 14 | True | True | True | True | True (17 terms) | stated, newly proved |
| A259515 | A259512 | 5 | 36 | True | True | True | True | True (15 terms) | stated, newly proved |
| A259515 | A259513 | 6 | 56 | True | True | True | True | True (14 terms) | stated, newly proved |
| A259515 | A259514 | 7 | - | True | True | True | True | True (14 terms) | new (no formula on OEIS) |
| A259515 | - | 8 | - | True | True | True | True | None (0 terms) | new (no formula on OEIS) |
| A259524 | A259517 | 1 | 3 | True | True | True | True | True (20 terms) | stated, newly proved |
| A259524 | A259518 | 2 | 5 | True | True | True | True | True (19 terms) | stated, newly proved |
| A259524 | A259519 | 3 | 10 | True | True | True | True | True (17 terms) | stated, newly proved |
| A259524 | A259520 | 4 | 19 | True | True | True | True | True (15 terms) | stated, newly proved |
| A259524 | A259521 | 5 | 36 | True | True | True | True | True (14 terms) | stated, newly proved |
| A259524 | A259522 | 6 | 71 | True | True | True | True | True (13 terms) | stated, newly proved |
| A259524 | A259523 | 7 | - | True | True | True | True | True (12 terms) | new (no formula on OEIS) |
| A259524 | - | 8 | - | True | True | True | True | None (0 terms) | new (no formula on OEIS) |
