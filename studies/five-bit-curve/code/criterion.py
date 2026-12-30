"""Finite consistency tests for the dimension-free result. No floating point."""
import csv
import sys
from io import StringIO
from pathlib import Path
from math import comb

DATA=Path(__file__).resolve().parents[1]/'data'
if not __debug__:
    raise RuntimeError('Assertions must be enabled.')


def threshold(n,k):
    M=n*2**(n-1)
    lo,hi=0,M-1
    while lo<hi:
        q=(lo+hi+1)//2
        if 2*comb(M-q-1,k-1)>=comb(M-1,k-1):
            lo=q
        else:
            hi=q-1
    return lo


def mass(m,M,s):
    return [comb(m,x)*comb(M-m,s-x) for x in range(min(s,m)+1)]


def centred(x,m,M,D,s):
    """E[a | X=x] - E[a] scaled by 2(M-s)(M-s-1)(M-1)."""
    N=M-s
    K=D+1-s
    e2=M*D//2-comb(s,2)-s*K
    b=m-x
    return ((x*(x-1)*N*(N-1)+2*x*K*b*(N-1)+2*e2*b*(b-1))*(M-1)
            -D*m*(m-1)*N*(N-1))


def check(n):
    M=n*2**(n-1)
    D=2*(n-1)
    tests,strict,kinks=0,0,0
    limits={s:threshold(n,s) for s in range(2,n-1)}
    for m in range(2,M+1):
        q=M-m
        for s in range(2,n-1):
            tests+=1
            counts=mass(m,M,s)
            tot=comb(M,s)
            assert sum(counts)==tot
            assert sum(x*v for x,v in enumerate(counts))*M==s*m*tot
            above=False
            for i in range(1,s+1):
                num=sum(min(i,x)*v for x,v in enumerate(counts))
                if 2*M*num>m*tot*(i+s):
                    above=True
            assert above==(q>limits[s])
            if above:
                strict+=1
                assert q>=n
                if m<s:
                    # Weight one at the centre already beats delta*s/(s+m).
                    assert (tot-counts[0])*M*(s+m)>s*m*tot*(s+1)
            if q<=limits[n-2]:
                continue
            # Every possible non-affine concave sequence, modulo affine
            # functions, is a nonnegative sum of the kinks min(x,i).
            z=[v*centred(x,m,M,D,s) for x,v in enumerate(counts)]
            assert min(counts)>0 and sum(z)==0 and sum(i*v for i,v in enumerate(z))==0
            for i in range(1,len(z)-1):
                assert sum(min(i,x)*v for x,v in enumerate(z))<0
                kinks+=1
    return n,M,limits[n-2],tests,strict,kinks


def main():
    rows=[check(n) for n in range(4,12)]
    assert rows[1][2]==22
    buf=StringIO()
    out=csv.writer(buf,lineterminator='\n')
    out.writerow(['n','edges','last_initial_uniform_q_D3','n_k_m_cases','strict_cases','kink_checks'])
    out.writerows(rows)
    file=DATA/'criterion.csv'
    if sys.argv[1:]==['--write']:
        file.write_text(buf.getvalue(),encoding='utf-8')
    else:
        assert not sys.argv[1:]
        assert file.read_text(encoding='utf-8')==buf.getvalue()
    print('Checks passed for n=4 through 11.')
    print('Cases, strict cases, kink checks:',[sum(x[i] for x in rows) for i in [3,4,5]])


if __name__=='__main__':
    main()
