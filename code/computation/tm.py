# Transfer-matrix engine for Hardin "nXk 0..1 arrays with every element equal to S
# king-type adjacent elements" tables. Exact integers only.
import sys, itertools
from functools import lru_cache

# adjacency offsets, as (di,dj)
ADJ = {
 'hva': [(0,-1),(0,1),(-1,0),(1,0),(-1,1),(1,-1)],      # horizontally, vertically or antidiagonally
 'hvd': [(0,-1),(0,1),(-1,0),(1,0),(-1,-1),(1,1)],      # horizontally, vertically or diagonally (NW-SE)
 'hv' : [(0,-1),(0,1),(-1,0),(1,0)],                    # horizontally or vertically
 'king':[(0,-1),(0,1),(-1,0),(1,0),(-1,-1),(-1,1),(1,-1),(1,1)],
}

def bit(r,j): return (r>>j)&1

def row_ok(above, cur, below, k, S, adj):
    rows = {-1:above, 0:cur, 1:below}
    for j in range(k):
        v = bit(cur,j); c = 0
        for di,dj in adj:
            r = rows[di]
            jj = j+dj
            if r is None or jj<0 or jj>=k: continue
            if bit(r,jj)==v: c+=1
        if c not in S: return False
    return True

def build(k, S, adjname):
    adj = ADJ[adjname]; R = range(1<<k)
    # start states (r1,r2): r1 has UL bit (bit0) = 0, row1 ok with no row above
    start = [(a,b) for a in R if bit(a,0)==0 for b in R if row_ok(None,a,b,k,S,adj)]
    # reachable states
    trans = {}
    seen = set(start); stack=list(start)
    while stack:
        p,c = stack.pop()
        nx = [(c,d) for d in R if row_ok(p,c,d,k,S,adj)]
        trans[(p,c)] = nx
        for s in nx:
            if s not in seen: seen.add(s); stack.append(s)
    states = sorted(seen)
    idx = {s:i for i,s in enumerate(states)}
    fin = [1 if row_ok(p,c,None,k,S,adj) else 0 for (p,c) in states]
    T = [[idx[t] for t in trans[s]] for s in states]
    a1 = sum(1 for a in R if bit(a,0)==0 and row_ok(None,a,None,k,S,adj))
    return states, idx, start, T, fin, a1

def terms(k, S, adjname, N):
    states, idx, start, T, fin, a1 = build(k,S,adjname)
    D = len(states)
    out = [a1]                     # a(1)
    v = [0]*D
    for s in start: v[idx[s]] += 1
    for n in range(2, N+1):        # v = u M^{n-2}
        out.append(sum(x for x,f in zip(v,fin) if f))
        if n==N: break
        w = [0]*D
        for i,x in enumerate(v):
            if x:
                for t in T[i]: w[t]+=x
        v = w
    return out, D

def brute(n, k, S, adjname):
    adj = ADJ[adjname]; cnt = 0
    for bits in range(1<<(n*k)):
        if bits & 1: continue
        A = [[(bits>>(i*k+j))&1 for j in range(k)] for i in range(n)]
        good = True
        for i in range(n):
            for j in range(k):
                c = sum(1 for di,dj in adj if 0<=i+di<n and 0<=j+dj<k and A[i+di][j+dj]==A[i][j])
                if c not in S: good=False; break
            if not good: break
        cnt += good
    return cnt
