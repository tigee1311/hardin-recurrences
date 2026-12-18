# Transfer-matrix engine for Hardin's "reciprocally link elements" tables.
# A configuration = a set E of edges of the grid graph (edge types given by `types`)
# such that every vertex has degree in DEG ({0,1} for "exactly one", {0,2} for "exactly two"),
# optionally with no triangle (no 3-loops) and/or no vertex whose two edges are collinear.
# Rows have width k; a(n) = number of configurations on n rows = s0 . M^(n-1) . f.
import sys
from collections import defaultdict
# edge types as (dr,dc) from the upper/left endpoint
TYP={'H':(0,1),'V':(1,0),'D':(1,1),'A':(1,-1)}
# up-direction code seen from the lower endpoint: V->'U', D->'UL' (came from c-1), A->'UR' (came from c+1)
UPDIR={'V':'U','D':'UL','A':'UR'}
OPP={'U':'V','UL':'D','UR':'A'}   # collinear continuation downward of an up edge

def transpose(types):
    m={'H':'V','V':'H','D':'D','A':'A'}
    return ''.join(sorted(m[t] for t in types))

class Family:
    def __init__(self,types,deg,no_tri=False,no_col=False):
        self.types=set(types); self.deg=set(deg); self.no_tri=no_tri; self.no_col=no_col
        self.keepdir = no_tri or no_col
    def code(self,ups):
        # canonical per-vertex state from tuple of up-dirs
        n=len(ups)
        if n==0: return 0
        if n==1: return ups[0] if self.keepdir else 1
        return 2 if n==2 else 3
    def step(self,state,k,last):
        """state: tuple of per-vertex codes (0, 1/'U'/'UL'/'UR', 2, 3).
        Enumerate edges inside this row and (unless last) down to next row.
        Returns dict newstate->count."""
        out=defaultdict(int)
        T=self.types; deg=self.deg
        downopts=[]
        for c in range(k):
            opts=[]
            cand=[t for t in ('V','D','A') if t in T and not last]
            cand=[t for t in cand if not (t=='D' and c==k-1) and not (t=='A' and c==0)]
            # all subsets of cand
            for m in range(1<<len(cand)):
                opts.append(tuple(cand[i] for i in range(len(cand)) if m>>i&1))
            downopts.append(opts)
        def updeg(s): return 0 if s==0 else (1 if s in (1,'U','UL','UR') else (2 if s==2 else 3))
        new=[[] for _ in range(k)]
        res=[]
        def rec(c,leftedge,prevdown):
            if c==k:
                ns=tuple(self.code(tuple(x)) for x in new)
                out[ns]+=1; return
            s=state[c]; u=updeg(s)
            rch=[False,True] if ('H' in T and c<k-1) else [False]
            for R in rch:
                for dn in downopts[c]:
                    d=u+leftedge+R+len(dn)
                    if d not in deg: continue
                    if self.no_col:
                        if leftedge and R: continue
                        if s in ('U','UL','UR') and OPP[s] in dn: continue
                        # two down edges are never collinear; up+horizontal never collinear
                    if self.no_tri:
                        # triangle with bottom edge = this row's horizontal (c-1,c), apex in row above
                        if leftedge:
                            sp=state[c-1]
                            if (sp=='U' and s=='UL') or (sp=='UR' and s=='U'): continue
                            # triangle with top edge (c-1,c) and apex below
                            if ('V' in prevdown and 'A' in dn) or ('D' in prevdown and 'V' in dn): continue
                    for t in dn:
                        tc=c+TYP[t][1]; new[tc].append(UPDIR[t])
                    rec(c+1,1 if R else 0,dn)
                    for t in dn:
                        tc=c+TYP[t][1]; new[tc].pop()
        rec(0,0,())
        return out

def build(fam,k):
    s0=tuple([0]*k)
    idx={s0:0}; states=[s0]; M=[]; F=[]
    i=0
    while i<len(states):
        s=states[i]
        tr=fam.step(s,k,False); row={}
        for ns,cnt in tr.items():
            if ns not in idx: idx[ns]=len(states); states.append(ns)
            row[idx[ns]]=cnt
        M.append(row)
        F.append(sum(fam.step(s,k,True).values()))
        i+=1
    return states,M,F

def terms(fam,k,N):
    """returns a(1..N) and D (number of states)."""
    states,M,F=build(fam,k)
    D=len(states)
    v=[0]*D; v[0]=1
    a=[]
    for n in range(1,N+1):
        a.append(sum(v[i]*F[i] for i in range(D) if v[i]))
        w=[0]*D
        for i in range(D):
            vi=v[i]
            if vi:
                for j,c in M[i].items(): w[j]+=vi*c
        v=w
    return a,D

FAMS={
 'A220553':('HVA',{0,1},0,0),'A220562':('HA',{0,1},0,0),'A220595':('HVDA',{0,2},0,0),
 'A220602':('HVA',{0,2},1,0),'A220614':('HV',{0,2},0,1),'A220621':('HDA',{0,1},0,0),
 'A220632':('HA',{0,2},0,0),'A220644':('HVDA',{0,1},0,0),'A220652':('HVDA',{0,2},1,0),
 'A220681':('HVA',{0,2},0,1),'A220688':('HVA',{0,2},0,0),'A220708':('HA',{0,2},0,1),
 'A220718':('HVDA',{0,2},0,1),'A220725':('HDA',{0,2},0,0),'A220738':('HDA',{0,2},0,1),
}
def fam_for(table,kind):
    t,deg,tri,col=FAMS[table]
    if kind=='row': t=transpose(t)
    return Family(t,deg,bool(tri),bool(col))

if __name__=="__main__":
    f=fam_for(sys.argv[1],sys.argv[2]); k=int(sys.argv[3])
    a,D=terms(f,k,12); print(D,a)
