"""Generate exact moment columns from small connected omission sets."""
from collections import defaultdict
from functools import cache
from itertools import combinations
from fractions import Fraction as F
from math import perm
from shapes import trees
from formula import WALK,moments,bits


def partitions(size,limit):
    """Restricted growth strings, one per axis partition."""
    v=[]
    def visit(used):
        if len(v)==size:
            yield tuple(v)
            return
        for i in range(min(limit,used+1)):
            v.append(i)
            yield from visit(max(used,i+1))
            v.pop()
    yield from visit(0)


def connected(n,m):
    """Represent every connected m-edge subgraph, allowing isomorphic repeats."""
    for p in range(1,m+1):
        for parent in trees(p+1):
            for axes in partitions(p,n):
                pos=[0]
                edges=[]
                for u,i in zip(parent,axes):
                    v=pos[u]^(1<<i)
                    if v in pos:
                        break
                    pos.append(v)
                    edges.append((min(pos[u],v),i))
                if len(pos)!=p+1:
                    continue
                if p==m:
                    yield tuple(sorted(edges))
                else:
                    other=[]
                    for x,y in combinations(pos,2):
                        v=x^y
                        if v.bit_count()==1:
                            item=(min(x,y),v.bit_length()-1)
                            if item not in edges:
                                other.append(item)
                    for add in combinations(other,m-p):
                        yield tuple(sorted(edges+list(add)))


def mask_for(n,edges):
    mask=[0]*(1<<n)
    for u,i in edges:
        b=1<<i
        assert not u&b and not mask[u]&b and 0<=u<u+b<len(mask)
        mask[u]|=b
        mask[u+b]|=b
    return mask


def pack(n,items):
    """Disjoint aligned subcubes, largest first. Return None if the bound fails."""
    offset=0
    edges=[]
    for h,block in sorted(items,reverse=True):
        if offset+(1<<h)>1<<n:
            return None
        assert offset%(1<<h)==0
        edges.extend((x+offset,i) for x,i in block)
        offset+=1<<h
    return tuple(sorted(edges))


def add(a,b):
    return tuple(x+y for x,y in zip(a,b))


def columns(n,m,names):
    """All signatures for m <= n. Outer relaxation for larger m.
    Each returned column has an explicit packing or a None marker.
    """
    zero=(F(0),)*len(names)
    dp=[{zero:(0,())}]+[{} for _ in range(m)]
    # For equal signatures keep the smallest total volume construction.
    for j in range(1,m+1):
        singles={}
        for edges in set(connected(n,j)):
            h=max(i for _,i in edges)+1
            sig=moments(n,mask_for(n,edges),names)
            key=tuple(sig[k] for k in names)
            if key not in singles or (h,edges)<singles[key]:
                singles[key]=(h,edges)
        for t in range(j,m+1):
            for a,(h,edges) in singles.items():
                for b,(v,blocks) in dp[t-j].items():
                    s=add(a,b)
                    pair=(v+(1<<h),blocks+((h,edges),))
                    if s not in dp[t] or pair<dp[t][s]:
                        dp[t][s]=pair
    result={}
    for s,(v,blocks) in dp[m].items():
        edges=pack(n,blocks)
        if m<=n:
            assert edges is not None
        result[s]=edges
    return dict(sorted(result.items()))


def all_columns(n,m,names):
    """Reference generator for arbitrary budgets. Potentially exponential."""
    edges=[(u,i) for u in range(1<<n) for i in range(n) if not (u>>i)&1]
    result={}
    for pattern in combinations(edges,m):
        sig=moments(n,mask_for(n,pattern),names)
        result[tuple(sig[key] for key in names)]=pattern
    return dict(sorted(result.items()))
