BASE = {
 'hva': [(0,-1),(0,1),(-1,0),(1,0),(-1,1),(1,-1)],
 'ha':  [(0,-1),(0,1),(-1,1),(1,-1)],
 'hda': [(0,-1),(0,1),(-1,-1),(1,1),(-1,1),(1,-1)],
 'hv':  [(0,-1),(0,1),(-1,0),(1,0)],
 'king':[(a,b) for a in (-1,0,1) for b in (-1,0,1) if (a,b)!=(0,0)],
}
def offsets(key):
    if key in BASE: return BASE[key]
    if key.endswith('T') and key[:-1] in BASE:
        return [(dj,di) for (di,dj) in BASE[key[:-1]]]
    raise KeyError(key)
