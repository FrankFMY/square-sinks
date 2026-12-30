"""Audit all Q5 budgets with the general moments, no old answer rules.
Full mode also repeats all 25 universal five-dimensional integer bounds.
"""
from pathlib import Path
from fractions import Fraction as F
import csv
import json
from concurrent.futures import ThreadPoolExecutor
import argparse
import os
from tempfile import TemporaryDirectory
import subprocess as sp
from math import lcm
from formula import game,risk,moments,evaluate,WALK

if not __debug__:
    raise RuntimeError('Assertions must be enabled')
HERE=Path(__file__).resolve().parent
DATA=HERE.parent/'data'


def audit():
    names,forms=game(5,3,5)
    assert len(names)==9 and len(forms)==42
    # Positions of the edge, 2-star, 3-star, and 3-star with one
    # arm extended by either one or two steps.
    labels=[(0,),(0,0),(0,0,0),(0,0,0,1),(0,0,0,1,4)]
    d,t,s,h,j=keys=[next(k for k in names if WALK[k]==q) for q in labels]
    def row(coeff,den):
        return tuple(sorted((k,F(v,den)) for k,v in zip(keys,coeff) if v))
    tests=[row([3,-3,1,0,0],4),row([3,0,-1,0,0],5),
           row([3,-1,1,-1,0],5),row([3,-1,0,1,-1],5),
           row([2,-1,0,0,0],3),row([1,0,0,0,0],2)]
    assert all(v in forms for v in tests)
    table=list(csv.DictReader((DATA/'q5.csv').open()))
    patterns=json.loads((DATA/'q5-seeds.json').read_text())
    assert len(table)==81 and [z['m'] for z in patterns]==list(range(1,81))
    assert F(table[80]['minimax'])==risk(5,3,0,[])==0
    bounds=[]
    for seed in patterns:
        m=seed['m']
        design=[(F(p),x) for p,x in seed['masks']]
        assert sum(p for p,x in design)==1
        assert all(p>0 and sum(i.bit_count() for i in x)==2*m for p,x in design)
        # Reconstruct the upper from the new risk formula.
        optimum=risk(5,3,m,design)
        r=table[80-m]
        assert int(r['m'])==m and int(r['q'])==80-m and optimum==F(r['minimax'])
        dual=list(map(F,seed['dual']))
        assert min(dual)>=0 and sum(dual)==1
        for prob,mask in design:
            columns=moments(5,mask,names)
            assert sum(p*evaluate(tst,columns) for p,tst in zip(dual,tests))==optimum
        if m<=3:
            assert dual[0]==1
            assert optimum==(3*F(m,80)-3*F(m*(m-1),640)+F(m==3,320))/4
        elif m>=29:
            assert dual[5]==1 and optimum==F(m,160)
        else:
            assert sum(dual[1:4])==1
            a,b,c=dual[1:4]
            v=[12*(b+c),12*(a-b),b-c,c]
            L=lcm(*(x.denominator for x in v))
            val=3840*L*(3*F(m,80)-5*optimum)
            assert val.denominator==1
            bounds.append([m]+[int(x*L) for x in v]+[int(val)])
    assert len(bounds)==25
    return bounds


def universal(bounds,jobs):
    with TemporaryDirectory() as work:
        folder=Path(work)
        def compile_cpp(name):
            exe=folder/name
            sp.run([os.environ.get('CXX','g++'),'-O3','-march=native','-std=c++17',
                    HERE/'q5'/(name+'.cpp'),'-o',exe],check=True)
            return exe
        cores=folder/'cores.dat'
        with cores.open('wb') as out:
            sp.run([compile_cpp('cores')],stdout=out,check=True)
        assert cores.stat().st_size==4*1228158
        exe=compile_cpp('bound')
        def check(vals):
            result=sp.check_output([exe,cores],input=' '.join(map(str,vals))+'\n',text=True)
            m,total,nodes,leaves,t=map(int,result.splitlines()[0].split(','))
            assert total==1228158 and m==vals[0] and t==vals[-1]
            print('Bound passed',m,nodes,leaves,flush=True)
            return nodes,leaves
        with ThreadPoolExecutor(max_workers=jobs) as pool:
            stats=list(pool.map(check,bounds[::-1]))
    return tuple(map(sum,zip(*stats)))


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--quick',action='store_true',help='Omit the universal lower searches')
    parser.add_argument('--jobs',type=int,default=2)
    a=parser.parse_args()
    bounds=audit()
    print('All 81 Q5 values recovered from moments and supplied design masks.',flush=True)
    if a.quick:
        print('The 25 universal lower bounds were NOT checked.')
    else:
        print('All 25 lower searches passed. Nodes and leaves',universal(bounds,a.jobs))
