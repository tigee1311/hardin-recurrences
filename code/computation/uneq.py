# "every element UNEQUAL to S adjacent elements" variant: count of neighbours with a
# different value must lie in S. Same lumped automaton and lemma as big.py.
import sys, json, time, inspect
import tm, big, verify_all as V
src = inspect.getsource(big.build_lumped)
src = src.replace("def build_lumped(k,S,adj):", "def build_lumped_u(k,S,adj):")
src = src.replace("""            if s[j]+u[j]+w[j] not in Sset: return False""",
"""            nb=NB[(j,p is not None,d is not None)]
            if nb-(s[j]+u[j]+w[j]) not in Sset: return False""")
src = src.replace("    zero=[0]*k\n", "    zero=[0]*k\n    A=tm.ADJ[adj]\n    NB={(j,ha,hb):sum(1 for di,dj in A if 0<=j+dj<k and (di!=-1 or ha) and (di!=1 or hb)) for j in range(k) for ha in (0,1) for hb in (0,1)}\n")
g = dict(big.__dict__); exec(src, g); build_lumped_u = g['build_lumped_u']
assert 'NB[' in src
def terms_u(k,S,adj,N):
    a1,u,Mp,fp,D,nc=build_lumped_u(k,S,adj)
    out=[a1]; v=u
    for n in range(2,N+1):
        out.append(sum(x*f for x,f in zip(v,fp)))
        if n==N: break
        w=[0]*nc
        for i,x in enumerate(v):
            if x:
                for t,m in Mp[i]: w[t]+=x*m
        v=w
    return out,D,nc
def brute_u(n,k,S,adj):
    A=tm.ADJ[adj]; cnt=0
    for bits in range(1<<(n*k)):
        if bits&1: continue
        M=[[(bits>>(i*k+j))&1 for j in range(k)] for i in range(n)]
        ok=all(sum(1 for di,dj in A if 0<=i+di<n and 0<=j+dj<k and M[i+di][j+dj]!=M[i][j]) in S for i in range(n) for j in range(k))
        cnt+=ok
    return cnt
def cell(n,k,S,adj):
    # T(n,k) table value; columns use width k
    return terms_u(k,S,adj,n)[0][n-1]
if __name__=="__main__":
    inv=json.load(open('inventory2_unequal.json')); res=[]
    for t in inv:
        S=V.parseS(t['S']); adj=V.adjkey(t['adjacency'])
        # data check: antidiagonals T(1,1),T(1,2),T(2,1),... first 21 terms
        vals=[]; 
        for s in range(2,8):
            for k in range(1,s):
                n=s-k; vals.append(cell(n,k,S,adj))
        dc = vals[:21]==t['data_first30'][:21]
        if n<=3: pass
        bc = all(brute_u(n,k,S,adj)==cell(n,k,S,adj) for n in range(1,4) for k in range(1,4))
        print(t['table'],adj,sorted(S),'data',dc,'brute',bc,flush=True)
        for e in t['empirical']:
            k=e['k']; t0=time.time()
            _,D,nc=terms_u(k,S,adj,3)
            a,_,_=terms_u(k,S,adj,3*nc+400)
            q,L=V.minrec(a); n0,onset=V.check_rec(a,q,nc)
            st_on=(e['n_gt']+1) if e['n_gt'] is not None else e['order']+1
            r=dict(table=t['table'],kind='column',k=k,S=sorted(S),adj=adj,unequal=True,data_ok=dc,states=D,lumped=nc,
                   my_order=len(q),my_onset=onset,proved=n0 is not None,proved_from=n0,stated_order=e['order'],
                   stated_n_gt=e['n_gt'],order_match=e['order']==len(q),onset_match=(onset==st_on) if e['n_gt'] is not None else None,
                   onset_le_stated=onset<=st_on, q=q,secs=round(time.time()-t0,1))
            print({x:r[x] for x in r if x!='q'},flush=True); res.append(r)
            json.dump(res,open('results_unequal.json','w'))
