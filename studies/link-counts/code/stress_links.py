"""Small direct checks separate from the endpoint verifier."""
from fractions import Fraction as F
from itertools import combinations
from math import comb
from random import Random
from pathlib import Path
import sys
from score import gain, require, weighted_gain, analytic_h

sys.path.append(str(Path(__file__).resolve().parents[2]/'half-cube'/'code'))
from shapes import compositions, shapes
from audit import total_clean


def occupancies():
    cases=0
    for p in range(1,6):
        for b in range(9):
            for x in range(b+1):
                K=p-1+x
                if not K:
                    continue
                floor=weighted_gain(K,x,b)
                for sizes in compositions(b,p):
                    if tuple(sorted(sizes))!=sizes:
                        continue
                    bins=[j for j,s in enumerate(sizes) for _ in range(s)]
                    value=0
                    for chosen in combinations(range(b),x):
                        count=[0]*p
                        for i in chosen:
                            count[bins[i]]+=1
                        value+=gain(K,x,sum(v>=1 for v in count),sum(v>=2 for v in count))
                    require(value>=floor,'balance',sizes,x)
                    if max(sizes)-min(sizes)<=1:
                        require(value==floor,'balanced',sizes,x)
                    cases+=1
    return cases


def direct():
    rng=Random(31122026)
    cases=0
    for K in range(1,9):
        for s in shapes(K,K):
            if len(s.parents)!=K:
                continue
            t=s.parents
            for _ in range(54):
                # Include projections with newly bare leaves, and projections
                # with no links at all. The removed links become positive tips.
                kept=[i for i in range(s.b) if rng.getrandbits(1)]
                stripped=[i for i in range(s.b) if i not in kept]
                positions=t[s.p-1:]
                parents=t[:s.p-1]+tuple(positions[i] for i in stripped+kept)
                x=len(kept)
                p=K+1-x
                mult=[parents[p-1:].count(i) for i in range(p)]
                c=sum(a>=1 for a in mult)
                z=sum(a>=2 for a in mult)
                mass=[rng.randint(-5,5) for i in range(p)]
                mass[0]+=1-sum(mass)
                pos=[0]
                for i,u in enumerate(parents):
                    pos.append(pos[u]^(1<<i))
                no=full=0
                for axis in range(K):
                    for bit in (0,1):
                        observed={i for i,u in enumerate(parents)
                                  if i!=axis and ((pos[u]>>axis)&1)==bit}
                        no+=total_clean(parents,p,mass,observed)
                        full+=total_clean(parents,p,mass,observed|{axis})
                require(2*no>=K+2+K%2+gain(K,x,c,z),'no cross',parents,mass)
                require(full>=K-x,'cross',parents,mass)
                cases+=1
    return cases


def bridge():
    v=sum((4 if x<=1 else 2)*comb(26,x)*comb(24,5-x) for x in range(3))
    require(F(v,comb(50,5))==F(2816,2303),'n=50')
    for n in range(16,10001):
        j=(n-1).bit_length()
        k=j+1+j%2
        C=1<<j
        require(n>=2*k and C<2*n and k%2, n)
        require(analytic_h(n)<=2+F(3*n-4*k,k*C),n)
    return 10000-16+1


if __name__=='__main__':
    print('Occupancy checks',occupancies())
    print('Signed facet checks',direct())
    print('Extra analytic-band checks',bridge())
