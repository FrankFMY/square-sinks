"""Exact lower scores for one block. No tree, cube or batch enumeration."""
from fractions import Fraction as F
from functools import cache
from math import comb


def require(cond, *details):
    if not cond:
        raise ValueError(details)


def gain(K, x, c, z):
    """Extra units in 4K E[L] over K+2+(K mod 2).

    c counts occupied sites and z counts sites with at least two links.
    """
    base = K + 2 + K % 2
    if not x:
        return 4*K - base
    if x == 1:
        return 2*K + 2 - base
    penalty = max(6, 3*c + 2*z)
    parity = 2*((x - c - z + 1 - K % 2)//2)
    return max(0, 2*x-base, 2*K+6-penalty-base, parity)


@cache
def weighted_gain(K, x, b):
    """Sum the lower bound over all x-subsets of the balanced b links."""
    p = K+1-x
    small, large_count = divmod(b,p)
    hist = {(0,0,0): 1}
    remaining = b
    for i in range(p):
        size = small + int(i < large_count)
        remaining -= size
        nxt = {}
        for (used,c,z), count in hist.items():
            for a in range(max(0,x-used-remaining), min(size,x-used)+1):
                key = (used+a, c+int(a>0), z+int(a>1))
                nxt[key] = nxt.get(key,0) + count*comb(size,a)
        hist = nxt
    require(sum(hist.values()) == comb(b,x), K,x,b)
    return sum(count*gain(K,x,c,z) for (a,c,z),count in hist.items())


@cache
def score(n,K,b):
    """Slack in 4n E[L] relative to n+1+(n-K), with zero crossing rate."""
    require(1<=K<=n and 0<=b<=n, n,K,b)
    total = 0
    for x in range(max(0,K-n+b),min(b,K)+1):
        # A weaker closed bound keeps computations for large K inexpensive.
        if K <= 13:
            z = weighted_gain(K,x,b)
        else:
            z = comb(b,x)*max(0,2*x-K-2-K%2)
        total += comb(n-b,K-x)*z
    return F(n,K)*(2+K%2+F(total,comb(n,K))) - 1 - (n-K)


def analytic_h(n):
    """Dimension-only upper-band width in units of h."""
    if n < 16:
        return F(2)
    j = (n-1).bit_length()
    K = j+1+j%2
    return 2 + F(1,2*K)
