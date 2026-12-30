"""One facet, d whole axes. Exact failure certificates on two-edge arms."""
from fractions import Fraction as F
from math import comb
from itertools import product


def multiply(a,b):
    c = [0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            c[i+j] += x*y
    return c


def arm(pivot):
    # Edges e (hub to middle), f (middle to tip), a, b (two leaf links).
    # If hub is inside, descendants beyond the pivot are never observed.
    out = [0]*(5-int(pivot is not None))
    for bits in product((0,1), repeat=4):
        if pivot is not None and bits[pivot]:
            continue
        e,f,a,b = bits
        if pivot==0:
            f=a=b=0
        if pivot==1:
            b=0
        if e or (not a and (f or not b)):
            out[sum(bits)] += 1
    return out


def bounds(L,d):
    n = 4*L+1
    p = arm(None)
    h = [sum(t) for t in zip(*(arm(i) for i in range(4)))]
    if p != [1,2,4,3,1] or h != [4,9,10,4]:
        raise ValueError('arm polynomial')
    base = [1]
    for _ in range(L-1):
        base = multiply(base,p)
    inside = F(multiply(base,p)[d] + L*(multiply(base,h)+[0])[d],n*comb(n-1,d))
    a = F(d,n-1)
    spill = a*F(n-1-d,n-2)*F(n-2-d,n-3)
    outside = 1 - F(L,n)*(2*a+spill)
    clean = (inside+outside)/2
    target = F(2*n-d,4*n)
    gap = target-clean
    b = 2*L+1
    return target,clean,gap,gap/(1+2*b)


if __name__ == '__main__':
    for l,d in ((8,10),(55,203)):
        t,c,g,excess = bounds(l,d)
        if excess <= 0:
            raise ValueError('no obstruction')
        print('n',4*l+1,'d',d,'target',t,'clean',c,'gap',g,'excess',excess, float(excess))
