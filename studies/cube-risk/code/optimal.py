"""Exact shortcuts and rigorous bounds for decomposability on an n-cube."""
import argparse
import csv
from fractions import Fraction as F
from math import comb, isqrt
from pathlib import Path
from functools import cache
from solve import solve

DATA=Path(__file__).resolve().parents[1]/'data'


def cube_size(n):
    if n<0:
        raise ValueError('Require a nonnegative dimension')
    return n*(1<<n)//2


def induced(v):
    """Edges in the initial interval of v binary vertices."""
    total=0
    while v:
        t=v.bit_length()-1
        tail=v-(1<<t)
        total+=t*(1<<t)//2+tail
        v=tail
    return total


def prefix_size(n,m):
    """Find the smallest prefix inducing at least m edges in n bit steps."""
    if m <= 0:
        return 0
    v = count = ones = 0
    for bit in reversed(range(n)):
        # The next aligned block adds its internal edges and one copy
        # of its size for every set bit in the already accepted prefix.
        size = 1 << bit
        extra = (bit*size)//2 + ones*size
        if count + extra < m:
            v += size
            count += extra
            ones += 1
    return v+1


def generic_bounds(n,q):
    M=cube_size(n)
    if not 0<=q<=M:
        raise ValueError('Budget must belong to [0,M]')
    m=M-q
    if n<3 or not m:
        return F(0),F(0)
    k=n-2
    delta=F(m,M)
    lower=delta*F(k,k+min(k,m))
    if 2<=m<=k:
        p=F(comb(k,m),(1<<n)*comb(n,m))
        lower=max(lower,(k*delta-p)/(k+m-1))
    v=prefix_size(n,m)
    upper=delta*F(n*v,n*v+2*m)
    if 2*q<=M:
        # A smaller exact batch can be padded, ignoring the extra observations.
        prefix=last_proved(n,q,M)
        upper=min(upper,F(M-prefix,2*M))
    return lower,upper


def additive_bound(n):
    if n<3:
        raise ValueError('The approximation is for n >= 3')
    N=1<<n
    return F((2*N)//3+n-2,4*n*N)


def uniform_cut(n):
    """Largest q in the initial uniform-optimal range."""
    M=cube_size(n)
    k=n-2
    lo,hi=0,M-1
    target=comb(M-1,k-1)
    while lo<hi:
        q=(lo+hi+1)//2
        if 2*comb(M-q-1,k-1)>=target:
            lo=q
        else:
            hi=q-1
    return lo


def face_cut(n):
    return n*cube_size(n)//(4*(n-1))


def quarter_band(n,q):
    # O is a face of codimension two. All internal O edges are measured.
    N=1<<n
    M=cube_size(n)
    internal=(n-2)*N//8
    cross=N//2
    if not cross//2<=q<=internal+cross:
        return False
    rate=max(F(1,2),F(q-internal,cross))
    return F(1,4)+min(rate,1-rate)/2>=F(M-q,2*M)


def sparse(n,k,m):
    """Sufficient condition for risk delta*k/(k+m), valid also for other k."""
    if m==1:
        return True
    if not 2<=m<=k:
        return False
    L=k//m
    h=max(n-k,(k-L-1)//L)
    return (k+m)*comb(n-h-1,m-1)>=2*m*comb(n-1,m-1)


@cache
def known():
    rows={}
    with (DATA/'q5.csv').open() as src:
        for x in csv.DictReader(src):
            rows[5,int(x['q'])]=F(x['minimax'])
    with (DATA/'games.csv').open() as src:
        for x in csv.DictReader(src):
            a=int(x['n']),int(x['q'])
            if a in rows:
                assert rows[a]==F(x['risk'])
            rows[a]=F(x['risk'])
    return rows


@cache
def first_half_bands(n, analytic_only=False):
    """Closed density intervals certified by studies 05, 07, 08 and 09."""
    if n < 3:
        raise ValueError('Require dimension at least 3')
    if n <= 126 or (not analytic_only and (n<=277 or (n%2 and n<=341))):
        return ((F(0), F(1,2)),)
    end = F(7,16) if analytic_only else F(15,32)
    spans = [(F(0),end), (F(4*n-13,8*n),F(1,2))]
    if n>=25600:
        m = isqrt(2*n//3+400)-20
        spans.append((F(1,2)-F(m+2,8*n),F(1,2)))
    if not analytic_only:
        # Study 09, finite support at N=220 and the parity interpolation.
        lines = [(10847,733),(9767,667),(8981,622),(8177,509),(7463,395),(6903,276)]
        e = F(1,512)
        for mask in range(1,33):
            rho = 1-F(mask,512)
            H = G = B = F(0)
            for k,(g,b) in enumerate(lines,5):
                if mask & (1<<(10-k)):
                    y = F(1,2**(k-1))
                    H += (n-k)*y
                    G += F(g,10000)*y
                    B += F(b,1000)*y
            A = rho-B
            T = n*G+2*A-1-H
            if n%2:
                if T+A<e:
                    continue
                left = min(A,(T+A)/2)
                right = min(2*rho,(T+A-e)/(1-F(3,n)))
            else:
                left = min(A,T) if T>=0 else n*T/3
                if -left>rho:
                    continue
                right = rho+min(rho,max(0,T+3*rho/n-e))
            spans.append(((n-1-H-right)/(2*n),(n-1-H+left)/(2*n)))
    slope = {5:F(3,4), 6:F(3,5), 7:F(1,2), 8:F(1,2), 11:F(0)}
    gain = {5:F('1.010'), 6:F('.858'), 7:F('.741'), 8:F('.463'), 11:F(3,11)}
    # Study 09, Lemma 7. The second group adds a type-5 prefix.
    for extra in ((), (5,)):
        for group in ((7,), (6,), (6,8), (6,7), (6,7,11)+(11,)*len(extra), (5,)):
            types = group+extra
            rho = 1-sum(F(1, 2**(k-1)) for k in types)
            B = sum(slope[k]/2**(k-1) for k in types)
            A = rho-B
            H = sum(F(n-k,2**(k-1)) for k in types)
            T = n*sum(gain[k]/2**(k-1) for k in types) + 2*A-1-H
            eta = F(1,512)
            if T < eta or T+3*A/n < B+eta:
                continue
            left = H-min(A,T)
            width = min(2*rho,T+A+3*A/n-eta)
            if types == (5,):
                width = max(width,T)  # p. 14, arbitrary ordinary omissions
            spans.append(((n-1-H-width)/(2*n),(n-1-left)/(2*n)))
    merged = []
    for a,b in sorted(spans):
        if merged and a <= merged[-1][1]:
            merged[-1] = merged[-1][0],max(b,merged[-1][1])
        else:
            merged.append((a,b))
    return tuple(merged)


def prefix_end(n):
    return first_half_bands(n)[0][1]


def upper_band(n):
    return first_half_bands(n)[-1][0]


def last_proved(n,q,M):
    """Largest certified integer budget not exceeding q on the first half."""
    return max(min(q,b*M//1) for a,b in first_half_bands(n)
               if a*M <= min(q,b*M//1))


def fast(n,q):
    """Return exact value when supported, otherwise (None, explanation)."""
    M=cube_size(n)
    if not 0<=q<=M:
        raise ValueError('Budget must belong to [0,M]')
    if n<3:
        return F(0),'all inputs decompose'
    m=M-q
    k=n-2
    d=F(m,M)
    if m==0 or k==1:
        return d/2,'complete or single boundary'
    if (n-1)*(1<<n)//4<=q<=M//2:
        return d/2,'facet and cut'
    if quarter_band(n,q):
        return d/2,'codimension-two face'
    if q<(1<<n)//4:
        return d/2,'codimension-three face'
    if 2*q<=M:
        if 8*n*q >= (4*n-13)*M:
            return d/2,'weighted branch theorem'
        if 16*q <= 7*M:
            return d/2,'white regions'
        if any(a*M <= q <= b*M for a,b in first_half_bands(n, True)):
            return d/2,'bounded projections and parity'
        if any(a*M <= q <= b*M for a,b in first_half_bands(n)):
            return d/2,'coupled positive cuts and finite certificates'
        # No first-half shortcut applies. Skip the sparse-omission tests.
        return None,'general finite game required'
    if n<=6 and m>=k and 2*comb(m-1,k-1)>=comb(M-1,k-1):
        return d/2,'uniform sampling'
    if n>=m*m+2 and m>=3:
        return d*F(k,k+m),'sparse omitted star'
    if sparse(n,k,m):
        return d*F(k,k+m),'sparse omitted star'
    if m==4 and n>=9:
        return generic_bounds(n,q)[0],'four-omission certificate'
    if m in (2,3) and m<=k:
        return generic_bounds(n,q)[0],'two or three omissions'
    if n==4 and m>=6:
        return d/2,'four-dimensional construction'
    if (n,q) in known():
        return known()[n,q],'verified finite certificate'
    return None,'general finite game required'


def exact(n,q):
    """Full formula for all n,q. Generic enumeration is extremely expensive."""
    val,method=fast(n,q)
    if val is not None:
        return val
    m=cube_size(n)-q
    return F(solve(n,n-2,m,brute=(m>n))['risk'])


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('n',type=int)
    parser.add_argument('q',type=int,help='number of measured edges')
    parser.add_argument('--enumerate',action='store_true',
                       help='If needed, run the exact game. May require astronomical resources.')
    args=parser.parse_args()
    n,q=args.n,args.q
    val,method=fast(n,q)
    M=cube_size(n)
    print(f'n={n}, q={q}, m={M-q}, M={M}')
    if val is None and args.enumerate:
        val=exact(n,q)
        method='finite game'
    if val is None:
        a,b=generic_bounds(n,q)
        print(f'Certified interval [{a}, {b}] ({float(a):.9%} to {float(b):.9%})')
        print('No exact value computed. The full game may be impractical.')
    else:
        print(f'Exact risk {val} ({float(val):.9%}) from {method}')


if __name__=='__main__':
    main()
