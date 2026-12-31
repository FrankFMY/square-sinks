"""Cross-check integer budgets around all boundaries of the first half."""
import csv
from fractions import Fraction as F
from pathlib import Path
import sys

study = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(study.parent/'cube-risk'/'code'))
from optimal import fast, generic_bounds
from score import require, analytic_h


def main():
    with (study/'data'/'coverage.csv').open() as src:
        band = {int(r['n']):F(r['band_start']) for r in csv.DictReader(src)}
    require(set(band)==set(range(50,101)))
    tests = 0
    for n in [*range(3,129),129,140,141,255,256,257,511,512,513,1024,1025]:
        M = n*2**(n-1)
        if n<=95:
            start = F(0)
        elif n<=100:
            start = band[n]
        else:
            start = F(1,2)-F(13,8*n)
        base = 473*M//1024
        # Independently convert the study 07 type-5 offset to an integer budget.
        h = F(n-5,16)-(F(35,32)-F(17*n,3200))
        previous = F(0) if n<50 else band[n] if n<=100 else (n-1-analytic_h(n))/(2*n)
        old = -((-M*previous)//1)
        left = (n-1-h)*M//(2*n) if 96<=n<=140 else base
        right = -((-M*start)//1)
        require((left+1>=right)==(n<=95),n)
        for q in sorted({0,1,M//4,M//2-1,M//2,old-1,old,old+1,base-1,base,base+1,left-1,left,left+1,right-1,right,right+1}):
            if not 0<=q<=M//2:
                continue
            value,_ = fast(n,q)
            lower = F(M-q,2*M)
            if q<=left or q>=right:
                require(value==lower,n,q,value)
            else:
                require(value is None,n,q)
                lo,hi = generic_bounds(n,q)
                require(lower==lo<hi<=F(M-left,2*M),n,q,lo,hi)
            tests += 1
    print('Integer first-half boundary checks',tests)


if __name__=='__main__':
    main()
