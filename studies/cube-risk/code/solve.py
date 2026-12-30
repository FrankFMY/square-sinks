"""Small exact zero-sum games by row and column generation, no external solver."""
from fractions import Fraction as F
from collections import Counter
import argparse
from formula import game,dot,evaluate,WALK,moments,risk
from columns import columns,all_columns,mask_for


def simplex(A):
    """Solve max 1'y subject to A y <= 1, y >= 0. Bland pivots."""
    r=len(A)
    c=len(A[0])
    T=[list(map(F,row))+[F(j==i) for j in range(r)]+[F(1)] for i,row in enumerate(A)]
    T.append([-F(1)]*c+[F(0)]*(r+1))
    basic=list(range(c,c+r))
    while True:
        j=next((x for x,v in enumerate(T[-1][:-1]) if v<0),None)
        if j is None:
            break
        _,_,i=min((T[u][-1]/T[u][j],basic[u],u) for u in range(r) if T[u][j]>0)
        basic[i]=j
        z=T[i][j]
        T[i]=[x/z for x in T[i]]
        for u in range(r+1):
            if u!=i and T[u][j]:
                z=T[u][j]
                T[u]=[x-z*y for x,y in zip(T[u],T[i])]
    val=1/T[-1][-1]
    cols=[F(0)]*c
    for i,b in enumerate(basic):
        if b<c:
            cols[b]=T[i][-1]*val
    rows=[v*val for v in T[-1][c:c+r]]
    assert min(rows+cols)>=0 and sum(rows)==sum(cols)==1
    return val,rows,cols


def matrix_game(names,forms,columns):
    """Generate only needed submatrices. Certify the saddle point on all rows
    and columns without materialising the full matrix.
    """
    loc={k:i for i,k in enumerate(names)}
    rows=[tuple((loc[k],v) for k,v in row) for row in forms]
    def pay(i,s):
        return sum(a*s[j] for j,a in rows[i])
    # The first row is the one-edge test and guarantees a positive value.
    assert rows[0]==((0,F(1,2)),)
    I,J=[0],[0]
    while True:
        A=[[pay(i,columns[j]) for j in J] for i in I]
        value,u,w=simplex(A)
        design={j:p for j,p in zip(J,w) if p}
        adversary={i:p for i,p in zip(I,u) if p}
        mean=[sum(p*columns[j][d] for j,p in design.items()) for d in range(len(names))]
        coef=[F(0)]*len(names)
        for i,p in adversary.items():
            for d,x in rows[i]:
                coef[d]+=p*x
        nonzero=[(i,x) for i,x in enumerate(coef) if x]
        top,i=max((pay(i,mean),i) for i in range(len(rows)))
        low,j=min((sum(s[d]*x for d,x in nonzero),j) for j,s in enumerate(columns))
        assert low<=value<=top
        if low==value==top:
            return value,design,adversary
        if low<value:
            assert j not in J
            J.append(j)
        if top>value:
            assert i not in I
            I.append(i)


def solve(n,k,m,brute=False):
    M=n*(1<<(n-1))
    if not (n>=3 and 1<=k<=n-2 and 0<m<=M):
        raise ValueError('Require n>=3, 1<=k<=n-2 and 1<=m<=M')
    names,rows=game(n,k,min(m,n))
    candidates=(all_columns if brute else columns)(n,m,names)
    sig=list(candidates)
    rf=list(rows)
    value,x,y=matrix_game(names,rf,sig)
    if any(candidates[sig[j]] is None for j in x):
        raise RuntimeError('Relaxation returned an unpacked pattern. Use exact full enumeration.')
    for j in x:
        e=candidates[sig[j]]
        assert len(e)==m
        obs=moments(n,mask_for(n,e),names)
        assert tuple(obs[d] for d in names)==sig[j]
    return dict(n=n,k=k,m=m,q=M-m,risk=str(value),ratio=str(value*M/m),
                moments=len(names),rows=len(rows),columns=len(candidates),
                design=[dict(weight=str(p),edges=candidates[sig[j]]) for j,p in x.items()],
                prior=[dict(weight=str(p),tree=rows[rf[i]][0].name,ray=rows[rf[i]][1])
                       for i,p in y.items()])


if __name__=='__main__':
    import json
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('n',type=int)
    parser.add_argument('m',type=int,help='omitted edges')
    parser.add_argument('--r',type=int,default=3)
    parser.add_argument('--brute',action='store_true',help='Use all labelled masks. Tiny instances only.')
    a=parser.parse_args()
    if a.m==0:
        print('0')
    else:
        print(json.dumps(solve(a.n,a.n-a.r+1,a.m,a.brute),indent=2))
