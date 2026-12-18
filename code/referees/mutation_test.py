# Negative controls: the checker must reject wrong claims.
import json, copy, sys
sys.path.insert(0, '.')
from referee import job, RES
recs = json.load(open(RES))
sel = [r for r in recs if r['k'] <= 4]
bad = {'q0+1': 0, 'onset-1': 0, 'onset+1': 0, 'first_perturbed': 0}
tot = {x: 0 for x in bad}
for r in sel:
    m = copy.deepcopy(r); m['q'][0] += 1; tot['q0+1'] += 1; bad['q0+1'] += not job((0, m))['pass']
    if r['my_onset'] - 2 >= len(r['q']) + 1:
        m = copy.deepcopy(r); m['my_onset'] -= 1; tot['onset-1'] += 1; bad['onset-1'] += not job((0, m))['pass']
    if r['my_onset'] - 1 >= len(r['q']) + 1:
        m = copy.deepcopy(r); m['my_onset'] += 1; tot['onset+1'] += 1; bad['onset+1'] += not job((0, m))['pass']
    m = copy.deepcopy(r); m['first'][-1] += 1; tot['first_perturbed'] += 1; bad['first_perturbed'] += not job((0, m))['pass']
print({x: '%d/%d rejected' % (bad[x], tot[x]) for x in bad})
