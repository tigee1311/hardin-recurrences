# Independent brute force: build the grid graph explicitly, enumerate all edge subsets
# (by search over vertices), test degree / triangle / collinearity directly from coordinates.
import itertools, sys
def graph(n,k,types):
    V=[(r,c) for r in range(n) for c in range(k)]
    vec={'H':[(0,1)],'V':[(1,0)],'D':[(1,1)],'A':[(1,-1)]}
    E=[]
    for (r,c) in V:
        for t in types:
            for dr,dc in vec[t]:
                if 0<=r+dr<n and 0<=c+dc<k: E.append(((r,c),(r+dr,c+dc)))
    return V,E
def count(n,k,types,deg,no_tri,no_col):
    V,E=graph(n,k,types)
    Eset=set(frozenset(e) for e in E)
    inc={v:[] for v in V}
    for i,(a,b) in enumerate(E): inc[a].append(i); inc[b].append(i)
    tot=0
    for mask in range(1<<len(E)):
        ok=True
        for v in V:
            es=[i for i in inc[v] if mask>>i&1]
            if len(es) not in deg: ok=False;break
            if no_col and len(es)==2:
                d=[]
                for i in es:
                    a,b=E[i]; o=b if a==v else a; d.append((o[0]-v[0],o[1]-v[1]))
                if d[0][0]*d[1][1]-d[0][1]*d[1][0]==0: ok=False;break
        if not ok: continue
        if no_tri:
            sel=[E[i] for i in range(len(E)) if mask>>i&1]
            S=set(frozenset(e) for e in sel)
            for (a,b) in sel:
                for w in V:
                    if w!=a and w!=b and frozenset((a,w)) in S and frozenset((b,w)) in S: ok=False;break
                if not ok: break
        if ok: tot+=1
    return tot
