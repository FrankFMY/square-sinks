"""Exact certificate verifier for projected cube masks. Standard library only."""
from collections import Counter
from fractions import Fraction as F
from functools import cache
from math import factorial, perm
from pathlib import Path
import gzip
import json

from shapes import adjacency, trees

DATA = Path(__file__).resolve().parents[1] / 'data'


def check(ok, *msg):
    if not ok:
        raise ValueError(msg)


def placements(parents, d, w):
    """Count all colourings of this tree by masks of white vertices.

    Each edge uses its own axis. Pick an ordered injection and a root shift.
    White means binary value < w. Recurse on the most significant remaining bit.
    """
    n = len(parents) + 1
    full = (1 << n) - 1
    below = [1 << i for i in range(n)]
    for j in range(n-1, 0, -1):
        below[parents[j-1]] |= below[j]

    @cache
    def split(S, r):
        e = S.bit_count() - 1
        cut = w % (1 << r)
        if cut == 0:
            return {0: perm(r, e) << r}
        white = cut >= (1 << (r-1))
        count = Counter()
        if e < r:  # no edge uses this bit
            count[S if white else 0] += perm(r-1, e) << (r-1)
            count.update(split(S, r-1))
        for j, p in enumerate(parents, start=1):
            if (S >> j) & (S >> p) & 1:
                for U in (S & below[j], S & ~below[j]):
                    a = U.bit_count() - 1
                    # Axes of the monochromatic side are still distinct.
                    mul = perm(r-1-a, e-1-a)
                    mono = S ^ U if white else 0
                    for mask, value in split(U, r-1).items():
                        count[mask | mono] += value * mul
        return count

    result = split(full, d)
    split.cache_clear()
    check(sum(result.values()) == perm(d, n-1) << d, 'placement count')
    return result


def capacities(t, d, w):
    """All masses are in units of 1/(d! 4^d) when len(t) == d."""
    adj = [sum(1 << j for j in a) for a in adjacency(t)]
    counts = Counter()
    for white, ways in placements(t, d, w).items():
        while white:
            queue = white & -white
            comp = h = 0
            while queue:
                bit = queue & -queue
                queue -= bit
                comp |= bit
                neighbours = adj[bit.bit_length()-1]
                h += (neighbours & ~white).bit_count()
                queue |= neighbours & white & ~comp
            counts[comp] += ways << (d-h)
            white ^= comp
    return counts


def verify_row(t, d, w, cap, row, goal):
    check(tuple(row[0]) == t, 'tree order')
    den, used = row[1:]
    check(type(den) is int and den > 0, 'denominator')
    sums = [0] * (d+1)
    seen = set()
    for mask, num in used:
        check(type(mask) is int and mask in cap and mask not in seen, 'key')
        seen.add(mask)
        check(type(num) is int and 0 < num <= den * cap[mask], 'overdraw')
        for i in range(d+1):
            if mask >> i & 1:
                sums[i] += num
    check(all(s == den * goal for s in sums), 'unequal rates', d, w, t)


def boundary(d, w):
    return d*w - 2*sum(i.bit_count() for i in range(w))


def verify():
    end = F(1, 4)
    total = entries = 0
    with gzip.open(DATA / 'covers.json.gz', 'rt', encoding='utf8') as src:
        for record in src:
            d, w, goal, rows = json.loads(record)
            check(2 <= d <= 11 and 0 < w < 1 << d and type(goal) is int, 'parameters')
            scale = factorial(d) * 4**d
            start = max(1 - 2*F(goal, scale), F(boundary(d, w), 12 << d))
            high = 1 - F(w, 1 << d)
            check(start <= end < high, 'gap at n >= 12', start, end, high)
            check(len(trees(d+1)) == len(rows), 'incomplete tree list')
            for t, row in zip(trees(d+1), rows):
                cap = capacities(t, d, w)
                verify_row(t, d, w, cap, row, goal)
                entries += len(row[2])
            total += len(rows)
            print(d, w, len(rows), F(goal, scale), start, high, flush=True)
            end = high
    print('trees across masks', total, 'nonzero entries', entries)
    return end


if __name__ == '__main__':
    print('certified fraction for n >= 12', verify())
