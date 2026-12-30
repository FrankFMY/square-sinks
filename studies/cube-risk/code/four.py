"""Four omitted edges. Check the star rule on all active components for n=9..15."""
from fractions import Fraction as F
from itertools import combinations
from math import comb
from shapes import adjacency, trees, compositions, tree_key
from optimal import generic_bounds, cube_size, fast, sparse

if not __debug__:
    raise RuntimeError('Assertions must be enabled')


def patterns(n,k):
    # All unlabelled positive components with at least one leaf per site.
    for p in range(1,(n+1)//2+1):
        cap=min(n-p+1,k)
        if cap<p:
            break
        seen=set()
        for parent in trees(p):
            a=adjacency(parent)
            for total in range(p,cap+1):
                for z in compositions(total-p,p):
                    s=tuple(v+1 for v in z)
                    key=tree_key(a,[str(x) for x in s])
                    if key not in seen:
                        seen.add(key)
                        yield a,s


def options(n,s,a):
    den=2*comb(n-1,3)
    for i,l in enumerate(s):
        for j in range(min(l,4),1,-1):
            for h in range(min(4-j,len(a[i]))+1):
                w=F(comb(l,j)*comb(n-l-len(a[i]),4-j-h),den)
                if w:
                    for sub in combinations(a[i],h):
                        yield i,j,sub,w


# Exact allocations in units of delta. H lists adjacent active sites.
SPECIAL={
    (9,(3,4)):{
        (0,3,()):F(5,112), (0,2,()):F(15,56),
        (1,4,()):F(1,112), (1,3,()):F(1,7),
        (1,3,(0,)):F(9,280), (1,2,()):F(313,1120)},
    (9,(2,2,3)):{
        (2,3,()):F(5,112), (2,3,(0,)):F(1,160), (2,2,()):F(25,112)},
    (10,(3,5)):{
        (0,3,()):F(1,28), (0,2,()):F(79,462),
        (1,4,()):F(5,168), (1,3,()):F(5,21), (1,2,()):F(551,1848)}
}


def verify(n,a,s,V):
    rho=1-V
    rest=[v*rho for v in s]
    costs=[F(0) for _ in s]
    exact=SPECIAL.get((n,s))
    if exact is not None and len(s)==3:
        assert a==[[1,2],[0],[0]]
    used=set()
    for i,j,H,limit in options(n,s,a):
        key=i,j,H
        x=min(limit,rest[i]/j) if exact is None else exact.get(key,F(0))
        assert F(0)<=x<=limit
        if x:
            used.add(key)
        rest[i]-=j*x
        costs[i]+=x
        for u in H:
            costs[u]+=x
    if exact is not None:
        assert used==set(exact)
    for i,l in enumerate(s):
        # The remaining mass is supplied equally by the l leaf centres.
        assert 0<=rest[i]<=F(l,2)
        assert costs[i]+rest[i]<=V,(n,a,s,i,rest[i],costs[i])
    return int(exact is not None)


def main():
    total=count=0
    for n in range(9,16):
        M=cube_size(n)
        V=generic_bounds(n,M-4)[0]*M/4
        assert F(1,2)<=V<1
        assert fast(n,M-4)[0]==4*V/M
        tests=[verify(n,a,s,V) for a,s in patterns(n,n-2)]
        total+=len(tests)
        count+=sum(tests)
        print(n,V,len(tests),sum(tests))
    assert count==len(SPECIAL) and total==4357
    assert all(sparse(n,n-2,4) for n in (16,17))
    print('All four-omission checks passed.',total)


if __name__=='__main__':
    main()
