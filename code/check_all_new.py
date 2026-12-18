"""Run check_recurrence.check on every new record, 3 processes."""
import csv, gzip, json, sys
from multiprocessing import Pool
import check_recurrence as C
rows = {(r['table'], r['direction'], r['index']): r for r in csv.DictReader(open(sys.argv[2]))}
def job(rec):
    row = rows[(rec['table'], rec['direction'], str(rec['index']))]
    ok, sharp, data, D = C.check(row, rec)
    return rec['table'], rec['direction'], rec['index'], ok and sharp and data
if __name__ == '__main__':
    recs = [json.loads(l) for l in gzip.open(sys.argv[1], 'rt')]
    recs = [r for r in recs if rows[(r['table'], r['direction'], str(r['index']))]['status'] == 'new']
    recs.sort(key=lambda r: len(r['q']))
    good = 0
    with Pool(3) as p:
        for t, d, k, ok in p.imap_unordered(job, recs, chunksize=8):
            good += ok
            print('PROBLEM' if not ok else 'ok', t, d, k, flush=True)
    print('checked', len(recs), 'all fine', good)
