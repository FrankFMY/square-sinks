"""Direct all-face witness checks. Python 3.10+ only."""
import csv
from io import StringIO
import sys
from pathlib import Path
from shapes import shapes,construct
from functools import cache
from collections import Counter

if not __debug__:
    raise RuntimeError('Assertions must be enabled')


@cache
def faces(n):
    listed=[]
    for free in range(1<<n):
        fixed=((1<<n)-1)^free
        while True:
            vertices=[]
            t=free
            while True:
                vertices.append(fixed|t)
                if not t:
                    break
                t=(t-1)&free
            listed.append((free,tuple(vertices)))
            if not fixed:
                break
            fixed=(fixed-1)&~free
    assert len(listed)==3**n
    return listed


def inspect(n,s):
    family=construct(n,s)
    squares=None
    for z,(u,T) in enumerate(family):
        assert T[u]^u==(1<<n)-1
        for v in range(1<<n):
            for j in range(n):
                b=1<<j
                assert (T[v]^T[v^b])&b==0
        if z:
            p,prev=family[s.parents[z-1]]
            assert (u^p).bit_count()==1
            assert all((T[x]^prev[x])==((u^p) if x in (p,u) else 0)
                       for x in range(1<<n))
        profile=[]
        bad=0
        for free,vertices in faces(n):
            sink=-1
            constant=free
            x0=T[vertices[0]]
            for x in vertices:
                if not ((x^T[x])&free):
                    assert sink<0
                    sink=x
                constant&=~(x0^T[x])
            assert sink>=0
            if free.bit_count()==2:
                profile.append(sink)
            if free and not constant:
                bad=max(bad,free.bit_count())
        if squares is None:
            squares=profile
        assert profile==squares
        # All positive roots are decomposable. Every other root fails
        # even the strongest threshold allowed for this shape.
        assert (bad==0 if z<s.p else bad>=n-s.b+1),(n,s.name,z,bad)
    return len(family)


def run(n):
    items=shapes(n,n-2)
    count=sum(inspect(n,s) for s in items)
    return n,len(items),count,count*3**n


if __name__=='__main__':
    sink=StringIO()
    out=csv.writer(sink,lineterminator='\n')
    out.writerow(['n','shapes','orientations','faces'])
    for n in range(3,9):
        r=run(n)
        print(*r,flush=True)
        out.writerow(r)
    path=Path(__file__).resolve().parents[1]/'data'/'faces.csv'
    if sys.argv[1:]==['--write']:
        path.write_text(sink.getvalue())
    else:
        assert not sys.argv[1:]
        assert path.read_text()==sink.getvalue()
