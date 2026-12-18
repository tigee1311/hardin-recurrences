import json
H='hardin/'
recs={}
src=[('results_k5.json','A'),('results_supp.json','A'),('results_inv2.json','A'),('results_big.json','A'),('results_k7.json','A'),('results_unequal.json','U'),('results_inv3.json','U'),('results_inv4.json','U'),('results_inv5.json','U'),('results_inv6.json','U'),('results_inv7.json','U'),('results_inv8.json','U')]
for f,_ in src:
    for r in json.load(open(H+f)):
        if 'err' in r: continue
        key=(r['table'],r['kind'],r['k'])
        recs.setdefault(key,r)
# referee coverage
ref=set()
for f in ['referee/referee_results_k5.json','referee/referee_batch2_k5.json','referee/referee_batch3_k5.json']:
    for r in json.load(open(f)):
        if r['pass']: ref.add((r['table'],r['kind'],r['k']))
for l in open('referee/wide/results.jsonl'):
    r=json.loads(l)
    if r.get('pass') or r.get('PASS'): ref.add((r['table'],r['kind'],r['k']))
for f in ['referee/unequal/results.json','referee/unequal/results_inv3.json','referee/unequal/results_inv4.json','referee/unequal/results_inv5.json','referee/wide/inv5_equal_results.json','referee/unequal/results_inv6.json','referee/wide/inv6_equal_results.json','referee/unequal/results_inv7.json','referee/wide/inv7_equal_results.json','referee/wide/inv8_equal_results.json','referee/wide/a303314_results.json']:
    for r in json.load(open(f)):
        if r.get('PASS'): ref.add((r['table'],r.get('kind','column'),r['k']))
for l in open('referee/wide/k7_results.jsonl'):
    r=json.loads(l)
    if r.get('pass') or r.get('PASS'): ref.add((r['table'],r['kind'],r['k']))
stated=[r for r in recs.values() if r['stated_order']]
new=[r for r in recs.values() if not r['stated_order']]
def good(r): return r['proved'] and ((r['order_match'] and r['onset_match']) or r['my_order']==0)
zero=[r for r in recs.values() if r['stated_order'] and r['my_order']==0]
print('zero columns (stated recurrence holds trivially):',len(zero))
print('stated k>=2:',sum(1 for r in recs.values() if r['stated_order'] and r['k']>=2),' k=1:',sum(1 for r in recs.values() if r['stated_order'] and r['k']==1))
print('unequal-variant stated:',sum(1 for r in recs.values() if r['stated_order'] and r.get('unequal')))
print('stated', len(stated), 'all match', sum(good(r) for r in stated), 'refereed', sum((r['table'],r['kind'],r['k']) in ref for r in stated))
print('  order>=10:', sum(1 for r in stated if r['stated_order']>=10), ' order>=50:', sum(1 for r in stated if r['stated_order']>=50), ' max order', max(r['stated_order'] for r in stated))
print('tables', len({r['table'] for r in stated}))
print('new', len(new), 'proved', sum(r['proved'] for r in new), 'refereed', sum((r['table'],r['kind'],r['k']) in ref for r in new))
coef=[r for r in stated if 'coeff_match' in r]; print('coeff compared', len(coef), 'equal', sum(r['coeff_match'] for r in coef))
# master table
rows=sorted(recs.values(), key=lambda r:(r['table'],r['kind'],r['k']))
with open('hardin/ALL_RESULTS.md','w') as f:
    f.write('| table | kind | width | S | adjacency | stated order | stated "for n>" | proved order | holds from n = | automaton bound | coefficients compared | second check |\n|---|---|---|---|---|---|---|---|---|---|---|---|\n')
    for r in rows:
        f.write(f"| {r['table']} | {r['kind']} | {r['k']} | {','.join(map(str,r['S']))} | {r['adj']} | {r['stated_order'] or '-'} | {r['stated_n_gt'] if r['stated_n_gt'] is not None else '-'} | {len(r['q'])} | {r['my_onset']} | {r.get('lumped',r.get('states'))} | {r.get('coeff_match','-')} | {'pass' if (r['table'],r['kind'],r['k']) in ref else 'not run'} |\n")
json.dump([{k:v for k,v in r.items()} for r in rows], open('hardin/ALL_RESULTS.json','w'))
