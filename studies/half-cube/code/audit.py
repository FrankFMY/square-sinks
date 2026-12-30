"""Small direct enumerations to catch implementation errors, independent of the LP."""
from collections import Counter
from itertools import permutations, product, combinations
from math import comb
from fractions import Fraction as F
import random

from shapes import adjacency, trees, shapes
from projections import placements, check
from obstruction import bounds


def direct_colours():
    total = 0
    for d in range(2,6):
        for t in trees(d+1):
            counts = {w: Counter() for w in range(1,1<<d)}
            for axes in permutations(range(d)):
                for origin in range(1<<d):
                    pos = [origin]
                    for i,p in enumerate(t):
                        pos.append(pos[p] ^ (1<<axes[i]))
                    for w,c in counts.items():
                        c[sum(1<<i for i,x in enumerate(pos) if x<w)] += 1
                        total += 1
            for w,c in counts.items():
                check(c == placements(t,d,w), 'colouring', d,w,t)
    return total


def total_clean(t,p,weights,queried,details=False):
    """Positive vertices have indices below p. Each edge has its child's index minus 1."""
    cells = [0]
    amounts = Counter({0:weights[0]})
    dirty = set()
    for e,parent in enumerate(t):
        cell = cells[parent]
        if e+1 < p:
            if e in queried:
                cell = e+1
            cells.append(cell)
            amounts[cell] += weights[e+1]
        elif e in queried:
            dirty.add(cell)
    if details:
        return cells[0] not in dirty
    return sum(max(0,mass) for v,mass in amounts.items() if v not in dirty)


def direct_facets():
    rng = random.Random(20261231)
    count = 0
    for d in range(1,9):
        for s in shapes(d,d):
            if len(s.parents) != d:
                continue
            t = s.parents
            for _ in range(50):
                mass = [rng.randint(-8,8) for i in range(s.p)]
                mass[0] += 1-sum(mass)
                pos = [0]
                for i,u in enumerate(t):
                    pos.append(pos[u] ^ (1<<i))
                score = 0
                for i in range(d):
                    for bit in (0,1):
                        observed = {j for j,u in enumerate(t)
                                    if j!=i and ((pos[u]>>i)&1)==bit}
                        score += total_clean(t,s.p,mass,observed)
                check(2*score >= d+2+d%2, 'facet',t,s.p,mass)
                count += 1
    return count


def direct_blocks():
    rng = random.Random(48151)
    cases = 0
    for d in range(4,9):
        for s in shapes(d,d):
            if len(s.parents) != d:
                continue
            t=s.parents
            for _ in range(20):
                qty = min(2, d-2)
                order = rng.sample(range(d),d)
                pivot = order[0]
                split = order[1:1+qty]
                rest = order[1+qty:]
                pos = [0]
                for i,u in enumerate(t):
                    pos.append(pos[u] ^ (1 << i))
                side = rng.randrange(2)
                inside = {i for i,u in enumerate(t)
                          if i!=pivot and ((pos[u]>>pivot)&1)==side}
                common = set(split) & inside
                label = {i:sum(((pos[t[i]]>>axis)&1)<<j for j,axis in enumerate(split))
                         for i in inside-common}
                choices = [set(rng.sample(rest,rng.randrange(len(rest)+1))) for _ in range(1<<qty)]
                mass = [rng.randrange(-5,6) for i in range(s.p)]
                uniform = sum(total_clean(t,s.p,mass,common|(inside & a)) for a in choices)
                mixed = 0
                for shift in range(1<<qty):
                    q = common | {i for i,k in label.items() if i in choices[shift^k]}
                    mixed += total_clean(t,s.p,mass,q)
                check(mixed==uniform, 'block additivity', t)
                cases += 1
    return cases


def direct_arms():
    count = 0
    for l in (1,2,3):
        n = 4*l+1
        p = 2*l+1
        t = [j for i in range(l) for j in (0,2*i+1)] + list(range(p))
        pos = [0]
        for j,u in enumerate(t):
            pos.append(pos[u] ^ (1<<j))
        for d in range(1,n):
            total = 0
            for i in range(n):
                for bit in (0,1):
                    inside = {e for e,u in enumerate(t) if e!=i and ((pos[u]>>i)&1)==bit}
                    for axes in combinations([a for a in range(n) if a!=i],d):
                        total += total_clean(t,p,[0]*p,inside.intersection(axes),True)
                        count += 1
            check(F(total,2*n*comb(n-1,d)) == bounds(l,d)[1], 'arm',l,d)
    return count


if __name__ == '__main__':
    for f in (direct_colours,direct_facets,direct_blocks,direct_arms):
        print(f.__name__, f(), flush=True)
