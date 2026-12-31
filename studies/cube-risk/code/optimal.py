"""Exact shortcuts and rigorous bounds for decomposability on an n-cube."""
import argparse
import csv
from fractions import Fraction as F
from math import comb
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
    left,right=0,1<<n
    while left<right:
        mid=(left+right)//2
        if induced(mid)>=m:
            right=mid
        else:
            left=mid+1
    return left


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
        prefix=min(q,prefix_end(n)*M//1)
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


def prefix_end(n):
    """Guaranteed low-budget endpoint, combining studies 05 and 07."""
    if n <= 95:
        return F(1,2)
    if n <= 140:
        return F(2983*n+1300,6400*n)
    return F(473,1024)


@cache
def upper_band(n):
    """Lower endpoint of the certified band ending at one half."""
    if n <= 95:
        return F(0)
    if n <= 100:
        path=DATA.parents[1]/'link-counts'/'data'/'coverage.csv'
        with path.open() as src:
            return next(F(row['band_start']) for row in csv.DictReader(src) if int(row['n'])==n)
    return F(4*n-13,8*n)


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
        if 8*n*q>=(4*n-13)*M or (n<=95 and 1024*q>=473*M):
            return d/2,'weighted branch theorem'
        if 1024*q<=473*M:
            return d/2,'half-cube certificate'
        if q<=M*prefix_end(n):
            return d/2,'type-5 interval'
        if q>=upper_band(n)*M:
            return d/2,'link-count bound'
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
