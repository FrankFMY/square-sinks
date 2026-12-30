"""Exact check of the Q5 minimax certificates. No optimisation package required."""
from collections import Counter
import csv
from fractions import Fraction as F
from itertools import permutations, product, combinations
from math import comb
from pathlib import Path
import sys
from masks import cube, uniform

# Shape tuple = number of boundary leaves at each positive vertex along the path.
# Identify vertices by consecutive digits. Number positives first, in path order.
# Then attach and number the negative leaves in parent order.
# A mixed cell is written as the sorted list of vertices. Numbers below are
# probabilities of answering negative. Any unlisted mixed cell has probability 0.
MIX = {
    (3,): {'012':F(4,5), '013':F(4,5), '023':F(4,5), '0123':1},
    (2,1): {'02':F(1,5), '03':F(1,5), '023':1, '0123':F(4,5),
            '14':F(68,125), '0124':1, '0134':1, '01234':1},
    (2,0,1): {'013':F(4,5), '04':F(4,19), '034':1, '0134':1, '01234':1,
              '25':F(17,25)},
    (1,1,1): {'03':F(18,25), '14':F(17,19), '0134':1, '25':F(18,25), '1245':1}
}
STAR = {
    (3,): {'0123':1},
    (2,1): {'02':F(2,5), '03':F(2,5), '0123':F(2,5), '14':F(4,5)},
    (2,0,1): {'0134':1, '25':1},
    (1,1,1): {'03':1, '14':1, '25':1}
}

def orbit(base):
    # All cube translations and all axis permutations, including multiplicities.
    hist = Counter()
    for pi in permutations(range(5)):
        perm = [sum((x >> i & 1)<<j for i,j in enumerate(pi)) for x in range(32)]
        for t in range(32):
            hist[frozenset(tuple(sorted((perm[x]^t,perm[y]^t))) for x,y in base)] += 1
    assert sum(hist.values()) == 3840
    return hist

def positions(shape):
    p = len(shape)
    path = [(i,i+1) for i in range(p-1)]
    for i,c in enumerate(shape):
        for _ in range(c):
            path.append((i,len(path)+1))
    vertices = [0]
    for j,(u,v) in enumerate(path):
        assert len(vertices)==v
        vertices.append(vertices[u] | (1<<j))
    return vertices, [(vertices[a],vertices[b]) for a,b in path]

def evaluate(shape, sets, rule):
    vertices, links = positions(shape)
    positives = len(shape)
    cells = Counter()
    risk = [F()]*len(vertices)
    for mask, w in sets.items():
        # A root on a tree determines a bit for each cut, i.e. its side.
        # The path encoding makes a transcript simply the retained bits.
        keep = sum(1<<j for j,e in enumerate(links) if e not in mask)
        groups = {}
        for i,v in enumerate(vertices):
            groups.setdefault(v & keep, []).append(i)
        for group in groups.values():
            if group[-1]<positives or group[0]>=positives:
                continue
            key = ''.join(map(str,group))
            cells[key] += w
            x = rule.get(key,0)
            assert 0<=x<=1
            for i in group:
                risk[i] += w*(x if i<positives else 1-x)
    assert set(rule).issubset(cells)
    return [v/sum(sets.values()) for v in risk],cells

def check_witness(split):
    # A,B,C,D,E are ordered from low to high bit.
    n=5
    def head(x,d):
        a,b,c,d0,e = [(x>>i)&1 for i in range(5)]
        if split and e:
            return (1,0,1-a,1,1)[d]
        z = c or d0 or (e and not split)
        return (1-b if z else 1, 1 if z else 1-a, 1, 1, 1)[d]
    order = cube(5)
    base = {(x,y): (y if head(x,(x^y).bit_length()-1) else x) for x,y in order}
    flips = [[],[(0,4)],[(0,8)]]
    if split:
        flips.extend([[(0,2)],[(0,2),(2,18)]])
    else:
        flips.append([(0,16)])
    profile=None
    for changes in flips:
        a = dict(base)
        for edge in changes:
            a[edge] ^= edge[0]^edge[1]
        data=[]
        passing=True
        for pattern in product((0,1,None),repeat=n):
            free=[1<<i for i,v in enumerate(pattern) if v is None]
            fixed=sum((1<<i) for i,v in enumerate(pattern) if v==1)
            mask=sum(free)
            vertices=[x for x in range(32) if x&~mask==fixed]
            sinks=[x for x in vertices if all(a[x&~i,x|i]==x for i in free)]
            assert len(sinks)==1
            if len(free)==2:
                data.append(sinks[0])
            if len(free)>=3:
                passing &= any(len({bool(a[x&~i,x|i]&i) for x in vertices})==1
                               for i in free)
        assert len(data)==80
        if profile is None: profile=data
        assert data==profile and passing==(not changes or changes==[(0,2)])

def verify_scores(folder):
    with (folder/'scores.csv').open() as src:
        scores=[list(map(int,r)) for r in list(csv.reader(src))[1:]]
    assert sum(row[-1] for row in scores)==comb(80,5)
    worst = F(1)
    for a,b,c,score,_ in scores:
        assert score==12*a-5*b+c
        # Both lower bounds in units of 1/32.
        L1 = (6-F(b,10))/5
        L2 = (6-F(a,10)+F(b,10)-F(c,120))/5
        lower = (7*L1+12*L2)/(19*32)
        assert lower == (114-F(score,10))/(95*32)
        worst = min(worst,lower)
    assert worst==F(107,3040)

def main(folder):
    check_witness(False)
    check_witness(True)
    verify_scores(folder)
    star = orbit([(0,d) for d in (1,2,4,8,16)])
    two = orbit([(0,1),(0,2),(0,4),(1,9),(1,17)])
    assert len(star)==32 and len(two)==480
    mixture=Counter({k:v*4 for k,v in star.items()})
    mixture.update({k:v*15 for k,v in two.items()})
    assert uniform(80,5,3)==F(2927,65728)
    with (folder/'certificate.csv').open('w',newline='') as dest:
        wr=csv.writer(dest,lineterminator='\n')
        wr.writerow(['law','positive_path','mixed_cell','probability_of_cell',
                     'probability_answer_negative_given_cell'])
        for law,sets,rules,target in [('star',star,STAR,F(3,80)),('mixture',mixture,MIX,F(107,3040))]:
            total=sum(sets.values())
            assert all(sum(w for mask,w in sets.items() if e in mask)*16==total for e in cube(5))
            pair = F(sum(w for mask,w in sets.items() if {(0,1),(0,2)}<=mask),total)
            assert pair<=F(1,32)
            runs=[(F(1,8)-pair)/3]  # maximal cost with two incident boundaries
            for shape,rule in rules.items():
                risk,cells=evaluate(shape,sets,rule)
                runs.append(max(risk))
                tag=''.join(map(str,shape))
                print(law,tag,'worst',max(risk))
                for key,w in sorted(cells.items()):
                    wr.writerow([law,tag,key,F(w,total),rule.get(key,0)])
            assert max(runs)==target

if __name__=='__main__':
    main(Path(sys.argv[1]) if len(sys.argv)>1 else Path.cwd())
