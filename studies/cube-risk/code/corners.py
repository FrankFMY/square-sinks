"""Small independent checks of the finite determinant formula."""
from functools import cache
from fractions import Fraction as F
from itertools import combinations
from math import gcd
from formula import game,shapes,cells,form_for,rays,primitive,evaluate
from columns import columns,all_columns,mask_for
from solve import solve


def det(M):
    if not M:
        return 1
    return sum((1 if j%2==0 else -1)*x*det(
        tuple(r[:j]+r[j+1:] for r in M[1:])) for j,x in enumerate(M[0]) if x)


def slow_rays(counts,coeff):
    d=len(counts)
    forms={primitive(t) for t in coeff}
    forms.update(tuple(int(i==j) for j in range(d)) for i in range(d))
    seen=set()
    for B in combinations(sorted(forms),d-1):
        ray=primitive(tuple((-1)**j*det(tuple(r[:j]+r[j+1:] for r in B)) for j in range(d)))
        if ray and min(ray)>=0 and sum(x>0 for x in ray)>1:
            seen.add(ray)
    return seen


def corners(n,k,m):
    """Literal finite formula via nonzero bordered determinants."""
    keys,rows=game(n,k,m)
    candidates=columns(n,m,keys) if m<=n else all_columns(n,m,keys)
    col=[dict(zip(keys,x)) for x in candidates]
    A=[tuple(evaluate(row,s) for s in col) for row in rows]
    best=F(1)
    for t in range(1,min(len(keys),len(rows),len(col))+1):
        for J in combinations(range(len(col)),t):
            reduced=set(tuple(r[j] for j in J) for r in A)
            # Gauge the last coordinate as minus the candidate error.
            for K in combinations(sorted(reduced),t):
                matrix=tuple(a+(F(-1),) for a in K)+((F(1),)*t+(F(0),),)
                den=det(matrix)
                if den==0:
                    continue
                x=[F((-1)**(t+j)*det(tuple(r[:j]+r[j+1:] for r in matrix[:-1])),den)
                   for j in range(t+1)]
                if min(x)<0 or x[-1]>=best:
                    continue
                if all(sum(a*b for a,b in zip(z,x))<=x[-1] for z in reduced):
                    best=x[-1]
    assert best<=F(1,2)
    return best


if __name__=='__main__':
    assert __debug__
    for n in range(3,6):
        for s in shapes(n,n-2):
            c=cells(s,n)
            assert set(rays(*c))==slow_rays(*c)
    print('Independent cofactor construction matches the generated rays through Q5.',flush=True)
    for n,m in [(4,1),(4,2),(4,3),(4,4),(5,1),(5,2),(5,3),(6,2)]:
        keys,rows=game(n,n-2,m)
        val=corners(n,n-2,m)
        assert val==F(solve(n,n-2,m)['risk'])
        if n==4:
            assert set(columns(n,m,keys))==set(all_columns(n,m,keys))
        print('Corner formula passed',n,m,val,flush=True)
