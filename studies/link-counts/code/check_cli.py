"""Cross-check first-half shortcuts at historical and current boundaries."""
import csv
from fractions import Fraction as F
from pathlib import Path
import sys

study = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(study.parent/'cube-risk'/'code'))
from optimal import fast, first_half_bands, generic_bounds, induced, prefix_size
from score import require, analytic_h


def main():
    with (study/'data'/'coverage.csv').open() as src:
        band = {int(r['n']):F(r['band_start']) for r in csv.DictReader(src)}
    require(set(band)==set(range(50,101)))
    for n in range(1,11):
        for v in range(1,1<<n):
            require(prefix_size(n,induced(v)+1)==v+1,n,v)
    tests = 0
    for n in [*range(3,141),141,179,200,219,220,255,256,257,*range(266,292),339,340,341,342,343,511,512,513,1024,1025,10000,25599,25600,25601,100000]:
        M = n*2**(n-1)
        spans = first_half_bands(n)
        analytic = first_half_bands(n,True)
        require((len(spans)==1)==(n<=277 or (n%2 and n<=341)),n)
        require((len(analytic)==1)==(n<=126),n)
        require(analytic[0][1]>=F(7,16),n)
        require(any(a<=F(15,32)-F(1,3200) and b>=F(15,32) for a,b in analytic),n)
        require(spans[-1][0]<=max(0,F(4*n-13,8*n)))
        require(spans[0][1]>=F(15,32),n)
        if n==278:
            require(spans==((0,F(4173267,8896000)),(F(23224141993,49461760000),F(1,2))),spans)
        if n>=25600:
            from math import isqrt
            m = isqrt(2*n//3+400)-20
            require(analytic[-1][0]<=F(1,2)-F(m+2,8*n),n)
        old = F(0) if n<50 else band[n] if n<=100 else (n-1-analytic_h(n))/(2*n)
        stage7 = F(1,2) if n<=95 else F(2983*n+1300,6400*n) if n<=140 else F(473,1024)
        require(spans[0][1]>=stage7 and spans[-1][0]<=old,n)
        points = {0, M//2, 473*M//1024, -((-M*old)//1), stage7*M//1}
        if n==120:
            points.add(37454594446814540087197521292106693345)
        if n==126:
            points.add(2516931607301259301752472967305496386276)
        if n==278:
            points.add(261*2**276)
        for a,b in spans+analytic:
            points.update([-((-M*a)//1), (M*b)//1])
        for q in sorted({p+i for p in points for i in (-1,0,1)}):
            if not 0<=q<=M//2:
                continue
            value,_ = fast(n,q)
            lower = F(M-q,2*M)
            if any(a*M<=q<=b*M for a,b in spans):
                require(value==lower,n,q,value)
            else:
                require(value is None,n,q)
                left = max((b*M)//1 for a,b in spans if b*M<q)
                lo,hi = generic_bounds(n,q)
                require(lower==lo<hi<=F(M-left,2*M),n,q,lo,hi)
            tests += 1
    print('Integer first-half boundary checks',tests)


if __name__=='__main__':
    main()
