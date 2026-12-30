"""Optional witness search. Only this file uses SciPy/NumPy."""
from math import lcm
import numpy as np
from scipy.optimize import linprog
from projections import (F, DATA, check, json, gzip, capacities, trees,
                         verify_row, factorial)

PLAN = [(4,11),(3,5),(6,39),(5,19),(6,37),(7,73),(4,9),
        (8,143),(7,71),(8,141),(9,281),(6,35),(9,279),(10,557),(8,139),
        (10,555),(9,277), (11,1107),(10,553),(11,1105),(10,552),(11,1103),(10,551)]


def witness(d, w, t, cap, target):
    keys = sorted(cap)
    A = np.array([[(v >> i) & 1 for v in keys] for i in range(d+1)])
    bounds = [(0, cap[i]) for i in keys]
    for objective in (np.zeros(len(keys)), -A.sum(axis=0)**2, np.arange(len(keys))):
        result = linprog(objective, A_eq=A, b_eq=np.full(d+1, target),
                         bounds=bounds, method='highs-ds')
        if not result.success:
            continue
        for limit in [1, 2, 6, 60, 1024]:
            values = [F(x).limit_denominator(limit) for x in result.x]
            den = lcm(*(x.denominator for x in values))
            row = [t, den, [[key, int(x*den)] for key,x in zip(keys,values) if x]]
            try:
                verify_row(t, d, w, cap, row, target)
            except ValueError:
                continue
            return row
    raise ValueError(('witness search failed', d, w, t, target))


def generate(path):
    previous = F(1,4)
    with gzip.GzipFile(filename=str(path), mode='wb', mtime=0) as out:
        for d,w in PLAN:
            size = factorial(d) * 4**d
            target = size * (1-previous) / 2
            check(target.denominator == 1, 'scaling', d, w)
            rows = []
            for t in trees(d+1):
                cap = capacities(t,d,w)
                rows.append(witness(d,w,t,cap,int(target)))
            previous = 1 - F(w,1 << d)
            payload = json.dumps([d,w,int(target),rows], separators=(',',':'))
            out.write((payload+'\n').encode())
            print(d,w,len(rows),max(r[1] for r in rows),previous,flush=True)


if __name__ == '__main__':
    generate(DATA / 'covers.json.gz')
