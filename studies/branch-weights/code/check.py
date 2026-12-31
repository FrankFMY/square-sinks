"""Reproduce the rational inequalities of Branch Weights. No external data."""
from fractions import Fraction as F
from math import comb

G = {5: F(183, 200), 6: F(163, 200), 7: F(3, 5)}
S = {5: F(3, 4), 6: F(3, 5), 7: F(1, 2)}


def require(test, *args):
    if not test:
        raise ArithmeticError(args)


def support(f, x, value, target, last=False):
    """For a convex sequence, only adjacent differences are needed."""
    require(f(x) == value and f(x) >= target, x, f(x), value, target)
    require(f(x - 1) >= f(x), 'left slope', x)
    if not last:
        require(f(x + 1) >= f(x), 'right slope', x)


def large():
    require(F(73, 80)**10 > F(2, 5) and F(53, 80)**10 > F(2, 180))
    require(F(39*37, 64) + F(41, 32) <= 36-12)
    require(F(121, 32) - F(144, 55) > F(4, 12))
    require(F(320, 323)*F(39, 32) == F(390, 323))
    require(F(320, 323)*F(3, 160) == F(6, 323))
    require(F(320, 323)*4 > 3)
    h = F(9, 4)
    require(F(7, 4*6) >= F(7-3, 2*7))
    require(F(84, 13) + F(42, 11) + F(28, 10) > 13)
    require(F(90, 13) + F(45, 11) + F(30, 14) > 13)
    require(3 + F(3, 13)*(h-1-F(448, 4096)) - F(1, 4096) >= 1+h)
    require(3 + F(67, 323)*(h-1-F(1, 128)) - F(1, 128*448) >= 1+h)
    require(448*3 >= 36**2 and 3*2**(37-9) > 37**2)


def links():
    def penalty(x, weight, cost):
        def f(a):
            p = weight*comb(14-a, x)
            if weight == 6:
                p += a*comb(14-a, x-1)
            return F(p, comb(14, x)) + cost*a/14
        return f

    support(penalty(3, 6, F(3)), 9, F(213, 91), F(7, 3))
    support(penalty(4, 1, F(5, 2)), 2, F(155, 182), F(5, 6))
    support(penalty(4, 6, F(5, 2)), 8, F(240, 143), F(5, 3))
    require(6 + 2*(F(4, 3) + 4 - 3 - 2*F(1, 6)) == 10)
    require(8 + 2*(4*F(5, 6) - F(5, 2)) == F(29, 3))


def envelope(k, strong=False):
    def f(x):
        if x < 2:
            return 4*k if not x else 2*k+2
        if strong:
            return max(2*x, F(29, 3), 16-2*x)
        return max(2*x, k+2+k%2, {5: 14, 6: 15, 7: 17}[k]-2*x)

    def g(b):
        total = sum(f(x)*comb(b, x)*comb(42-b, k-x) for x in range(k+1))
        return F(total, k*comb(42, k)) + S[k]*F(2*b-42, 42)
    return g


def slopes():
    support(envelope(5), 22, F(28593, 14924), 1+G[5])
    support(envelope(6, True), 21, F(214775, 118326), 1+G[6])
    support(envelope(6), 13, F(590279, 318570), 1+G[6], last=True)
    support(envelope(7), 21, F(31562, 19721), 1+G[7])


def pattern(n, *ks):
    def wt(k):
        return F(1, 2**(k-1))
    rho = 1-sum(wt(k) for k in ks)
    B = sum(wt(k)*S[k] for k in ks)
    A = rho-B
    H = sum(wt(k)*(n-k) for k in ks)
    T = n*sum(wt(k)*G[k] for k in ks) + 2*A-1-H
    return rho, A, B, H, T


def join():
    require(F(39*42, 512)-1 <= F(9, 4))
    for n in (43, 95):
        six, both, five = pattern(n, 6), pattern(n, 6, 7), pattern(n, 5)
        for rho, A, B, H, T in (six, both, five):
            require(0 < T <= A and T >= F(1, 256), n, H, T)
            require(T - F(1, 256) + 3*A/95 - B >= 0, n, H, T)
        r, A, _, h, t = six
        require(h-t <= F(2871, 1280) < F(9, 4))
        require(both[3]-h <= 2*r and t+A-F(1, 256)-(both[3]-h) >= F(7, 64))
        require(five[3]-five[4]-both[3] <= F(563, 640) < both[0])
        require(five[3]+five[0] - F(39*n, 512)+1 >= F(167, 512))
        if n == 95:
            require((t, both[4], five[4]) == (F(689, 1280), F(9, 1280), F(377, 640)))
    require(pattern(96, 6, 7)[4] < 0)
    rho, _, _, H, T = pattern(80, 5)
    M = 80*2**79
    q = 22486020244832102649534873
    h = 79 - F(160*q, M)
    rate = (H-h)/(2*rho)
    require(H == F(75, 16) and T == F(107, 160) and H-T <= h <= H)
    cost = (79-H)*2**78 + rho*2**79*rate
    require(cost == q and (rho*2**79*rate).denominator == 1)
    print('n=80, exact crossing count', rho*2**79*rate, 'risk', F(M-q, 2*M))


def obstruction():
    # Theorem 8, finite example. No cube or tree is constructed here.
    n, t, k, p = 10**6, 1000, 10000, F(47, 100)
    tau = F(t, n)
    require((n-t) % 2 == 0 and ((n+t)//2) == 500500)
    require((n*p).denominator == 1 and (1-tau)**k < F(1, 20000))
    loss = tau + F(1, n) + F(1, n-t-1) + F(4, k) + F(2, 20000)
    require((1-2*p)**2/(2-2*p) - loss > F(9, 5000))


if __name__ == '__main__':
    large()
    links()
    slopes()
    join()
    obstruction()
    print('All scalar checks passed. No certificate tables or optimiser used.')
