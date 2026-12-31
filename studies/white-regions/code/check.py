"""Recompute the scalar inequalities of study 08 using exact rationals."""
from fractions import Fraction as F
from math import comb

SLOPE = {5: F(3, 4), 6: F(3, 5), 7: F(1, 2), 8: F(1, 2)}
GAIN = {5: F('1.0008'), 6: F('.841'), 7: F('.720'), 8: F('.463')}


def convex_min(f, last):
    """First nonnegative forward difference of a convex sequence."""
    lo, hi = 0, last
    while lo < hi:
        mid = (lo + hi) // 2
        if f(mid + 1) < f(mid):
            lo = mid + 1
        else:
            hi = mid
    assert (not lo or f(lo-1) >= f(lo)) and (lo == last or f(lo+1) >= f(lo))
    return f(lo)


def degree_gain(k):
    d = 2
    while 2**d < k+d-1:
        d += 1
    return (d + F(k+d, 2**(d-1))) / k


def check_degree():
    a, b, c, d, e = map(degree_gain, range(3, 8))
    assert a/4 == F(3, 8) and a/4 + b/8 >= F(1, 2)
    assert c == 1
    assert (b-1)/8 - (1-d)/32 - (1-e)/64 - F(1, 64) == F(1, 3584)
    assert F(1+5*F(1, 2), 16) < F(1, 4)
    print("Theorem 1   dyadic rounding slack 1/3584")


def improved(k, x, J):
    m = k+1-x
    c = F(4, 3) if m == 2 else min(F(3*x, 4), F(5, 2)) if m == 3 else F(3)
    def u(a):
        return F(comb(J-a, x), comb(J, x))
    def w(a):
        return F(a*comb(J-a, x-1), comb(J, x))
    A = convex_min(lambda a: u(a)+c*a/J, J)
    Z = convex_min(lambda a: k*u(a)+w(a)+c*a/J, J)
    theta = Z-A
    assert theta > 0 and A > 0
    if (k, x, J) == (5, 3, 25):
        assert (A, theta) == (F(1079, 1150), F(2117, 2300))
    delta = F(0)
    if m > 2:
        j = (2*theta)//A
        for t in (j, j+1):
            t = max(1, min(m-2, t))
            delta = max(delta, (A*t-theta)/t**2)
    return 2*x + 2*(theta + m*A - c - (m-2)*delta)


def baseline(k, x):
    if x < 2:
        return 4*k if not x else 2*k+2
    return max(2*x, k+2+k % 2, 2*k+6-3*x)


def support(k, l, f):
    assert all(v + w >= 2*u for v, u, w in zip(f, f[1:], f[2:]))
    def B(b):
        total = sum(v*comb(b, x)*comb(l-b, k-x) for x, v in enumerate(f))
        return F(total, k*comb(l, k)) + SLOPE[k]*F(2*b-l, l)
    return B


def check_lines():
    for k in (5, 6, 7, 8):
        base = [baseline(k, x) for x in range(k+1)]
        if k == 8:
            f = [32] + [max(2*x, 10, F(62-8*x, 3)) for x in range(1, 9)]
            assert all(a <= b for a, b in zip(f, base))
        else:
            J = 25 if k == 5 else 21
            c = {5: 14, 6: 15, 7: 17}[k]
            weak = base[:2] + [max(2*x, k+2+k % 2, c-2*x) for x in range(2, k+1)]
            assert all(a <= b for a, b in zip(weak, base))
            if k == 5:
                B = support(5, 26, weak)
                assert B(12) >= B(13) == F(2189, 1150) <= B(14)
            B = support(k, 66, weak)
            assert B(J-2) > B(J-1) > 1+GAIN[k]
            f = base.copy()
            for x in range(3, k):
                f[x] = max(f[x], improved(k, x, J))
            f[2] = min(f[2], F(f[1]+f[3], 2))
        B = support(k, 66, f)
        b = 32 if k == 5 else 33
        assert B(b-1) >= B(b) <= B(b+1) and B(b) > 1+GAIN[k]
        print(f"Lemma 5     K={k}    B({b})={B(b)}    required > {1+GAIN[k]}")


def interval(n, types, gain):
    y = [F(1, 2**(k-1)) for k in types]
    rho = 1-sum(y)
    B = sum(a*SLOPE[k] for a, k in zip(y, types))
    A = rho-B
    H = sum(a*(n-k) for a, k in zip(y, types))
    T = n*sum(a*gain[k] for a, k in zip(y, types)) + 2*A-1-H
    eta = F(1, 512)
    assert T >= B+eta and A > 0
    return H-min(A, T), H+min(2*rho, T+A-eta)


def check_overlap():
    assert F(26, 8)-1 == F(9, 4)
    left, first = interval(41, [5], {5: F('.9')})
    last, right = interval(41, [5, 5], {5: F('.9')})
    assert left <= F(9, 4) and last == F(153, 40) <= first == F(10179, 2560)
    assert right >= F(41, 8)-1
    g = {5: F('.915'), 6: F('.815'), 7: F('.600')}
    def loss(k, n, gain):
        return F(64, 2**(k-1))*((1-gain[k])*n+2+2*SLOPE[k]-k)
    E = [loss(k, 65, g) for k in (5, 6, 7)]
    assert max(2*E[0], sum(E)) == F('56.55') <= 64-6-F(1, 8)
    assert 192-2*sum(E)-14-F(1, 8) >= 64
    # Analytic upper bounds on losses, independent of dimension in each range.
    a, b, c, d = (loss(k, 119, GAIN) for k in range(5, 9))
    assert loss(5, 66, GAIN) <= -6 and max(b+c, b+d) <= F('61.7')
    assert F('61.7')+F('1.7')+F(1, 8) < 64
    assert c+F('1.5')+F(1, 8)+b < 65 and 65+1+119-5 <= 192
    assert 2*F('61.7')+F('4.7')+F(1, 8) < 130 and 131+F(119-6, 2) <= 192
    assert b+c+F('4.7')+F(1, 8)+7 == F('73.387') < 74
    assert 8+c-6 < 39
    assert sum(loss(k, 114, GAIN) for k in (6, 7))-6+F('11.7')+F(1, 8)+14 == F('78.397') < 79
    assert interval(119, [5], GAIN)[1] > F(39*119, 512)-1
    assert 1-GAIN[5]/16 == 2*(F(15, 32)-F(1, 40000))
    assert F(35, 32)+F(66, 20000) < F(15, 16)*(66-11)
    assert interval(120, [6, 8], GAIN)[1] > interval(120, [6, 7], GAIN)[0]
    h1 = interval(120, [6, 7], GAIN)[1]
    h2 = interval(120, [5], GAIN)[0]
    assert (119-h2)/240 == F(7213, 15360) < (119-h1)/240 == F(1442797, 3072000)
    print("Theorem 2   endpoint comparisons passed, first combined gap in n=120")


if __name__ == '__main__':
    check_degree()
    check_lines()
    check_overlap()
    cap = F(3, 4)+F(1, 768)+F(1, 24)+4*F(7, 8)**24+F(1, 32)
    assert cap < 1
    print("Theorem 3   upper bound on (4C-1)/y", cap)
    # Theorem 7 and Corollary 8. Exact upper bound for two neighbours.
    assert F(33, 64)**2+F(1, 32) < F(3, 10)
    print("Corollary 8 two-neighbour upper bound", F(33, 64)**2 + F(1, 32))
    q = 37454594446814540087197521292106693345
    M = 120*2**119
    assert 112*2**118 < q < 113*2**118
    z = F(M-q, 2*M)
    U = (F(comb(115, 55), comb(120, 55)) + F(55*5*7, 120*119))/2
    assert U == F(124361, 1396176) and z+(z-U)/131 > F('.266530')
    prev = (M*7213)//15360
    assert z < F(M-prev,2*M) < F('.26520183')
    print("Theorem 7   n=120 parity mask above 26.6530%, padding below 26.520183%")
