from tm import Problem, count_direct
from brute import brute
import itertools
configs = [("HVA",1,0,0),("HA",1,0,0),("HDA",1,0,0),("HVDA",1,0,0),("HVDA",2,0,0),("HVA",2,1,0),
           ("HV",2,0,1),("HA",2,0,0),("HVDA",2,1,0),("HVA",2,0,1),("HVA",2,0,0),("HA",2,0,1),
           ("HVDA",2,0,1),("HDA",2,0,0),("HDA",2,0,1),
           ("VA",1,0,0),("VDA",1,0,0),("VA",2,0,0),("VA",2,0,1),("VDA",2,0,0),("VDA",2,0,1)]
bad = 0; tot = 0
for e, md, tri, col in configs:
    P = Problem(e, md, bool(tri), bool(col))
    for n in range(1, 6):
        for k in range(1, 6):
            # limit edge count for brute
            from brute import grid_edges
            if len(grid_edges(n, k, e)) > 20: continue
            a = count_direct(P, n, k); b = brute(n, k, e, md, bool(tri), bool(col))
            tot += 1
            if a != b:
                bad += 1; print("MISMATCH", e, md, tri, col, n, k, a, b)
print("brute checks", tot, "mismatches", bad)
