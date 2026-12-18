import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
INV = os.path.join(HERE, '..', 'inventory.json')
TABLES = {
 'A220553': ('HVA', 1, False, False),
 'A220562': ('HA', 1, False, False),
 'A220595': ('HVDA', 2, False, False),
 'A220602': ('HVA', 2, True, False),
 'A220614': ('HV', 2, False, True),
 'A220621': ('HDA', 1, False, False),
 'A220632': ('HA', 2, False, False),
 'A220644': ('HVDA', 1, False, False),
 'A220652': ('HVDA', 2, True, False),
 'A220681': ('HVA', 2, False, True),
 'A220688': ('HVA', 2, False, False),
 'A220708': ('HA', 2, False, True),
 'A220718': ('HVDA', 2, False, True),
 'A220725': ('HDA', 2, False, False),
 'A220738': ('HDA', 2, False, True),
}
def entries(all_entries=False):
    from tm import transpose_edges
    inv = json.load(open(INV))
    out = []
    for t in inv:
        e, md, tri, col = TABLES[t['table']]
        for c in t['columns']:
            if c.get('external'): continue
            if c['kind'] == 'diagonal': continue
            if not all_entries and not (c.get('empirical') or c['anum'] == 'A220563'): continue
            if c['kind'] == 'column':
                width, edges = c['k'], e
            else:
                width, edges = c['n'] if 'n' in c and c['n'] else c['k'], transpose_edges(e)
            off = int(c['offset'].split(',')[0])
            out.append(dict(anum=c['anum'], table=t['table'], kind=c['kind'], width=width,
                            edges=edges, maxdeg=md, notri=tri, nocol=col, offset=off,
                            first12=c['first12'], emp=c.get('empirical'),
                            ntrans=c.get('n_terms_transcribed')))
    return out
