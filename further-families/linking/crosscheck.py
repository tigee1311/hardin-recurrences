import link, brute, sys
bad=0; tests=0
for tab,(t,deg,tri,col) in link.FAMS.items():
    for kind in ('column','row'):
        f=link.fam_for(tab,kind); tt=''.join(sorted(f.types))
        for k in range(1,5):
            a,_=link.terms(f,k,5)
            for n in range(1,6):
                if len(brute.graph(n,k,tt)[1])>18: continue
                b=brute.count(n,k,tt,deg,bool(tri),bool(col))
                tests+=1
                if a[n-1]!=b: bad+=1; print('MISMATCH',tab,kind,k,n,a[n-1],b)
print('tests',tests,'mismatches',bad)
