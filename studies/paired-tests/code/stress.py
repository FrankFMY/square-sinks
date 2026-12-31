"""Seeded diagnostics independent of the analytic proofs."""
from fractions import Fraction as F
from random import Random
from itertools import permutations, product
from math import comb, factorial
from layers import bound

rng = Random(93306)


def coefficient(n,r,t,counts):
    m = len(counts)
    poly = {(0,0):F(1)}
    for j in range(n):
        weight = min(F(1),F(counts[j],max(1,r-j))) if j<m else F(1)
        for (u,v),a in list(poly.items()):
            if u<r:
                poly[u+1,v] = poly.get((u+1,v),0)+a*weight
            if v<t and j<m:
                poly[u,v+1] = poly.get((u,v+1),0)+a
    return poly.get((r,t),0)/(comb(n,r)*comb(n-r,t))


def local():
    assert coefficient(5,2,1,[0,4,4,4])==F(1,2)
    for _ in range(100):
        n = rng.randrange(5,8)
        r = rng.randint(2,(n-1)//2)
        t = n-2*r
        unread = [rng.randrange(2) for _ in range(n)]
        tip = [[(i!=j)*rng.randrange(2) for j in range(n)] for i in range(n)]
        cap = coefficient(n,r,t,sorted(sum(tip[i]) for i in range(n) if unread[i]))
        good = sum(all(unread[i] for i in p[:t]) and
                   all(not unread[i] or tip[i][j] for i,j in zip(p[t::2],p[t+1::2]))
                   for p in permutations(range(n)))
        assert F(good,factorial(n))<=cap


def arms():
    for _ in range(1500):
        # Distinct axes make the following local readings freely specifiable.
        length = rng.randrange(1,6)
        arms = rng.randrange(2,7)
        data = [[(rng.randrange(5)==0,rng.randrange(5)==0) for _ in range(length)]
                for _ in range(arms)]
        hits = [next((j for j,p in enumerate(a) if any(p)),None) for a in data]
        active = [i for i,h in enumerate(hits) if h is not None]
        successes = 0
        for bits in product((0,1),repeat=len(active)):
            # An active arm needs an unread link at its first nonquiet pair.
            successes += all(not data[i][hits[i]][b] for i,b in zip(active,bits))
        assert successes<=1


def layers():
    n,k = 6,3
    cap = bound(n,k,1,2)
    for _ in range(8):
        def height(v,i):
            return (v & ~(1<<i)).bit_count()
        mask = {(v,i) for v in range(1<<n) for i in range(n)
                if not v&(1<<i) and (height(v,i)>k or (height(v,i)==k and rng.randrange(2)))}
        def read(v,i):
            return (v & ~(1<<i),i) in mask
        def ok(v,i,j,l):
            return not read(v,j) and (read(v,i) or not read(v^(1<<i),l))
        hits = sum(ok(v,*p[:3]) and ok(v,*p[3:]) for v in range(1<<n) for p in permutations(range(n)))
        assert F(hits,(1<<n)*factorial(n))<=cap


if __name__=='__main__':
    local()
    arms()
    layers()
    print('Seed 93306 passed 100 star comparisons, 1500 swaps and 8 direct layer masks')
