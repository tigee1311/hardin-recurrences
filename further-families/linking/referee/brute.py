"""Independent brute force: enumerate all edge subsets of the n x k grid graph."""
from itertools import combinations

def grid_edges(n, k, types):
    E = []
    for r in range(n):
        for c in range(k):
            if 'H' in types and c + 1 < k: E.append(((r, c), (r, c+1), 'H'))
            if 'V' in types and r + 1 < n: E.append(((r, c), (r+1, c), 'V'))
            if 'D' in types and r + 1 < n and c + 1 < k: E.append(((r, c), (r+1, c+1), 'D'))
            if 'A' in types and r + 1 < n and c - 1 >= 0: E.append(((r, c), (r+1, c-1), 'A'))
    return E

def brute(n, k, types, maxdeg, notri=False, nocol=False):
    E = grid_edges(n, k, types)
    m = len(E)
    cnt = 0
    for mask in range(1 << m):
        deg = {}
        nb = {}
        ok = True
        for i in range(m):
            if mask >> i & 1:
                a, b, _ = E[i]
                deg[a] = deg.get(a, 0) + 1
                deg[b] = deg.get(b, 0) + 1
                if deg[a] > maxdeg or deg[b] > maxdeg:
                    ok = False; break
                nb.setdefault(a, []).append(b); nb.setdefault(b, []).append(a)
        if not ok: continue
        if any(d != maxdeg for d in deg.values()):
            continue
        if nocol:
            for x, ys in nb.items():
                if len(ys) == 2:
                    (y1, y2) = ys
                    d1 = (y1[0]-x[0], y1[1]-x[1]); d2 = (y2[0]-x[0], y2[1]-x[1])
                    if d1[0] == -d2[0] and d1[1] == -d2[1]:
                        ok = False; break
            if not ok: continue
        if notri:
            es = set()
            for i in range(m):
                if mask >> i & 1:
                    a, b, _ = E[i]; es.add((a, b)); es.add((b, a))
            for x, ys in nb.items():
                for y1, y2 in combinations(ys, 2):
                    if (y1, y2) in es:
                        ok = False; break
                if not ok: break
            if not ok: continue
        cnt += 1
    return cnt
