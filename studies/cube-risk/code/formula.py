"""Finite cube-risk formula. Exact nonnegative integer counts and rational rows."""
from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import combinations
from math import gcd,prod,comb,perm
from shapes import adjacency,shapes,tree_key


def bits(z):
    while z:
        b=z&-z
        yield b.bit_length()-1
        z^=b


def subsets(z):
    t=z
    while True:
        yield t
        if not t:
            break
        t=(t-1)&z


@cache
def canonical(adj):
    """An isomorphism key plus one rooted traversal of an uncoloured tree."""
    return tree_key(adj,'A'*len(adj))


WALK={}


def basis_name(adj,vertices):
    order=list(bits(vertices))
    index={v:i for i,v in enumerate(order)}
    induced=tuple(tuple(index[w] for w in adj[u] if vertices>>w&1) for u in order)
    name=canonical(induced)
    if name not in WALK:
        root=max(range(len(induced)),key=lambda i:len(induced[i]))
        queue=[root]
        parent=[]
        for i,v in enumerate(queue):
            for w in sorted(induced[v],key=lambda w:-len(induced[w])):
                if w not in queue:
                    parent.append(i)
                    queue.append(w)
        WALK[name]=tuple(parent)
    return name


@cache
def cells(s,m):
    """Group mixed components by their counts of vertex orbits.
    Each component probability is a signed sum of connected tree moments.
    Only m omitted edges can contribute.
    """
    adj=adjacency(s.parents)
    classes=s.classes()
    size=1+max(classes)
    counts=tuple(classes.count(i) for i in range(size))
    plus=(1<<s.p)-1
    allv=(1<<len(adj))-1
    nb=[sum(1<<j for j in a) for a in adj]
    grouped={}
    for subset in range(1,allv+1):
        if not subset&plus or not subset&~plus or subset.bit_count()>m+1:
            continue
        vset=tuple(bits(subset))
        if sum((nb[v]&subset).bit_count() for v in vset)!=2*(len(vset)-1):
            continue
        cut=0
        z=[0]*size
        for v in vset:
            cut|=nb[v]&~subset
            z[classes[v]]+=1 if v<s.p else -1
        row=grouped.setdefault(tuple(z),Counter())
        for add in subsets(cut):
            if (subset|add).bit_count()<=m+1:
                key=basis_name(adj,subset|add)
                row[key]+=(-1)**add.bit_count()
    return counts,{z:{k:v for k,v in c.items() if v} for z,c in grouped.items()}


def primitive(v):
    scale=gcd(*v)
    if not scale:
        return None
    if next(x for x in v if x)<0:
        scale=-scale
    return tuple(x//scale for x in v)


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def moments(n,mask,names):
    """Embedding counts. Each axis is used at most once in the whole tree."""
    N=1<<n
    assert len(mask)==N and all(0<=x<N for x in mask)
    for u,x in enumerate(mask):
        for i in bits(x):
            assert mask[u^(1<<i)]>>i&1
    nonzero=[v for v,x in enumerate(mask) if x]
    answer={}
    for key in names:
        parents=WALK[key]
        e=len(parents)
        positions=[0]*(e+1)
        def walk(i,used):
            if i==e:
                return 1
            u=positions[parents[i]]
            edges=mask[u]&~used
            if i==e-1:
                return edges.bit_count()
            count=0
            while edges:
                b=edges&-edges
                positions[i+1]=u^b
                count+=walk(i+1,used|b)
                edges^=b
            return count
        count=0
        for v in nonzero:
            positions[0]=v
            count+=walk(0,0)
        answer[key]=F(count,N*perm(n,e))
    return answer


def positive_nulls(forms,d):
    """Primitive positive rays on a fixed support.
    Intersect equality hyperplanes by fraction-free elimination. Skip a
    subspace if some coordinate is forced zero or a form is one-sided.
    """
    if d==1:
        yield (1,)
        return
    # Echelon projection on the first d-1 coordinates. Each strictly positive
    # null vector of rank d-1 admits pivots in exactly this order.
    def rec(rows,j,pivots):
        if j==d-1:
            v=[1]
            for a in reversed(pivots):
                v=[-dot(a[1:],v)]+[a[0]*x for x in v]
                if v[0]<=0:
                    return
            yield primitive(v)
            return
        if len(rows)<d-1-j:
            return
        # A first pivot must occur. Subsequent choices only need the
        # remaining pivot rows and the rows with a zero leading entry.
        pivot=[a for a in rows if a[0]]
        nz={a[1:] for a in rows if not a[0]}
        for i,a in enumerate(pivot):
            bounds=set(nz)
            for b in pivot[i+1:]:
                tail=tuple(a[0]*y-b[0]*x for x,y in zip(a[1:],b[1:]))
                if min(tail)<0<max(tail):
                    bounds.add(primitive(tail))
            yield from rec(sorted(bounds),j+1,pivots+[a])
    yield from rec(sorted(forms),0,[])


def rays(counts,coeff):
    """All nontrivial vertices of the prior arrangement, with repetitions removed."""
    g=len(counts)
    # Zero coordinates define the boundary faces of the prior simplex.
    for r in range(2,g+1):
        for support in combinations(range(g),r):
            forms=set()
            for h in coeff:
                f=tuple(h[i] for i in support)
                if min(f)<0<max(f):
                    forms.add(primitive(f))
            for vals in sorted(set(positive_nulls(forms,r))):
                v=[0]*g
                for i,x in zip(support,vals):
                    v[i]=x
                yield tuple(v)


def form_for(cells_data,weights):
    counts,table=cells_data
    z=dot(counts,weights)
    out=Counter()
    for h,c in table.items():
        a=sum(max(0,x)*y for x,y in zip(h,weights))
        value=min(a,a-dot(h,weights))
        for key,mult in c.items():
            out[key]+=value*mult
    return tuple(sorted((k,F(v,z)) for k,v in out.items() if v))


@cache
def game(n,k,m):
    """The row dictionary maps a linear form to one tree/prior witness."""
    names=set()
    rows={}
    for s in shapes(n,k):
        group=cells(s,min(m,n))
        counts,c=group
        names.update(key for vec in c.values() for key in vec)
        for weights in rays(counts,c):
            f=form_for(group,weights)
            if f:
                rows.setdefault(f,(s,weights))
    return tuple(sorted(names,key=lambda k:(len(WALK[k]),k))),rows


def evaluate(row,signature):
    return sum(c*signature[key] for key,c in row)


def risk(n,k,m,design):
    names,rows=game(n,k,min(m,n))
    mean=Counter()
    for prob,mask in design:
        for key,value in moments(n,mask,names).items():
            mean[key]+=prob*value
    return max((evaluate(row,mean) for row in rows),default=F(0))
