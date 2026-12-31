"""Recompute the finite extension from the supplied Hermes draft.

Independent implementation of the sign-cell and common-permutation bounds.
Use leaf deletion codes (Prüfer words) and homogeneous row elimination.
No network, witness data or original extension modules are used.
"""
from functools import cache
from fractions import Fraction as F
from itertools import product
from math import comb, gcd, lcm

# (10^4 gain, 10^3 slope), in order K=5 through 10. From the Hermes draft.
LINES = {
    96: ((10769,734), (9669,671), (8864,628), (8043,536), (7327,398), (6760,276)),
    220: ((10847,733), (9767,667), (8981,622), (8177,509), (7463,395), (6903,276)),
}
CHAIN = (5,8,11,13,16,20,23,25,27,29)


def shapes(m):
    def code(v, prev):
        return tuple(sorted(code(w, v) for w in adj[v] if w != prev))
    found = set()
    for word in product(range(m), repeat=max(m-2,0)):
        adj = [[] for _ in range(m)]
        left = set(range(m))
        for i,v in enumerate(word):
            w = min(left.difference(word[i:]))
            left.remove(w)
            adj[w].append(v)
            adj[v].append(w)
        if m > 1:
            v,w = left
            adj[w].append(v)
            adj[v].append(w)
        tag = min(code(v, -1) for v in range(m))
        if tag not in found:
            found.add(tag)
            yield adj


def signatures(m):
    # Intersect the coordinate and branch planes in sum(s)=1. Work with
    # primitive integer null vectors, normalising only the final points.
    sig = set()
    count = trees = 0
    for adj in shapes(m):
        trees += 1
        def nodes(v,w):
            return {w}.union(*(nodes(w,j) for j in adj[w] if j!=v))
        branch = [[nodes(v,w) | {v} for w in adj[v]] for v in range(m)]
        planes = [{i} for i in range(m)] + sum(branch,[])
        rows = sorted({tuple(int(i in a) for i in range(m))
                       for a in planes if len(a)<m})
        # Successively add equations in row echelon form. Equal intersections
        # can be merged because all rows are available at every rank.
        spaces = {tuple(tuple(int(i==j) for j in range(m)) for i in range(m))}
        for _ in range(m-1):
            smaller = set()
            for basis in spaces:
                for row in rows:
                    proj = [sum(a*b for a,b in zip(row,u)) for u in basis]
                    if not any(proj):
                        continue
                    pivot = max(i for i,t in enumerate(proj) if t)
                    new = []
                    for i,t in enumerate(proj):
                        if i==pivot:
                            continue
                        w = tuple(proj[pivot]*a-t*b for a,b in zip(basis[i],basis[pivot]))
                        scale = gcd(*w) * (1 if next(a for a in w if a)>0 else -1)
                        new.append(tuple(a//scale for a in w))
                    if any(map(sum,new)):
                        smaller.add(tuple(new))
            spaces = smaller
        count += len(spaces)
        for (vec,) in spaces:
            s = [F(a,sum(vec)) for a in vec]
            vals = []
            for v,group in enumerate(branch):
                u = max(F(0),s[v])
                z = sum(max(0,sum(s[j] for j in face)) for face in group)
                vals.append((u,z-len(group)*u))
            sig.add(tuple(sorted(vals)))
    print('Positive edges, shapes, vertices, signatures',m-1,trees,count,len(sig),flush=True)
    return tuple(sig)


@cache
def census(y):
    return signatures(y+1)


@cache
def cost(K,x,b):
    # Store only integer numerators, sharing a denominator across caps.
    y = K-x
    if not x or not y or y>6:
        v = (2*K if x==0 else 0 if y==0 else 2 if x==1
             else max(2*x,K+2+K%2,2*K+6-3*x)-2*K)
        return [v]*b,2
    lists = census(y)
    scale = lcm(*(v.denominator for s in lists for pair in s for v in pair))
    den = scale*comb(b,x)
    zero = [comb(b-i,x) for i in range(b+1)]
    one = [i*comb(b-i,x-1) for i in range(b+1)]

    @cache
    def marginal(pair):
        u,v = pair
        p,q = int(scale*(K*u+v)),int(scale*u)
        vals = [p*j+q*k for j,k in zip(zero,one)]
        drops = [j-k for j,k in zip(vals,vals[1:])]
        assert drops[-1]>=0 and drops==sorted(drops,reverse=True)
        return vals,drops

    best = [None]*b
    for s in lists:
        arrays = [marginal(pair) for pair in s]
        base = sum(vals[0] for vals,d in arrays)
        if x<=2:
            # Merge all lists once. For each cap fill the first b legal
            # entries in the global ordering (prefer shorter prefixes on ties).
            order = sorted(((-d,i) for vals,drops in arrays for i,d in enumerate(drops)),key=lambda t:t)
            for c in range((b+y)//(y+1),b+1):
                rem = b
                val = base
                for neg,i in order:
                    if i<c:
                        val += neg
                        rem -= 1
                        if not rem:
                            break
                assert not rem
                if best[c-1] is None or val<best[c-1]:
                    best[c-1] = val
        else:
            for pair in set(s):
                j = s.index(pair)
                vals = arrays[j][0]
                drops = sorted((d for i,(_,a) in enumerate(arrays) if i!=j for d in a), reverse=True)
                rest = base-vals[0]
                for a in range(b,0,-1):
                    val = rest+vals[a]
                    if best[a-1] is None or val<best[a-1]:
                        best[a-1] = val
                    rest -= drops[b-a]
    if x>=3:
        for i in range(b-2,-1,-1):
            best[i] = min(best[i],best[i+1])
    return [None if v is None else v-y*den for v in best],den


def lower(N,K,b):
    if b==0:
        return F(3)
    y0 = min(K-3,N-b)
    start = (b-1)//(y0+1)
    terms = [0]*(b-start)
    weight = 0
    # Cancel the link binomial before summing over x.
    for x in range(max(0,K-N+b),min(b,K)+1):
        nums,den = cost(K,x,b)
        w = comb(N-b,K-x)*comb(b,x)
        weight += w
        for i,v in enumerate(nums[start:]):
            assert v is not None
            terms[i] += F(v*w,den)
    assert weight==comb(N,K)
    return 1+F(2,K*weight)*min(terms)


def design(n,N,u):
    w,J,G,B = F(u,512),F(0),F(0),F(0)
    for k,(a,b) in enumerate(LINES[N],5):
        if u & (1<<(10-k)):
            y = F(1,2**(k-1))
            J += k*y
            G += F(a,10000)*y
            B += F(b,1000)*y
    R = 1-w
    A = R-B
    H = n*w-J
    T = n*G+2*A-1-H
    return R,A,H,T,G,J


def join(n,N,odd,patterns,upper,verbose=False):
    end = F(9,4)
    e = F(1,512)
    gaps = []
    for u in patterns:
        R,A,H,T,G,J = design(n,N,u)
        assert 2*A>=R*(1+F(6,96))
        if odd:
            assert T+A>=e
            l,r = min(A,(T+A)/2),min(2*R,(T+A-e)/(1-F(3,upper)))
        else:
            assert T>=0 or (n==276 and u==29)
            assert T+3*R/upper>=e
            l = min(A,T) if T>=0 else n*T/3
            r = R+min(R,max(0,T+3*R/upper-e))
            assert -l<=R
        gaps.append(end-(H-l))
        assert gaps[-1]>=0,(n,u,gaps[-1])
        end = H+r
        if verbose:
            print(n,u,H-l,end)
    assert end>=F(n,16)-1
    return min(gaps)


def ranges():
    for u in range(32,39):
        r,a,h,t,g,j = design(96,96,u)
        assert 1-a<=j<1 and g>=F(u+1,512)
        assert r*85>=F(96,512)+j-1
    # Check the original 1710 pattern choices separately.
    for n in range(96,267):
        end = F(9,4)
        for u in CHAIN:
            R,A,H,T,_,_ = design(n,96 if n<220 else 220,u)
            assert T>=R-A+F(1,512) and H-min(A,T)<=end
            end = max(end,H+min(2*R,T+A-F(1,512)))
        assert end>=F(n,16)-1
    print('Original chain passed, 1710 pattern checks')
    for N,end in [(96,219),(220,274)]:
        for odd,upper in [(False,end),(True,219 if N==96 else 341)]:
            for n in (N,upper):
                print('Reference, dimension, odd formula, min join',N,n,odd,join(n,N,odd,range(1,33) if odd else CHAIN+(32,),upper))
    print('Even extension at 276, min join',join(276,220,False,CHAIN[:-1]+(28,29,32),276))


if __name__ == '__main__':
    ranges()
    total = 0
    for y in range(7):
        census(y)
    for N,lines in LINES.items():
        for K,(a,d) in enumerate(lines,5):
            margin,b = min((lower(N,K,b)-F(a,10000)+F(d*(2*b-N),1000*N),b)
                           for b in range(N+1))
            assert margin>0
            print('N =',N,'K =',K,'min slack',margin,'at b =',b,flush=True)
            total += N+1
        cost.cache_clear()
    assert total==1908
    print('Exact support checks:',total)
