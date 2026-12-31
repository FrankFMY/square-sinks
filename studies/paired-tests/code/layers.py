"""Upper bounds for clean hubs with arbitrary choices at a Hamming layer."""
from math import comb
from fractions import Fraction as F


def multiply(a,b):
    c = [0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b):
                c[i+j] += x*y
    return c


def maximum(value,m):
    """Integer maximum of a quadratic on [0,m]."""
    lo = value(0)
    if m==0:
        return lo
    hi = value(m)
    best = max(lo,hi)
    if m>1:
        delta = value(1)-lo
        a = (hi-lo-m*delta)/(m*m-m)
        if a<0:
            floor = (a-delta)//(2*a)
            for x in (floor,floor+1):
                if 0<x<m:
                    best = max(best,value(x))
    return best


def step(n,k,h,z,previous,Q,D):
    # Q free axes after this pair. z ones among the current Q+2 axes.
    c = (Q+2-z,z)
    free = c[h-k] if h-k in (0,1) else 0
    def value(u):
        unread = [size if h-i<k else u if h-i==k else 0 for i,size in enumerate(c)]
        total = F(0)
        for i in (0,1):
            h1 = h+1-2*i
            if not 0<=h1<=n:
                continue
            for j in (0,1):
                a = z-i-j
                den = c[i]*(c[j]-(i==j))
                if not den or not 0<=a<=Q:
                    continue
                stop = (c[i]-unread[i])*unread[j]*comb(Q,a)*D
                wait = unread[i]*(unread[j]-(i==j))*previous[h1][a]
                total += F(stop+wait,den)
        return total
    return -(-maximum(value,free)//1)


def bound(n,k,length,arms,D=10000):
    """All arrays are scaled by D. Only upward rounding is allowed."""
    extra = n-arms*(2*length+1)
    assert extra>=0
    A = [[D*int(h<=k),D*int(h-1<=k)] for h in range(n+1)]
    for L in range(1,length+1):
        A = [[step(n,k,h,z,A,2*L-1,D) for z in range(2*L+2)] for h in range(n+1)]
    ans = 0
    for h in range(n+1):
        links = [comb(extra,j)*int(h<=k)**(extra-j)*int(h-1<=k)**j for j in range(extra+1)]
        for _ in range(arms):
            links = multiply(links,A[h])
        ans += links[h]
    return F(ans,2**n*D**arms)


def uniform(n,k,q,length,arms,D=10000):
    # Optional comparison. Replace a uniform boundary subset by independent
    # statuses, charging the probability of a repeated draw in the coupling.
    size = n*comb(n-1,k)
    take = q-n*sum(comb(n-1,i) for i in range(k+1,n))
    assert 0<take<size
    def read(h):
        return D if h>k else -(-take*D//size) if h==k else 0
    def miss(h):
        return D if h<k else D-take*D//size if h==k else 0
    # Each step here uses a positive edge followed by a link at its far end.
    A = [[1] for _ in range(n+1)]
    for L in range(1,length+1):
        tail = [comb(2*L-1,j)*D**(2*L-1) for j in range(2*L)]
        B = []
        for h in range(n+1):
            C = [0]*(2*L+1)
            for i in (0,1):
                for a,v in enumerate(tail):
                    C[a+i] += read(h-i)*v
                h1 = h+1-2*i
                if 0<=h1<=n:
                    for j in (0,1):
                        for a,v in enumerate(A[h1]):
                            C[a+i+j] += miss(h-i)*miss(h1-j)*v
            B.append(C)
        A = B
    ans = 0
    t = n-2*length*arms
    for h in range(n+1):
        poly = [comb(t,j)*miss(h)**(t-j)*miss(h-1)**j for j in range(t+1)]
        for _ in range(arms):
            poly = multiply(poly,A[h])
        ans += poly[h]
    return F(ans,(2*D)**n)+F(n*(n-1),2*size)


if __name__=='__main__':
    for n,q,cap,floor in (
        (120,37454594446814540087197521292106693345,259763,265229),
        (126,2516931607301259301752472967305496386276,257720,265244)):
        l = (n-6)//6
        b = n-3*l
        z = (1-F(q,n*2**(n-1)))/2
        C = bound(n,n//2,l,3)
        risk = z+(z-C)/(2*b-1)
        assert C<F(cap,10**6) and risk>F(floor,10**6)>z
        U = uniform(n,n//2,q,l,3)
        if n==120:
            assert z+(z-U)/(2*b-1)>F(265622,10**6)
        print(n,'clean cap',C,'class risk at least',risk,'optimal risk',z)
