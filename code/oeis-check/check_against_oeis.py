#!/usr/bin/env python3
"""Compare the proved recurrences with what the live OEIS says, before you submit edits.

Run on your own computer (oeis.org must be reachable). Python 3, no extra packages.

  python3 check_against_oeis.py ../supplementary/recurrences.csv ../supplementary/coefficients.jsonl.gz [TABLE ...]

For each table it downloads the entry in OEIS text format, reads every "Empirical"
recurrence for a column or row, and compares it with ours. It then searches for the
separate OEIS pages of single columns and rows ("Column k of A......") and compares
their "Empirical" recurrences too. Results go to oeis_check_report.csv, and a list of
column and row pages whose recurrences match goes to column_pages_to_edit.csv.

Statuses
  match            coefficients written out and equal to ours, same range of validity
  match_order      only "[order d] for n>N" given, and d and N equal ours
  later_start      same recurrence, but the OEIS states a later start than we prove. The statement is
                   still true, but the paper says the starts agree, so look at it by hand
  check_offset     single-column page with an offset other than 1, so n may be shifted, look by hand
  MISMATCH         differs from ours, look at it by hand before editing
  unparsed         could not read the formula, look at it by hand
  missing_on_oeis  we have a stated record but found no matching line on the page
"""
import csv, gzip, json, re, sys, time, urllib.request, urllib.parse

BASE = 'https://oeis.org/search?fmt=text&q='


def fetch(query, start=0):
    url = BASE + urllib.parse.quote(query) + (f'&start={start}' if start else '')
    req = urllib.request.Request(url, headers={'User-Agent': 'recurrence-check/1.0'})
    for attempt in range(4):
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                return r.read().decode('utf-8', 'replace')
        except Exception as e:
            time.sleep(5 * (attempt + 1))
    raise RuntimeError('could not fetch ' + url)


def entries(text):
    """Split OEIS text output into {anum: {'F': [...], 'C': [...], 'Y': [...], 'N': [...]}}."""
    out = {}
    for line in text.splitlines():
        m = re.match(r'%([A-Za-z]) (A\d{6}) ?(.*)$', line)
        if not m:
            continue
        tag, anum, rest = m.groups()
        out.setdefault(anum, {}).setdefault(tag, []).append(rest)
    return out


TERM = re.compile(r'([+-]?)\s*(\d*)\s*\*?\s*a\(n\s*-\s*(\d+)\)')


def parse_rhs(rhs):
    """'3*a(n-1) +a(n-2) -2*a(n-4) for n>6' -> ({1:3,2:1,4:-2}, 6) or None."""
    rhs = rhs.strip().rstrip('.')
    m = re.search(r'for n\s*>\s*(\d+)', rhs)
    ngt = int(m.group(1)) if m else None
    body = rhs[:m.start()] if m else rhs
    body = body.replace(' ', '')
    if re.search(r'[a-zA-Z]', re.sub(r'a\(n-\d+\)', '', body)):
        return None                                    # polynomial or other form
    coef = {}
    pos = 0
    for t in TERM.finditer(body):
        if t.start() != pos:
            return None
        sign, num, lag = t.groups()
        c = int(num) if num else 1
        coef[int(lag)] = coef.get(int(lag), 0) + (-c if sign == '-' else c)
        pos = t.end()
    if pos != len(body) or not coef:
        return None
    return coef, ngt


def parse_table_formulas(flines):
    """Return {(direction, index): item} from the %F lines of a table entry."""
    text = ' '.join(flines)
    found = {}
    for block in re.finditer(r'Empirical for (column|row) [kn]\s*:(.*?)(?=Empirical for (?:column|row)|$)', text):
        direction, body = block.group(1), block.group(2)
        for it in re.finditer(r'\b[kn]\s*=\s*(\d+)\s*:\s*(.*?)(?=\s[kn]\s*=\s*\d+\s*:|$)', body):
            idx, rhs = int(it.group(1)), it.group(2).strip()
            found[(direction, idx)] = parse_item(rhs)
    return found


def parse_item(rhs):
    m = re.match(r'\[order (\d+)\](?:\s*for n\s*>\s*(\d+))?', rhs)
    if m:
        return ('order', int(m.group(1)), int(m.group(2)) if m.group(2) else None)
    m = re.match(r'a\(n\)\s*=\s*(.*)$', rhs)
    if m:
        p = parse_rhs(m.group(1))
        if p:
            return ('coef', p[0], p[1])
    return ('unparsed', rhs[:200], None)


def compare(item, q, start):
    d = len(q)
    if item is None:
        return 'missing_on_oeis', ''
    kind, a, ngt = item
    if kind == 'unparsed':
        return 'unparsed', a
    if kind == 'order':
        their_start = (ngt + 1) if ngt is not None else a + 1
        if a != d:
            return 'MISMATCH', f'order {a} vs ours {d}'
        if their_start == start:
            return 'match_order', ''
        return ('later_start', f'n>{ngt}') if their_start > start else ('MISMATCH', f'they start at {their_start}, ours {start}')
    theirs = [a.get(i, 0) for i in range(1, max(list(a) + [d]) + 1)]
    while theirs and theirs[-1] == 0:
        theirs.pop()
    their_start = (ngt + 1) if ngt is not None else len(theirs) + 1
    if d == 0:
        return 'match', 'zero sequence, any recurrence holds'
    if theirs != q:
        return 'MISMATCH', 'coefficients differ'
    if their_start == start:
        return 'match', ''
    return ('later_start', f'n>{ngt}') if their_start > start else ('MISMATCH', f'they start at {their_start}, ours {start}')


def main():
    rows = list(csv.DictReader(open(sys.argv[1])))
    coefs = {}
    for l in gzip.open(sys.argv[2], 'rt'):
        r = json.loads(l)
        coefs[(r['table'], r['direction'], r['index'])] = (r['q'], r['holds_from_n'])
    tables = sorted({r['table'] for r in rows})
    if len(sys.argv) > 3:
        tables = [t for t in tables if t in sys.argv[3:]]
    report = open('oeis_check_report.csv', 'w', newline='')
    W = csv.writer(report)
    W.writerow(['table', 'page', 'direction', 'index', 'our_status', 'result', 'detail'])
    pages = open('column_pages_to_edit.csv', 'w', newline='')
    P = csv.writer(pages)
    P.writerow(['page', 'table', 'direction', 'index', 'order', 'holds_from_n', 'result'])
    md = open('column_page_edits.md', 'w')
    md.write('# Suggested edits for single column and row pages\n\nEach page below states an empirical recurrence that equals the proved one.\n\n')
    counts = {}
    for t in tables:
        E = entries(fetch('id:' + t)).get(t, {})
        found = parse_table_formulas(E.get('F', []))
        for r in [x for x in rows if x['table'] == t]:
            key = (r['direction'], int(r['index']))
            q, start = coefs[(t, r['direction'], int(r['index']))]
            if r['status'] == 'stated' or key in found:
                res, det = compare(found.get(key), q, start)
            else:
                res, det = 'new', ''
            counts[res] = counts.get(res, 0) + 1
            W.writerow([t, t, r['direction'], r['index'], r['status'], res, det])
        time.sleep(1)
        # single-column and single-row pages that point to this table
        allent = {}
        for start_at in range(0, 100, 10):
            got = entries(fetch(t, start_at))
            time.sleep(1)
            fresh = {k: v for k, v in got.items() if k not in allent}
            allent.update(fresh)
            if len(got) < 10 or not fresh:
                break
        for anum, e in allent.items():
            if anum == t:
                continue
            blob = ' '.join(e.get('C', []) + e.get('Y', []))
            m = re.search(r'(Column|Row) (\d+) of ' + t + r'\b', blob)
            if not m:
                continue
            direction, idx = m.group(1).lower(), int(m.group(2))
            if (t, direction, idx) not in coefs:
                continue
            q, start = coefs[(t, direction, idx)]
            item = None
            for f in e.get('F', []):
                mm = re.match(r'\s*Empirical:\s*a\(n\)\s*=\s*(.*)$', f)
                if mm:
                    p = parse_rhs(mm.group(1))
                    item = ('coef', p[0], p[1]) if p else ('unparsed', f[:200], None)
                    break
            res, det = compare(item, q, start) if item else ('no_empirical_line', '')
            off = (e.get('O') or ['1'])[0].split(',')[0].strip()
            if res in ('match', 'match_order', 'later_start') and off != '1':
                res, det = 'check_offset', f'offset {off}'
            W.writerow([t, anum, direction, idx, 'page', res, det])
            if res == 'match':
                P.writerow([anum, t, direction, idx, len(q), start, res])
                md.write(f'## {anum} ({direction} {idx} of {t})\n\nAdd to FORMULA\n\n```\nThe empirical recurrence above is true. '
                         f'Proof in the Adi link. - Ayush Adi, EDIT_DATE\n```\n\nAdd to LINKS the same Adi line as for {t}.\n\n')
        print(t, 'done', flush=True)
    report.close()
    pages.close()
    md.close()
    print('summary', counts)


if __name__ == '__main__':
    main()
