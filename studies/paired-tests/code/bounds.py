"""Exact scalar comparisons. This part uses no stored certificates."""
from fractions import Fraction as F
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'white-regions'/'code'))
from check import baseline, improved, support

gain = {5:F('1.010'),6:F('.858'),7:F('.741'),8:F('.463'),11:F(3,11)}
slope = {5:F(3,4),6:F(3,5),7:F(1,2),8:F(1,2),11:0}
e = F(1,512)


def lines():
    expected = [F(236251589183,117522692112),F(15587033049417,8387482609660),
                F(19714343759147,11323101523041)]
    for k,b,c,target in zip((5,6,7),(55,56,56),(14,15,17),expected):
        f = [baseline(k,x) for x in range(k+1)]
        weak = f[:2]+[max(2*x,k+2+k%2,c-2*x) for x in range(2,k+1)]
        assert all(u<=v for u,v in zip(weak,f))
        B = support(k,114,weak)
        assert B(35)>B(36)>1+gain[k]
        for x in range(3,k):
            f[x] = max(f[x],improved(k,x,37))
        f[2] = min(f[2],F(f[1]+f[3],2))
        B = support(k,114,f)
        assert B(b-1)>=B(b)<=B(b+1) and B(b)==target>1+gain[k]
        print('Projection',k,'minimum',target)


def interval(n,ks,even=False):
    w = [F(1,2**(k-1)) for k in ks]
    R = 1-sum(w)
    B = sum(v*slope[k] for k,v in zip(ks,w))
    A = R-B
    H = sum(v*(n-k) for k,v in zip(ks,w))
    G = sum(v*gain[k] for k,v in zip(ks,w))
    T = n*G+2*A-1-H
    assert 2*A>=R*(1+F(6,n)) and R>=F(7,8)
    if even:
        assert n%2==0 and T>=0
        right = R+min(R,max(0,T+3*R/n-e))
    else:
        assert T>=e and T+3*A/n>=B+e
        right = min(2*R,T+A+3*A/n-e)
    return H-min(T,A),H+right,T,T+3*A/n-B-e


def overlaps():
    patterns = ((7,),(6,),(6,8),(6,7),(6,7,11),(5,),
                (5,7),(5,6),(5,6,8),(5,6,7),(5,6,7,11,11),(5,5))
    for n in (114,125,126):
        end = F(9,4)
        gaps = []
        for ks in patterns:
            l,r,t,m = interval(n,ks,n==126)
            gaps.append(end-l)
            assert end>=l
            end = r
        assert end>=F(n,8)-1
        if n==125:
            assert gaps[5]==F(139137,7040000) and min(gaps)==F(2121,3520000)
            assert interval(125,(6,7,11))[2:]==(F(533,56320),F(11131,3520000))
        if n==126:
            assert min(gaps)==F(452181,19712000)
            assert interval(126,(6,7,11),True)[2]==F(379,1408000)<e
        print('Dimension',n,'least join',min(gaps))
    assert 1-gain[5]/16==2*(F(15,32)-F(1,3200))
    assert F(35,32)+F(114,1600)<F(15,16)*(114-11)


def sparse():
    d = 2**212
    x = F(1,2**96)
    assert F(5,4)*(2*x+F(2,d))<=4*x
    for a,b,cut,m,k in [(16,15,7,60,15),(40,36,3,5,39)]:
        assert 1/(F(1,b)-F(1,a))<=360
        assert F(1,b)/(F(cut,100)-F(1,b)-F(1,d))**2<=10000
        assert 4*x<=(F(1,m)-F(16000,d))**k
    assert 27*2+F(13,196)/(F(2,25)-F(1,14))**2<1000
    assert (F(23,25)-F(1,d))**2>F(5,6)
    assert x<=F(5,36)**27
    assert F(21,200)-F(1,16)-F(1,30)>F(1,128)
    assert F(1,40)-2*F(4,5)**47>F(1,128)
    assert 2000+F(2,128)<F(2**20,256)
    print('Sparse facet obstruction, noise and tail bounds passed')


def band():
    # m is the largest integer with 3m^2+120m <= 2n.
    assert 3*104**2+120*104<=2*25600
    k = 52
    assert 3*(2*k+1)**2+120*(2*k+1)<20*k*k
    assert 102400*k*F(151,200)**k<3 and F(k+1,k)*F(151,200)<1
    assert 128*(F(2,3)+F(2,k)+F(100,49*25600))<92
    assert 3+92<100 and 100+2*7+2<=120
    assert 9*(F(99,100)*25600-3)>7*25600
    print('Improved square-root band, moment and interpolation bounds passed')


if __name__=='__main__':
    lines()
    overlaps()
    sparse()
    band()
