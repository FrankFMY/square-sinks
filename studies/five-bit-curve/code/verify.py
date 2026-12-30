"""Audit the Q5 certificates. Python 3.10+ standard library and C++17."""
import argparse
import csv
import json
import os
import subprocess as sp
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction as F
from functools import cache
from io import StringIO
from itertools import permutations, product
from math import comb, lcm
from pathlib import Path
from tempfile import TemporaryDirectory

if not __debug__:
    raise RuntimeError("Run without -O. Assertions are proof checks.")
HERE = Path(__file__).resolve().parent
DATA = HERE.parent / 'data'
BITS = (1, 2, 4, 8, 16)
SHAPES = ('1', '2', '11', '101', '1001', '3', '21', '201', '111')


def witness(kind):
    """Check all faces and all square sinks of each promised input."""
    def head(x, i):
        a,b,c,d,e = [(x>>k)&1 for k in range(5)]
        if e and kind == '21':
            return (1,0,1-a,1,1)[i]
        if e and kind == '201':
            return (0,0,b,1,1)[i]
        z = c or d or e
        return (1-b if z else 1, 1 if z else 1-a, 1, 1, 1)[i]

    # Every listed walk starts at the positive origin. Reverse along the walk.
    walks = [(0,), (0,4), (0,8)]
    if kind == '3':
        walks.append((0,16))
    elif kind == '21':
        walks.extend([(0,2), (0,2,18)])
    elif kind == '201':
        walks.extend([(0,2), (0,2,3), (0,2,3,19)])
    else:
        raise ValueError(kind)
    profile = None
    for path in walks:
        out = {x:sum(b for i,b in enumerate(BITS) if bool(x&b) != bool(head(x,i)))
               for x in range(32)}
        for x,y in zip(path,path[1:]):
            b=x^y
            assert b in BITS and out[x]&b and not out[y]&b
            out[x]^=b
            out[y]^=b
        square = []
        passing = True
        for pattern in product((0,1,None),repeat=5):
            free = sum(b for v,b in zip(pattern,BITS) if v is None)
            fixed = sum(b for v,b in zip(pattern,BITS) if v==1)
            face = [x for x in range(32) if x&~free==fixed]
            sinks = [x for x in face if not out[x]&free]
            assert len(sinks)==1
            if len(face)==4:
                square.append(sinks[0])
            if len(face)>=2:
                passing &= any(len({bool((x^out[x])&b) for x in face})==1
                               for b in BITS if b&free)
        assert len(square)==80
        if profile is None:
            profile=square
        assert profile==square and passing==(path[-1] in (0,2,3))
    return len(walks)


def signature(mask, m):
    assert len(mask)==32 and all(type(x) is int and 0<=x<32 for x in mask)
    assert sum(x.bit_count() for x in mask)==2*m
    for u,x in enumerate(mask):
        for i in BITS:
            assert x&i==mask[u^i]&i
    a,b = (sum(comb(x.bit_count(),k) for x in mask) for k in (2,3))
    c=j=0
    for u,x in enumerate(mask):
        if x.bit_count()<3:
            continue
        for p,q,i,k,l in permutations(BITS):
            if x&p and x&q and x&i and mask[u^i]&k:
                c+=1
                if mask[u^i^k]&l:
                    j+=1
    return (a,b,c,j)


@cache
def geometry(s):
    """All images of the ordered tree, then all possible mixed components."""
    n=len(s)
    parents = list(range(n-1)) + [i for i,k in enumerate(s) for _ in range(int(k))]
    placements=[]
    for perm in permutations(BITS):
        for t in range(32):
            pos=[t]
            edges=[]
            for u,b in zip(parents,perm):
                pos.append(pos[u]^b)
                edges.append((pos[u],b))
            placements.append(edges)
    cells=[]
    for missing in range(1<<len(parents)):
        groups=[1<<i for i in range(len(parents)+1)]
        for e,u in enumerate(parents):
            if missing>>e&1:
                group=groups[u] | groups[e+1]
                for i in range(len(groups)):
                    if group>>i&1:
                        groups[i]=group
        cells.append([z for z in set(groups) if z>>n and z&((1<<n)-1)])
    return placements,cells


def masses(s,mask):
    placements,cells=geometry(s)
    counts=[0]*len(cells)
    for position in placements:
        missing=0
        for i,(v,b) in enumerate(position):
            if mask[v]&b:
                missing|=1<<i
        counts[missing]+=1
    occurrences=Counter()
    for sets,k in zip(cells,counts):
        if k:
            for g in sets:
                occurrences[g]+=k
    return {g:F(k,3840) for g,k in occurrences.items()}


def priors(sig,m):
    """Bounds in actual probability units, in the order stored in certs.json."""
    a,b,c,j=sig
    d,t,s,h,l=F(m,80),F(a,320),F(b,320),F(c,3840),F(j,3840)
    return ((3*d-3*t+s)/4,(3*d-s)/5,(3*d-t+s-h)/5,(3*d-t+h-l)/5,
            (2*d-t)/3,d/2)


def bayes(mass,n,weight):
    ans=F(0)
    for group,z in mass.items():
        p=sum(w for i,w in enumerate(weight) if i<n and group>>i&1)
        r=sum(w for i,w in enumerate(weight) if i>=n and group>>i&1)
        ans+=z*min(p,r)
    return ans/sum(weight)


def audit(row):
    m=row['m']
    cost=F(row['cost'])
    w=list(map(F,row['dual']))
    assert len(w)==6 and min(w)>=0 and sum(w)==1
    if m<=3:
        assert w[0]==1 and row['objective']==[]
        assert cost==priors((comb(m,2),int(m==3),0,0),m)[0]
    elif m>=29:
        assert w[5]==1 and cost==F(m,160)
        if m==29:
            # Weighted necessary condition for a *single* signature at the floor.
            x,y,z=1,6,0
            assert row['objective']==[12*(y+z),12*(x-y),y-z,z,24*m*(x+y+z)]
        else:
            assert row['objective']==[] and len(row['design'])==1
    else:
        assert w[1]+w[2]+w[3]==1
        s,h,l=w[1:4]
        coeff=[12*(h+l),12*(s-h),h-l,l]
        L=lcm(*(x.denominator for x in coeff))
        goal=(F(6*m,5)-5*32*cost)*120*L
        assert row['objective']==[x*L for x in coeff]+[goal]
        assert all(type(x) is int for x in row['objective'])
    assert set(row['rules'])==set(SHAPES)
    mix=[(F(t['weight']),t['mask'],tuple(t['sig'])) for t in row['design']]
    assert all(p>0 for p,_,_ in mix) and sum(p for p,_,_ in mix)==1
    for _,mask,sig in mix:
        assert signature(mask,m)==sig
        assert sum(a*b for a,b in zip(w,priors(sig,m)))==cost
    worst=F(0)
    for shape in SHAPES:
        n=len(shape)
        rules={int(g):F(p) for g,p in row['rules'][shape].items()}
        assert all(0<=p<=1 for p in rules.values())
        mass=Counter()
        for p,mask,sig in mix:
            cells=masses(shape,mask)
            bounds=priors(sig,m)
            # Independently recover the adversarial risks directly from cells.
            if shape=='3':
                for i in range(3):
                    assert bayes(cells,n,[i+1,1,1,1])==bounds[[0,1,5][i]]
            if shape=='21':
                assert bayes(cells,n,[1]*5)==bounds[2]
            if shape=='201':
                assert bayes(cells,n,[1,0,1,1,1,1])==bounds[3]
            if shape=='2':
                assert bayes(cells,n,[1]*3)==bounds[4]
            for g,z in cells.items():
                mass[g]+=p*z
        assert rules.keys()<=mass.keys()
        for v in range(n+sum(map(int,shape))):
            risk=F(0)
            for g,z in mass.items():
                if g>>v&1:
                    p=rules.get(g,F(0))
                    risk+=z*(p if v<n else 1-p)
            assert risk<=cost,(m,shape,v,risk,cost)
            worst=max(worst,risk)
    assert worst==cost
    return cost


def uniform(m):
    prob=[F(comb(3,k)*comb(77,m-k),comb(80,m)) if m>=k else F(0)
          for k in range(4)]
    assert sum(prob)==1
    return max(sum(min(i,k)*p for k,p in enumerate(prob))/(i+3) for i in (1,2,3))


def table(rows):
    assert [r['m'] for r in rows]==list(range(1,81))
    opt={0:F(0)}
    for row in rows:
        opt[row['m']]=audit(row)
    for m in range(58,81):
        for k in range(1,4):
            assert F(comb(m,k),comb(80,k))>=F(m,160)
        assert opt[m]==F(m,160)
    result=[]
    for q in range(81):
        m=80-q
        r,u,f=opt[m],uniform(m),F(m,160)
        assert f<=r<=u
        assert (r==f)==(q<=51 or q==80)
        assert (r<u)==(23<=q<=78)
        assert q==0 or r<result[-1][2]
        patterns=len(rows[m-1]['design']) if m else 1
        result.append((q,m,r,u,f,u-r,r-f,patterns))
    assert opt[5]==F(107,3040) and uniform(5)==F(2927,65728)
    return result


def compare(name,header,rows,write):
    buf=StringIO()
    out=csv.writer(buf,lineterminator='\n')
    out.writerow(header.split())
    out.writerows(rows)
    dest=DATA/name
    if write:
        dest.write_text(buf.getvalue(),encoding='utf-8')
    else:
        assert dest.read_text(encoding='utf-8')==buf.getvalue(),name


def lower_support(m,cost,signatures):
    """Test 1- and 2-point mixtures against all six necessary inequalities."""
    values=[priors(s,m) for s in signatures]
    if any(max(v)<=cost for v in values):
        return 1
    for i,x in enumerate(values):
        for y in values[:i]:
            lo,hi=F(0),F(1)
            for a,b in zip(x,y):
                # lambda*a + (1-lambda)*b <= cost
                if a==b:
                    if b>cost:
                        hi=F(-1)
                        break
                elif a>b:
                    hi=min(hi,(cost-b)/(a-b))
                else:
                    lo=max(lo,(cost-b)/(a-b))
            if lo<=hi:
                return 2
    return 3


def proof(rows,jobs,slow):
    with TemporaryDirectory() as tmp:
        folder=Path(tmp)
        def compile_cpp(name):
            exe=folder/name
            sp.run([os.environ.get('CXX','g++'),'-O3','-march=native','-std=c++17',
                    str(HERE/(name+'.cpp')),'-o',str(exe)],check=True)
            return exe
        def generate(name):
            exe=compile_cpp(name)
            with (folder/(name+'.dat')).open('wb') as out:
                sp.run([exe],stdout=out,check=True)
            return folder/(name+'.dat')
        cores=generate('cores')
        assert cores.stat().st_size==4*1228158
        if slow:
            assert generate('slow_cores').read_bytes()==cores.read_bytes()
            print('Direct orbit coverage agrees.',flush=True)
        exe=compile_cpp('bound')
        def check(row):
            m=row['m']
            args=' '.join(map(str,[m]+row['objective']))+'\n'
            line=sp.check_output([exe,cores],input=args,text=True)
            header,*body=line.splitlines()
            a,b,c,d,t=map(int,header.split(','))
            tight=[tuple(map(int,item.split(','))) for item in body]
            assert tight==sorted(set(tight))
            assert all(len(s)==4 and
                       sum(x*y for x,y in zip(s,row['objective']))>=t for s in tight)
            if m==29:
                # The second signature of a mixture can fall below the threshold.
                assert all(max(priors(sig,m))>F(m,160) for sig in tight)
                lower=2
            else:
                assert all(tuple(x['sig']) in tight for x in row['design'])
                lower=lower_support(m,F(row['cost']),tight)
            upper=len(row['design'])
            assert lower==upper
            assert a==m and b==1228158 and t==row['objective'][-1]
            print(f'm={a} passed, {c:,} nodes',flush=True)
            return (a,b,c,d,t,lower,upper),[(a,*x) for x in tight]
        with ThreadPoolExecutor(max_workers=jobs) as pool:
            return sorted(pool.map(check,[r for r in rows[::-1] if r['objective']]))


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--quick',action='store_true',help='Skip the 26 combinatorial searches')
    parser.add_argument('--slow-cores',action='store_true',help='Also cover 2**32 subsets directly')
    parser.add_argument('--jobs',type=int,default=2)
    parser.add_argument('--write-tables',action='store_true',help='Regenerate CSV outputs')
    args=parser.parse_args()
    assert not (args.slow_cores and args.quick)
    assert sum(witness(k) for k in ('3','21','201'))==15
    print('Witnesses passed. Checking upper bounds and dual identities.',flush=True)
    rows=json.loads((DATA/'certs.json').read_text(encoding='utf-8'))
    result=table(rows)
    compare('curve.csv','q m minimax uniform pair_floor uniform_gain excess_over_floor patterns',
            result,args.write_tables)
    if args.quick:
        print('Partial check passed. Universal inequalities NOT checked.')
    else:
        audit_rows=proof(rows,args.jobs,args.slow_cores)
        assert len(audit_rows)==26
        compare('bounds.csv','m cores nodes leaves target support_lower support_upper',
                [s for s,_ in audit_rows],args.write_tables)
        compare('candidates.csv','m a b c j',[line for _,lst in audit_rows for line in lst],
                args.write_tables)
        print('All checks passed for all 81 budgets.')


if __name__=='__main__':
    main()
