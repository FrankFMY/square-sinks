"""Optional construction search. Use verify.py to check existing witnesses."""
from collections import Counter
from fractions import Fraction as F
from math import lcm
from pathlib import Path
import json
from score import score, analytic_h

DATA = Path(__file__).resolve().parents[1] / 'data'


def intervals(n):
    # Larger b satisfy the exterior estimate even for h=7, lambda=1/8.
    bs = range((n+13)//2+1)
    ranks = list(range(5,9)) + [n-i for i in range(4)]
    D = lcm(*(score(n,K,b).denominator for b in bs for K in ranks))
    A = {K: [int(score(n,K,b)*D) for b in bs] for K in ranks}

    def add(t,C,left,right,cross,counts,variable):
        lo,hi = F(0), F(1,8) if cross else F(1)
        for x,y in zip(left,right):
            if max(x,y)<0:
                return
            if x<0:
                lo=max(lo,F(-x,y-x))
            elif y<0:
                hi=min(hi,F(x,x-y))
            if lo>hi:
                return
        step = -2*C if cross else 1
        a,b = sorted((F(t+lo*step,C),F(t+hi*step,C)))
        if b>0 and a<=7:
            yield (max(a,F(0)),min(b,F(7)),sorted([k,v] for k,v in counts.items() if v),
                   -1 if cross else variable)

    for j in (4,5,6):
        C = 1<<j
        for K in (j+1,j+2):
            for r in range(1,1+7*C//(n-K)):
                m = C-r
                for low in ([0,1] if n%2==0 else [0]):
                    delta = 1 if n%2==0 and low==0 else 2
                    for u in range(m):
                        base = [r*y+(m-u-1)*z+u*f
                                for y,z,f in zip(A[K],A[n-low],A[n-low-delta])]
                        for v in range(delta):
                            t=r*(n-K)+m*low+delta*u+v
                            if t>7*C:
                                break
                            a=[x+y for x,y in zip(base,A[n-low-v])]
                            aa=[x+y for x,y in zip(base,A[n-low-v-1])]
                            counts=Counter({n-K:r,low:m-u-1,low+delta:u})
                            counts[low+v]+=1
                            yield from add(t,C,a,aa,False,counts,low+v)
                            other=[(C*(n-2*b+1)-t)*D for b in bs]
                            yield from add(t,C,a,other,True,counts,low+v)


def chain(n):
    end = analytic_h(n)
    out = []
    ordered = sorted(intervals(n), reverse=True)
    while ordered:
        best = None
        while ordered and ordered[-1][0] <= end:
            item = ordered.pop()
            if item[1]>end and (best is None or item[1]>best[1]):
                best = item
        if best is None:
            break
        lo,hi,pairs,variable = best
        out.append([str(end),str(hi),pairs,variable])
        end = hi
    return out


if __name__ == '__main__':
    data = {str(n):chain(n) for n in range(50,101)}
    (DATA/'schedules.json').write_text(json.dumps(data,separators=(',',':'))+'\n')
