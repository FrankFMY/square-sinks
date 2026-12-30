"""Reproducible tests of the sparse construction and a hand-checkable example."""
import random
from fractions import Fraction as F
from math import comb
from optimal import sparse
from shapes import adjacency
from formula import game,risk,moments,evaluate
from columns import mask_for,columns


def q6():
    names,rows=game(6,4,4)
    cols=columns(6,4,names)
    assert len(names)==7 and len(cols)==12 and len(rows)==227
    keys=[('0|2.2',(1,1)),('|4',(2,1))]
    a,b=[next(row for row,(s,v) in rows.items() if s.name==name and v==vec) for name,vec in keys]
    star=mask_for(6,[(0,i) for i in range(4)])
    square=mask_for(6,[(0,0),(0,1),(1,1),(2,0)])
    for sig in cols:
        data=dict(zip(names,sig))
        assert (5*evaluate(a,data)+evaluate(b,data))/6>=F(11,864)
    for mask,expected in [(star,[F(37,2880),F(7,576)]),(square,[F(1,80),F(1,72)])]:
        data=moments(6,mask,names)
        assert [evaluate(x,data) for x in (a,b)]==expected
    assert risk(6,4,4,[(F(2,3),star),(F(1,3),square)])==F(11,864)


def local_check(n,m,k,tree,leaves):
    # Normalise errors by delta * rho. Re-evaluate the exact hypergeometric
    # probabilities for a centre and for every neighbouring positive vertex.
    L=k//m
    heavy=[x>L for x in leaves]
    near=[sum(heavy[y] for y in a) for a in tree]
    protect=[h or s+d>L for h,s,d in zip(heavy,leaves,near)]
    rho=F(m,k+m)
    assert 2*rho<=1
    risk=[F(0)]*len(tree)
    for v,s in enumerate(leaves):
        if not heavy[v]:
            risk[v]+=s
            continue
        bad=sum(protect[u] for u in tree[v])
        assert bad<=(k-L-1)//L
        h=max(n-k,bad)
        assert n-h>=s
        success=F(comb(n-h-1,m-1),2*comb(n-1,m-1))
        prob=rho/success
        assert prob<=1
        central=F(comb(n-h,m),comb(n,m))
        risk[v]+=central*prob*F(n,2*m)/rho
        for u in tree[v]:
            if not protect[u]:
                risk[u]+=success*prob/rho
    assert max(risk)<=F(k,m)


def main():
    q6()
    rng=random.Random(30122026)
    count=0
    for _ in range(12000):
        n=rng.randrange(7,181)
        m=rng.randrange(2,16)
        k=rng.choice([n-2,n-2,rng.randint(m,n-2) if n-2>=m else n-2])
        if not sparse(n,k,m):
            continue
        p=rng.randint(1,n-1)
        parent=[rng.randrange(i) for i in range(1,p)]
        adj=adjacency(parent)
        v=[int(len(a)<=1) for a in adj]
        cap=min(k,n+1-p)
        if sum(v)>cap:
            continue
        for j in range(rng.randint(0,cap-sum(v))):
            v[rng.randrange(p)]+=1
        local_check(n,m,k,adj,v)
        count+=1
    print('Q6 example and sparse random tree checks passed.',count)


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Assertions must be enabled')
    main()
