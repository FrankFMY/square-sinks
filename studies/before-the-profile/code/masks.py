"""Exact certificates for the two-boundary problem. Python 3.10+, no packages."""
from fractions import Fraction as F
from collections import Counter
from itertools import product, combinations
from math import comb
from pathlib import Path
import csv
import sys

if not __debug__:
    raise RuntimeError("Run without -O")

def cube(n):
    return [(v, v ^ (1 << i)) for v in range(1 << n) for i in range(n)
            if not (v >> i) & 1]

def wedges(edges):
    return sum(comb(d, 2) for d in Counter(x for pair in edges for x in pair).values())

def extremal4():
    # For each direction use an arbitrary downset of the other three coordinates.
    # A vertex bitset records the endpoints of all selected edges in one direction.
    axes = []
    for i in range(4):
        bit = 1 << i
        bases = [v for v in range(16) if not v & bit]
        options = []
        for flags in product([0, 1], repeat=8):
            low = {v for v, f in zip(bases, flags) if f}
            if all((v & ~(1 << j)) in low for v in low for j in range(4)):
                options.append(sum((1 << v) | (1 << (v | bit)) for v in low))
        assert len(options) == 20
        axes.append(options)
    maximum = [-1] * 33
    count = 0
    for sets in product(*axes):
        m = sum(s.bit_count() for s in sets) // 2
        w = sum((a & b).bit_count() for a, b in combinations(sets, 2))
        maximum[m] = max(maximum[m], w)
        count += 1
    assert count == 160000 and min(maximum) == 0
    for m in range(33):
        assert maximum[32-m] == 96 - 6*m + maximum[m]
    return maximum

def sparse(n, m):
    assert 0 <= m <= 2*n-1
    return comb(m, 2) if m <= n else comb(n, 2) + comb(m-n+1, 2)

def build_order(n):
    # Disjoint blocks of four stars whose centres are squares.
    # Within each block, process the four centres in cyclic order.
    seen, order = set(), []
    for b in range(0, 1 << n, 4):
        if b.bit_count() % 2:
            continue
        for offset in (0, 1, 3, 2):
            v = b | offset
            for i in range(n):
                e = tuple(sorted((v, v ^ (1 << i))))
                if e not in seen:
                    order.append(e)
                    seen.add(e)
    assert len(order) == (4*n-4) * (1 << (n-3))
    return order

def uniform(M, m, k):
    # Weight a star's positive centre by j and each of k negative leaves by 1.
    # X is the number of unqueried arms.
    px = [F(comb(k,x)*comb(M-k,m-x),comb(M,m)) if 0 <= m-x <= M-k else F()
          for x in range(k+1)]
    assert sum(px) == 1
    best, j = max((sum(min(t,x)*p for x,p in enumerate(px))/(k+t),t)
                  for t in range(1,k+1))
    # Independently construct a matching rule, putting errors on the centre
    # first in the events with the most missing arms.
    if m:
        assert px[j] > 0
        tie = (best - sum(px[j+1:])) / px[j]
        assert 0 <= tie <= 1
        g = [F(x>j) if x!=j else tie for x in range(k+1)]
        assert sum(p*f for p,f in zip(px,g)) == best
        assert sum(p*x*(1-g[x]) for x,p in enumerate(px))/k == best
    return best

def check_rule(delta, t):
    # Symmetric pair of incident edges, Pr[miss each] = delta, Pr[miss both] = t.
    assert 0 <= t <= delta and 1-2*delta+t >= 0
    if not delta:
        return F()
    if t >= delta/2:
        both = delta/(2*t)
        one = F()
    else:
        both = F(1)
        one = (delta-2*t)/(3*(delta-t))
    assert 0 <= one <= 1 and 0 <= both <= 1
    pos = t*both + 2*(delta-t)*one
    neg = delta - t*both - (delta-t)*one
    assert pos == neg == max(delta/2,(2*delta-t)/3)
    return pos

def verify(n, exact4):
    M = n << (n-1)
    W = M*(n-1)
    order = build_order(n)
    deg = [0]*(1 << n)
    w = 0
    for m in range(M+1):
        q = M-m
        delta = F(m,M)
        tu = F(m*(m-1),M*(M-1))
        ru = uniform(M,m,2)
        assert ru == check_rule(delta,tu)
        exact = None
        if m <= M//2:
            if m:
                a,b = order[m-1]
                w += deg[a]+deg[b]
                deg[a] += 1
                deg[b] += 1
            if m <= 2*n-1:
                exact = sparse(n,m)
                assert w == exact
            if m >= 2*n-2:
                assert 2*w >= m*(n-1)
            t = F(w,W)
            if n == 4:
                assert exact4[m] >= w
        else:
            assert tu >= delta/2
            t = tu
        if n == 4:
            if exact is not None:
                assert exact == exact4[m]
            exact = exact4[m]
        lower = delta/2 if exact is None else max(delta/2,(2*delta-F(exact,W))/3)
        if tu >= delta/2:
            design, mix = "uniform", F(0)
        elif t <= delta/2:
            design, mix = "block", F(1)
        else:
            design, mix = "mixture", (delta/2-tu)/(t-tu)
        assert 0 <= mix <= 1
        theta = mix*t+(1-mix)*tu
        assert check_rule(delta,theta) == lower <= ru
        if theta <= delta/2 and m:
            # Distinct positive endpoints. At most one event is eligible
            # at any positive root. On a negative root only its arm matters.
            coin = delta/(2*(delta-theta))
            assert 0 <= coin <= 1
            assert coin*(delta-theta) == delta/2
        yield [n,q,m,'' if exact is None else exact,design,mix,lower,ru]

def direct_four():
    # No compression in this check. Try all 35,960 masks of 4 missing edges.
    edges = cube(4)
    h = Counter(wedges(sub) for sub in combinations(edges,4))
    assert sum(h.values()) == 35960 and max(h) == 6 and h[6] == 16
    s = Counter(sum(0 in e and max(e) in (1,2) for e in sub)
                for sub in combinations(edges,4))
    assert F(s[2],sum(s.values())) == F(3,248)
    assert uniform(32,4,2) == F(59,744)
    return h

def main(folder):
    ws = extremal4()
    print("Q4 compressed masks: 160000. Full m=4 histogram:",sorted(direct_four().items()))
    with (folder/'risk.csv').open('w',newline='') as out:
        wr = csv.writer(out,lineterminator='\n')
        wr.writerow(['n','queried','omitted','max_incident_pairs_if_certified','design',
                     'weight_on_block','optimal_error','uniform_error'])
        for n in range(4,9):
            rows = list(verify(n,ws))
            wr.writerows(rows[::-1])
            print('n =',n, 'budgets =',len(rows),
                  'improved over uniform =',sum(row[-2] < row[-1] for row in rows))
    tests=0
    for n in range(3,8):
        M=n << (n-1)
        for k in range(1,n-1):
            for m in range(M+1):
                u=uniform(M,m,k)
                assert u>=F(m,2*M)
                if k==1: assert u==F(m,2*M)
                if m==1: assert u==F(k,(k+1)*M)
                tests+=1
    print("Uniform rules verified at", tests, "parameter triples.")

if __name__ == '__main__':
    main(Path(sys.argv[1]) if len(sys.argv)>1 else Path.cwd())
