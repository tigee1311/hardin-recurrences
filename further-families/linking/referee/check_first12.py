from config import entries
from tm import Problem, Strip
import sys, json
res = {}
for E in entries(all_entries=True):
    if E['width'] > 7: 
        print(E['anum'], 'width', E['width'], 'skipped'); continue
    P = Problem(E['edges'], E['maxdeg'], E['notri'], E['nocol'])
    st = Strip(P, E['width'])
    f = E['first12']
    # terms a(offset..offset+11)
    vals = []
    layer = {(0,)*E['width']: 1}
    n_needed = E['offset'] + len(f) - 1
    for n in range(E['offset'], n_needed + 1):
        if n == 0:
            vals.append(1); continue
        # compute a(n) from scratch-style incremental: a(n) = sum layer(after n-1 rows) * v
        pass
    # simple: direct
    from tm import count_direct
    vals = []
    layer = {(0,)*E['width']: 1}
    for n in range(1, n_needed + 1):
        a = sum(c * w for s, c in layer.items() for w in st.row(s, True).values())
        if n >= E['offset']: vals.append(a)
        new = {}
        for s, c in layer.items():
            for t, w in st.row(s, False).items():
                new[t] = new.get(t, 0) + c * w
        layer = new
    if E['offset'] == 0: vals = [1] + vals
    ok = vals == f
    res[E['anum']] = ok
    print(E['anum'], E['kind'], E['width'], E['edges'], 'OK' if ok else ('MISMATCH', vals, f), flush=True)
json.dump(res, open('first12_check.json', 'w'), indent=1)
