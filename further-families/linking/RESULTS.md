# Hardin linking tables: proof results (shift 2026-12-16 13h)

Definitions, method and checks are in ../LOG.md. Engine link.py + prove_link.py; independent referee code in referee/ (REPORT.md).

## Stated recurrences (79 total; 74 newly proved, 5 already proved elsewhere)

| A-number | table | kind | k | order | stated onset n> | proved | onset exact | minimal | already known |
|---|---|---|---|---|---|---|---|---|---|
| A220547 | A220553 | column | 2 | 4 | 4 | True | True | True | no |
| A220548 | A220553 | column | 3 | 7 | 7 | True | True | True | no |
| A220549 | A220553 | column | 4 | 16 | 16 | True | True | True | no |
| A220550 | A220553 | column | 5 | 32 | 32 | True | True | True | no |
| A220551 | A220553 | column | 6 | 64 | 64 | True | True | True | no |
| A220558 | A220562 | column | 4 | 4 | 4 | True | True | True | no |
| A220559 | A220562 | column | 5 | 4 | 5 | True | True | True | no |
| A220560 | A220562 | column | 6 | 8 | 9 | True | True | True | no |
| A220561 | A220562 | column | 7 | 6 | 9 | True | True | True | no |
| A220563 | A220562 | row | 2 | 4 | 4 | True | True | True | yes |
| A220564 | A220562 | row | 3 | 7 | 7 | True | True | True | no |
| A220565 | A220562 | row | 4 | 15 | 15 | True | True | True | no |
| A220566 | A220562 | row | 5 | 32 | 32 | True | True | True | no |
| A220567 | A220562 | row | 6 | 64 | 64 | True | True | True | no |
| A220590 | A220595 | column | 2 | 4 | 4 | True | True | True | no |
| A220591 | A220595 | column | 3 | 10 | 10 | True | True | True | no |
| A220592 | A220595 | column | 4 | 25 | 25 | True | True | True | no |
| A220593 | A220595 | column | 5 | 60 | 60 | True | True | True | no |
| A220597 | A220602 | column | 3 | 8 | 8 | True | True | True | no |
| A220598 | A220602 | column | 4 | 25 | 25 | True | True | True | no |
| A220599 | A220602 | column | 5 | 58 | 58 | True | True | True | no |
| A220611 | A220614 | column | 5 | 5 | 5 | True | True | True | no |
| A220612 | A220614 | column | 6 | 14 | 14 | True | True | True | no |
| A220613 | A220614 | column | 7 | 14 | 14 | True | True | True | no |
| A220616 | A220621 | column | 3 | 4 | 4 | True | True | True | no |
| A220617 | A220621 | column | 4 | 10 | 10 | True | True | True | no |
| A220618 | A220621 | column | 5 | 10 | 10 | True | True | True | no |
| A220619 | A220621 | column | 6 | 36 | 36 | True | True | True | no |
| A220620 | A220621 | column | 7 | 37 | 37 | True | True | True | no |
| A220622 | A220621 | row | 3 | 6 | 6 | True | True | True | no |
| A220623 | A220621 | row | 4 | 10 | 10 | True | True | True | no |
| A220624 | A220621 | row | 5 | 17 | 17 | True | True | True | no |
| A220625 | A220621 | row | 6 | 36 | 36 | True | True | True | no |
| A220626 | A220621 | row | 7 | 72 | 72 | True | True | True | no |
| A220629 | A220632 | column | 5 | 5 | 5 | True | True | True | no |
| A220630 | A220632 | column | 6 | 9 | 9 | True | True | True | no |
| A220631 | A220632 | column | 7 | 14 | 14 | True | True | True | no |
| A220633 | A220632 | row | 3 | 3 | 5 | True | True | True | no |
| A220634 | A220632 | row | 4 | 6 | 9 | True | True | True | no |
| A220635 | A220632 | row | 5 | 13 | 17 | True | True | True | no |
| A220636 | A220632 | row | 6 | 27 | 32 | True | True | True | no |
| A220637 | A220632 | row | 7 | 57 | 63 | True | True | True | no |
| A220639 | A220644 | column | 3 | 6 | 5 | True | True | True | yes |
| A220640 | A220644 | column | 4 | 9 | 8 | True | True | True | yes |
| A220641 | A220644 | column | 5 | 17 | 16 | True | True | True | yes |
| A220642 | A220644 | column | 6 | 36 | 35 | True | True | True | yes |
| A220647 | A220652 | column | 2 | 4 | 4 | True | True | True | no |
| A220648 | A220652 | column | 3 | 10 | 10 | True | True | True | no |
| A220649 | A220652 | column | 4 | 25 | 25 | True | True | True | no |
| A220676 | A220681 | column | 3 | 7 | 7 | True | True | True | no |
| A220677 | A220681 | column | 4 | 30 | 30 | True | True | True | no |
| A220678 | A220681 | column | 5 | 80 | 80 | True | True | True | no |
| A220683 | A220688 | column | 3 | 5 | 6 | True | True | True | no |
| A220684 | A220688 | column | 4 | 18 | 18 | True | True | True | no |
| A220685 | A220688 | column | 5 | 36 | 37 | True | True | True | no |
| A220705 | A220708 | column | 5 | 6 | 6 | True | True | True | no |
| A220706 | A220708 | column | 6 | 10 | 10 | True | True | True | no |
| A220707 | A220708 | column | 7 | 20 | 20 | True | True | True | no |
| A220709 | A220708 | row | 4 | 6 | 7 | True | True | True | no |
| A220710 | A220708 | row | 5 | 7 | 11 | True | True | True | no |
| A220711 | A220708 | row | 6 | 20 | 24 | True | True | True | no |
| A220712 | A220708 | row | 7 | 26 | 32 | True | True | True | no |
| A220713 | A220718 | column | 2 | 6 | 6 | True | True | True | no |
| A220714 | A220718 | column | 3 | 20 | 20 | True | True | True | no |
| A220715 | A220718 | column | 4 | 83 | 83 | True | True | True | no |
| A220720 | A220725 | column | 3 | 5 | 5 | True | True | True | no |
| A220721 | A220725 | column | 4 | 12 | 12 | True | True | True | no |
| A220722 | A220725 | column | 5 | 25 | 25 | True | True | True | no |
| A220723 | A220725 | column | 6 | 90 | 90 | True | True | True | no |
| A220726 | A220725 | row | 2 | 4 | 4 | True | True | True | no |
| A220727 | A220725 | row | 3 | 10 | 10 | True | True | True | no |
| A220728 | A220725 | row | 4 | 25 | 25 | True | True | True | no |
| A220729 | A220725 | row | 5 | 60 | 60 | True | True | True | no |
| A220733 | A220738 | column | 3 | 5 | 5 | True | True | True | no |
| A220734 | A220738 | column | 4 | 20 | 20 | True | True | True | no |
| A220735 | A220738 | column | 5 | 72 | 72 | True | True | True | no |
| A220739 | A220738 | row | 2 | 6 | 6 | True | True | True | no |
| A220740 | A220738 | row | 3 | 20 | 20 | True | True | True | no |
| A220741 | A220738 | row | 4 | 78 | 78 | True | True | True | no |

## New recurrences (no formula on OEIS)

| A-number | table | kind | k | order | holds for n >= | states (lumped) |
|---|---|---|---|---|---|---|
| A220552 | A220553 | column | 7 | 128 | 129 | 610 (129) |
| A220568 | A220562 | row | 7 | 128 | 129 | 610 (129) |
| A220594 | A220595 | column | 6 | 185 | 186 | 1051 (197) |
| A220600 | A220602 | column | 6 | 174 | 175 | 1024 (378) |
| A220601 | A220602 | column | 7 | 428 | 429 | 4096 (1246) |
| A220643 | A220644 | column | 7 | 72 | 73 | 1458 (73) |
| A220650 | A220652 | column | 5 | 70 | 71 | 1456 (103) |
| A220651 | A220652 | column | 6 | 196 | 197 | 8354 (323) |
| A220679 | A220681 | column | 6 | 273 | 275 | 960 (718) |
| A220686 | A220688 | column | 6 | 108 | 110 | 243 (216) |
| A220687 | A220688 | column | 7 | 216 | 219 | 729 (648) |
| A220716 | A220718 | column | 5 | 379 | 380 | 1456 (495) |
| A220724 | A220725 | column | 7 | 205 | 206 | 486 (261) |
| A220730 | A220725 | row | 6 | 185 | 186 | 1051 (197) |
| A220731 | A220725 | row | 7 | 558 | 559 | 4108 (575) |
| A220736 | A220738 | column | 6 | 272 | 273 | 512 (272) |
| A220737 | A220738 | column | 7 | 1056 | 1057 | 2048 (1056) |
| A220742 | A220738 | row | 5 | 376 | 377 | 1456 (495) |
