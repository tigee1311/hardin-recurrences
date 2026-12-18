import sys; sys.path.insert(0,'.')
from ref import *
TABLES = {'A316808':([0,1,2,3,4,5,6],'king'),'A318214':([1,2,4,5],'hva'),'A303727':([0,1,2,3],'king'),
          'A317525':([0,1,2,3,4,5,6,8],'king'),'A317517':([0,1,2,3,4,5,6,7],'king')}
allok=True
for name,(S,adj) in TABLES.items():
    T={}
    for k in range(1,5):
        A=Automaton(k,S,adj); A.build(); A.lump()
        tf=A.terms_full(8); tl=A.terms_lumped(8)
        assert tf==tl, (name,k)
        for n in range(1,5):
            bf=brute(n,k,S,adj); T[(n,k)]=bf
            if bf!=tf[n]: print("MISMATCH",name,n,k,bf,tf[n]); allok=False
    # transpose symmetry check (brute)
    sym=all(T[(n,k)]==T[(k,n)] for n in range(1,5) for k in range(1,5))
    print(name,"brute==TM for n,k<=4; transpose-symmetric:",sym)
    print("  ", [[T[(n,k)] for k in range(1,5)] for n in range(1,5)])
# A303727 antidiagonal data
S,adj=TABLES['A303727']
cols={k:Automaton(k,S,adj) for k in range(1,7)}
seq={}
for k,A in cols.items(): A.build(); A.lump(); seq[k]=A.terms_lumped(7)
ad=[]
for s in range(2,8):
    for k in range(1,s):
        n=s-k; ad.append(seq[k][n])   # T(1,1),T(1,2)?? order irrelevant by symmetry
oeis=[1,2,2,4,8,4,8,21,21,8,16,49,23,49,16,32,120,46,46,120,32]
print("A303727 antidiag:",ad); print("matches OEIS:",ad==oeis)
print("ALL OK" if allok and ad==oeis else "PROBLEM")
