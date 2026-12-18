import sys; sys.path.insert(0,'.')
from ref import *
exp = {('A259250',1):[9,21,48,111,255,588],('A259297',1):[10,26,66,170,434,1114],
 ('A259515',1):[11,31,87,245,689,1939],('A259524',1):[12,38,120,380,1204,3816],('A259427',2):[43,243,1366,7695,43347,244228]}
for (t,k),v in exp.items():
    c = column(TABLES[t],k,6)
    print(t,k,c,'OK' if c==v else 'MISMATCH')
bad=0
for t,P in TABLES.items():
    for k in range(1,5):
        c = column(P,k,4)
        for n in range(1,5):
            if (n+1)*(k+1) > 20: continue
            bb = brute(P,n,k)
            if bb != c[n-1]: bad+=1; print('BRUTE MISMATCH',t,n,k,bb,c[n-1])
print('brute mismatches',bad)
