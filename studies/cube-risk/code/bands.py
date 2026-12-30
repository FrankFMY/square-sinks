"""Facet-band proof checks, plus exact finite prefix-mask certificates."""
from fractions import Fraction as F
from math import perm
from pathlib import Path
from io import StringIO
import csv
import sys
from formula import game, WALK, evaluate
from shapes import adjacency
from optimal import face_cut

if not __debug__:
    raise RuntimeError('Assertions must be enabled')


def facet_check(n,keys,rows):
    # A nonempty connected tree can be wholly omitted on one side,
    # or hit the measured side in a single leaf.
    for rate in (F(0),F(1,2)):
        z={}
        for k in keys:
            l=sum(len(a)==1 for a in adjacency(WALK[k]))
            z[k]=(n-len(WALK[k])+(1-rate)*l)/(2*n)
        assert max(evaluate(r,z) for r in rows)==z[keys[0]]/2


def prefix_moments(n,keys,edges,lo,hi):
    # Each embedding survives exactly until its first edge is queried.
    N=1<<n
    table=[[0]*n for _ in range(N)]
    for j,(x,i) in enumerate(edges,1):
        assert not x>>i&1 and not table[x][i]
        table[x][i]=table[x^(1<<i)][i]=j
    assert min(min(row) for row in table)>0
    sig={q:{} for q in range(lo,hi+1)}
    for k in keys:
        W=WALK[k]
        pos=[0]*(len(W)+1)
        hist=[0]*(hi+2)
        def visit(j,left,level):
            if j==len(W):
                hist[level]+=1
                return
            x=pos[W[j]]
            available=left
            while left:
                b=left&-left
                left-=b
                t=table[x][b.bit_length()-1]
                if t>lo:
                    pos[j+1]=x^b
                    visit(j+1,available^b,min(t,level))
        for x in range(N):
            pos[0]=x
            visit(0,N-1,hi+1)
        count=0
        for q in range(hi,lo-1,-1):
            count+=hist[q+1]
            sig[q][k]=F(count,N*perm(n,len(W)))
    return sig


def trials(n):
    keys,rows=game(n,n-2,n)
    facet_check(n,keys,rows)
    N=1<<n
    M=n*N//2
    lo=face_cut(n)+1
    hi=(n-1)*N//4-1
    if lo>hi:
        return {}
    edges=[(x,i) for x in range(N) for i in range(n) if not x>>i&1]
    result={}
    for name,order in [
        ('lex',edges),
        ('facet',sorted(edges,key=lambda e:(e[0]//(N//2),e[1]==n-1))),
    ]:
        todo=set(range(lo,hi+1))-set(result)
        if not todo:
            break
        sig=prefix_moments(n,keys,order,min(todo),max(todo))
        for q in sorted(todo):
            z=sig[q]
            assert z[keys[0]]==F(M-q,M)
            pay=max(evaluate(r,z) for r in rows)
            if pay==F(M-q,2*M):
                result[q]=(name,pay)
        print(n,name,'remaining',sorted(set(range(lo,hi+1))-set(result)),flush=True)
    assert len(result)==hi-lo+1
    return result


if __name__=='__main__':
    buf=StringIO()
    out=csv.writer(buf,lineterminator='\n')
    out.writerow(['n','q','order','risk'])
    for n in range(3,8):
        result=trials(n)
        for q,(order,pay) in sorted(result.items()):
            out.writerow([n,q,order,pay])
    file=Path(__file__).resolve().parents[1]/'data'/'prefix.csv'
    if sys.argv[1:]==['--write']:
        file.write_text(buf.getvalue())
    else:
        assert not sys.argv[1:]
        assert file.read_text()==buf.getvalue()
