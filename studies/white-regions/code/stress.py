"""Diagnostic tests of the white-component calculation, independent of check.py."""
from random import Random

rng = Random(88034)


def score(tree, weights):
    """Sum 2*F using 2^k as common denominator. Root at site zero."""
    k = len(tree)-1
    sub = weights.copy()
    for v in range(k, 0, -1):
        sub[tree[v]] += sub[v]
    assert sub[0] == 1
    branches = [[] for _ in tree]
    for v in range(1, k+1):
        branches[tree[v]].append(sub[v])
        branches[v].append(1-sub[v])
    value = 0
    for s, arms in zip(weights, branches):
        d = len(arms)
        value += (1 << (k+1-d))*((k-d)*max(s, 0) + 2*sum(max(s+r, 0) for r in arms))
    delta = max(map(len, branches))
    assert value >= (k+delta)*((1 << k)+(1 << (k+1-delta)))
    return value


def projected_score(tree, weights, kept):
    parents, mass, vertex = [None], [weights[0]], [0]
    for v, parent in enumerate(tree[1:], 1):
        if v in kept:
            vertex.append(len(parents))
            parents.append(vertex[parent])
            mass.append(weights[v])
        else:
            vertex.append(vertex[parent])
            mass[vertex[v]] += weights[v]
    return score(parents, mass)


def direct(tree, s, labels, scale):
    """White components in the original tree, retaining zero-mass negative leaves."""
    component = [-1]*len(s)
    mass, exits = [], []
    for v, tag in enumerate(labels):
        parent = tree[v]
        other = labels[parent] if v else -1
        joined = v and min(tag, other) >= 0 and (tag == other or min(tag, other) == 0)
        if joined:
            component[v] = component[parent]
        else:
            if other >= 0:
                exits[component[parent]] += 1
            if tag >= 0:
                component[v] = len(mass)
                mass.append(0)
                exits.append(int(bool(v)))
        if tag >= 0:
            mass[component[v]] += s[v]
    return sum(max(t, 0) << (scale-d) for t, d in zip(mass, exits))


def test_identity(tree, s, k):
    n = len(tree)-1
    kept = rng.sample(range(1, n+1), k)
    coords = [0]
    for v in range(1, n+1):
        coords.append(coords[tree[v]] ^ (1 << kept.index(v) if v in kept else 0))
    total = baseline = 0
    for bit in range(k):
        for flip in range(1 << k):
            inside = 1 << bit
            labels = [(-1 if (x ^ flip) != inside else 1)
                      if (x ^ flip) & inside else 0 for x in coords]
            total += direct(tree, s, labels, k)
            baseline += max(0, sum(t for t, label in zip(s, labels) if label == 0))
    # Average the direct sum over oriented cuts and translations.
    score2 = projected_score(tree, s, set(kept))
    unit = 1 << (k-1)
    assert 4*total*unit == 2*baseline*(1 << k)*(unit-1) + score2*(1 << k)


def test_touching(tree, s):
    # At common depth four and five take adjacent prefixes 0000 and 00010.
    # Average over flips with a fixed primary and fixed axis order. Compute
    # the independent single-region sums and subtract one exterior term.
    kept = rng.sample(range(1, len(tree)), 6)
    coords = [0]
    for v in range(1, len(tree)):
        coords.append(coords[tree[v]] ^ (1 << kept.index(v) if v in kept else 0))
    base = both = separate = 0
    for flip in range(64):
        labels = []
        for x in coords:
            a = x ^ flip
            labels.append(0 if not a & 1 else 1 if a & 31 == 1 else 2 if a == 17 else -1)
        both += direct(tree, s, labels, 6)
        for tag in (1, 2):
            separate += direct(tree, s, [-1 if x == tag else x for x in labels], 6)
        base += direct(tree, s, [-1 if x > 0 else x for x in labels], 6)
    assert both == separate-base


def case(n):
    m = rng.randint(2, n-1)
    tree = [None]+[rng.randrange(min(v, m)) for v in range(1, n+1)]
    weights = [rng.randint(-8, 8) for _ in range(m-1)]
    weights += [1-sum(weights)]+[0]*(n+1-m)
    return tree, weights


def neighbourhood_test():
    """Compare the sorted upper bound with a direct calculation on small masks."""
    from math import comb, factorial
    from fractions import Fraction as F
    from itertools import permutations
    for _ in range(120):
        n = rng.randint(5, 7)
        r = rng.randint(2, (n-1)//2)
        t = n-2*r
        # The edges in this radius-two star are distinct cube edges.
        centre = [rng.randrange(2) for _ in range(n)]
        tip = [[int(i != j and rng.randrange(2)) for j in range(n)] for i in range(n)]
        a = sorted(F(n-1-sum(row), n-1) for row, hit in zip(tip, centre) if not hit)
        drops = [F(comb(n-j, r-1), comb(n-1, r-1))-v for j, v in enumerate(a, 1)]
        assert all(x >= y for x, y in zip(drops, drops[1:]))
        union = 1-F(r, n)*sum(max(0, v) for v in drops)
        cap = min(F(comb(len(a), t), comb(n, t)), union)
        clean = sum(not any(centre[i] for i in order[:t]) and
                    all(centre[i] or not tip[i][j]
                        for i,j in zip(order[t::2],order[t+1::2]))
                    for order in permutations(range(n)))
        assert F(clean, factorial(n)) <= cap
    print("120 small neighbourhood bounds checked against direct permutations")


if __name__ == '__main__':
    for _ in range(5000):
        score(*case(rng.randint(3, 100)))
    for _ in range(500):
        args = case(rng.randint(8, 18))
        test_identity(*args, rng.randint(3, 7))
        test_touching(*args)
    print("Seed 88034 passed 5,000 degree tests, 500 projection and 500 adjacency tests")
    neighbourhood_test()
