"""Finite tests of the analytic shortcuts, prefix bound and two face strategies."""
from fractions import Fraction as F
from collections import Counter
import csv
from pathlib import Path
from itertools import combinations
from io import StringIO
import sys
from optimal import (cube_size,generic_bounds,fast,additive_bound,known,uniform_cut,
                     face_cut,quarter_band,sparse,induced)
from formula import game,moments,evaluate,WALK
from shapes import shapes
from columns import mask_for

if not __debug__:
    raise RuntimeError('Assertions must be enabled')


def four():
    # Q4, 6 through 16 omitted edges. Interpolate the pair moment.
    order=[]
    for v in [0,1,3,2,12,13,15,14]:
        for i in range(4):
            edge=(v&~(1<<i),i)
            if edge not in order:
                order.append(edge)
    from math import comb
    keys,rows=game(4,2,4)
    for m in range(6,17):
        h=moments(4,mask_for(4,order[:m]),keys)
        u={j:F(comb(m,len(WALK[j])),comb(32,len(WALK[j]))) for j in keys}
        t=keys[1]
        goal=F(m,64)
        w=(goal-u[t])/(h[t]-u[t])
        assert 0<=w<=1
        z={j:w*h[j]+(1-w)*u[j] for j in keys}
        assert max(evaluate(r,z) for r in rows)==goal


def fixed_face_check(n):
    """For every reduced shape, check the crossing structure and the
    activation margins, directly on every labelled face of codimension 1..3.
    """
    cases=0
    for s in shapes(n,n-2):
        pos=[0]
        for j,parent in enumerate(s.parents):
            pos.append(pos[parent]^(1<<j))
        for c in range(1,4):
            for axes in combinations(range(n),c):
                pattern=[sum(((x>>d)&1)<<i for i,d in enumerate(axes)) for x in pos]
                seen=set(pattern)
                assert len(seen)<=c+1
                credits=[F(0)]*s.p
                for label in range(1<<c):
                    cases+=1
                    inside={i for i,y in enumerate(pattern) if y==label}
                    if not inside:
                        for i in range(s.p):
                            credits[i]+=1
                        continue
                    groups=[1<<i for i in range(len(pos))]
                    for v,u in enumerate(s.parents,1):
                        if (u in inside)==(v in inside):
                            union=groups[u]|groups[v]
                            for x in range(len(pos)):
                                if union>>x&1:
                                    groups[x]=union
                    assert len({groups[x] for x in inside})==1
                    cross=Counter()
                    for v,u in enumerate(s.parents,1):
                        if (u in inside)!=(v in inside):
                            z=u if v in inside else v
                            cross[groups[z]]+=1
                    for i in range(s.p):
                        if i not in inside:
                            assert cross[groups[i]]==1
                            credits[i]+=F(1,2)
                assert len(set(credits))==1
                assert credits[0]/(1<<c)>=F((1<<c)-1,2*(1<<c))
    return cases


def check():
    four()
    for (n,q),value in known().items():
        a,b=generic_bounds(n,q)
        assert a<=value<=b
        assert fast(n,q)[0]==value
    for n in range(3,13):
        M=cube_size(n)
        N=1<<n
        running=0
        for v in range(N+1):
            if v:
                running+=(v-1).bit_count()
            assert induced(v)==running
            assert n*v-2*running<=2*N//3
        for q in range(M+1):
            a,b=generic_bounds(n,q)
            assert F(M-q,2*M)<=a<=b
            assert b-F(M-q,2*M)<=additive_bound(n)
            opt,_=fast(n,q)
            if opt is not None:
                assert a<=opt<=b
    for m in range(3,501):
        n=m*m+2
        assert sparse(n,n-2,m)
    for n in range(7,501):
        assert sparse(n,n-2,2)
    assert sparse(10,8,3)
    print('All interval and prefix checks passed.',flush=True)


if __name__=='__main__':
    check()
    buf=StringIO()
    out=csv.writer(buf,lineterminator='\n')
    out.writerow(['n','M','uniform_initial_end','face_initial_end','quarter_from','quarter_to',
                  'half_budget','half_risk','max_additive_bound','labelled_face_checks'])
    for n in range(3,14):
        M=cube_size(n)
        band=[q for q in range(M+1) if quarter_band(n,q)]
        assert band==list(range((1<<n)//4,face_cut(n)+1))
        count=fixed_face_check(n) if n<=8 else 0
        assert fast(n,M//2)[0]==F(1,4)
        line=[n,M,uniform_cut(n),face_cut(n),min(band),max(band),M//2,'1/4',additive_bound(n),count]
        out.writerow(line)
        print(*line,flush=True)
    file=Path(__file__).resolve().parents[1]/'data'/'ranges.csv'
    if sys.argv[1:]==['--write']:
        file.write_text(buf.getvalue())
    else:
        assert not sys.argv[1:]
        assert file.read_text()==buf.getvalue()
