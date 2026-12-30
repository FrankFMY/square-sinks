"""Generate reduced trees up to isomorphism and construct their cube witnesses."""
from dataclasses import dataclass
from functools import cache
from itertools import product
from collections import Counter


def tree_key(adj, colors, root=None):
    """AHU parenthesis representation. Colors distinguish negative leaves."""
    def subtree(u, parent):
        return colors[u]+'('+''.join(sorted(subtree(v,u) for v in adj[u] if v!=parent))+')'
    if root is not None:
        return subtree(root,-1)
    return min(subtree(u,-1) for u in range(len(adj)))


def adjacency(parents):
    out=[[] for _ in range(len(parents)+1)]
    for v,u in enumerate(parents,1):
        out[u].append(v)
        out[v].append(u)
    return out


@cache
def trees(p):
    """Unlabelled trees on p sites by adjoining one leaf and deduplicating."""
    if p==1:
        return ((),)
    reps={}
    for t in trees(p-1):
        for u in range(p-1):
            t1=t+(u,)
            reps.setdefault(tree_key(adjacency(t1),'A'*p),t1)
    return tuple(reps.values())


def compositions(total,p):
    if p==1:
        yield (total,)
    else:
        for i in range(total+1):
            for rest in compositions(total-i,p-1):
                yield (i,)+rest


@dataclass(frozen=True)
class Shape:
    inner: tuple
    leaves: tuple

    @property
    def p(self):
        return len(self.leaves)

    @property
    def b(self):
        return sum(self.leaves)

    @property
    def parents(self):
        return self.inner+tuple(i for i,s in enumerate(self.leaves) for _ in range(s))

    @property
    def name(self):
        return '.'.join(map(str,self.inner))+'|'+'.'.join(map(str,self.leaves))

    def classes(self):
        adj=adjacency(self.parents)
        colors='P'*self.p+'N'*self.b
        keys=[tree_key(adj,colors,i) for i in range(len(adj))]
        unique=list(dict.fromkeys(keys))
        return tuple(unique.index(k) for k in keys)


@cache
def shapes(n,k):
    reps={}
    for p in range(1,n+1):
        for inner in trees(p):
            req=tuple(int(len(v)<=1) for v in adjacency(inner))
            for b in range(sum(req),min(k,n+1-p)+1):
                for rest in compositions(b-sum(req),p):
                    s=Shape(inner,tuple(x+y for x,y in zip(req,rest)))
                    key=tree_key(adjacency(s.parents),'P'*p+'N'*b)
                    reps.setdefault(key,s)
    return tuple(reps.values())


def positive_base(d,inner):
    """Target masks for every rerooting on the designated positive vertices."""
    p=1+len(inner)
    # Pad the positive tree at its root to obtain d edges.
    parent=inner+(0,)*(d-len(inner))
    positions=[0]
    below=[0]*d
    for i,u in enumerate(parent):
        positions.append(positions[u]|(1<<i))
        for e in range(i):
            if positions[u]>>e&1:
                below[e]|=1<<i
    base=[sum(1<<e for e in range(d) if not below[e]&x) for x in range(1<<d)]
    values=[]
    for v in range(p):
        a=base[:]
        u=v
        while u:
            bit=1<<(u-1)
            a[positions[u]]^=bit
            u=parent[u-1]
            a[positions[u]]^=bit
        values.append(a)
    return positions[:p],values


def varying(a):
    mask=0
    for t in a:
        mask|=t^a[0]
    return mask


def construct(n,s):
    """Build the whole family in Q_n. Direction bits are target bits."""
    d=n-s.b
    assert d>=2 and len(s.inner)<=d
    pos,orient=positive_base(d,s.inner)
    # With one positive site and a star padding, use a triangular base instead.
    if s.p==1:
        orient[0]=[1 if x&1 else (1<<d)-1 for x in range(1<<d)]
    todo=list(enumerate(s.parents[s.p-1:],s.p))
    todo.sort(key=lambda t:not varying(orient[t[1]]))
    order=list(range(s.p))
    for leaf,parent in todo:
        bit=1<<d
        v=pos[parent]
        mask=varying(orient[parent])
        assert mask
        i=mask&-mask
        upper=[bit | (v ^ (i if (x^v)&i else bit-1)) for x in range(bit)]
        orient=[[a|bit for a in lower]+upper for lower in orient]
        alt=orient[parent][:]
        alt[v]^=bit
        alt[v|bit]^=bit
        orient.append(alt)
        pos.append(v|bit)
        order.append(leaf)
        d+=1
    return [(pos[order.index(i)],orient[order.index(i)]) for i in range(len(order))]
