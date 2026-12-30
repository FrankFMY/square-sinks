"""Audit all 155 former Q8 gaps with the v0.2 game, without stored weights."""
from collections import Counter
from fractions import Fraction as F
from itertools import permutations
from math import comb, lcm, perm
from formula import WALK, game


def facet(parents, d):
    """Miss probability for all tree edges when reading d axes in a facet."""
    e = len(parents)
    misses = [F(comb(7-d,i),comb(7,i)) for i in range(8)] + [F(0)]
    sizes = [1]*(e+1)
    for v in range(e,0,-1):
        sizes[parents[v-1]] += sizes[v]
    total = (8-e)*(1+misses[e])
    for a in sizes[1:]:
        total += misses[a-1]+misses[e-a]
    return total/16


def histogram(parents, d, w):
    """Count black-black and crossing tree edges under the projected mask."""
    counts = Counter()
    for axes in permutations(range(8),d):
        flip = [0]*8
        for bit,axis in enumerate(axes):
            flip[axis] = 1<<bit
        labels = [0]
        for i,u in enumerate(parents):
            labels.append(labels[u]^flip[i])
        for shift in range(1<<d):
            black = [(v^shift)>=w for v in labels]
            internal = crossing = 0
            for i,u in enumerate(parents,1):
                internal += black[u] and black[i]
                crossing += black[u]!=black[i]
            counts[internal,crossing] += 1
    return counts


def projection(counts, d, w, q):
    boundary = d*w-2*sum(v.bit_count() for v in range(w))
    crossing_cost = boundary*(1<<(7-d))
    usable = 4*((1<<d)-w)*(1<<(8-d))-crossing_cost
    left = usable+crossing_cost-q
    if not 0<=left<=usable:
        raise ValueError('infeasible mask',d,w,q)
    # Crossing edges along different axes have independent half-samples.
    # All internal black edges instead share one fixed-size sample.
    terms = {(a,b):F(comb(left,a),comb(usable,a)*(1<<b)*perm(8,d)*(1<<d))
             for a in range(9) for b in range(9-a)}
    return [sum(weight*terms[t] for t,weight in hist.items()) for hist in counts]


def audit(keys, rows, signatures):
    """Scale columns and rows separately to check every payoff by integers."""
    columns = []
    for q,vector in signatures:
        if len(WALK[keys[0]])!=1 or vector[0]!=F(1024-q,1024):
            raise ValueError('marginal',q,vector[0])
        D = 2*lcm(*(v.denominator for v in vector))
        columns.append([int(v*D) for v in vector])
    by_key = dict(zip(keys, zip(*columns)))
    for row in rows:
        L = lcm(*(v.denominator for _,v in row))
        scaled = [(by_key[key],int(weight*L)) for key,weight in row]
        for i,col in enumerate(columns):
            if sum(vec[i]*w for vec,w in scaled)>L*(col[0]//2):
                raise ValueError('row violation',signatures[i][0],row)
    print(len(keys),'moments,',len(rows),'rows,',len(columns),'budgets, no violations',flush=True)


def main():
    keys,rows = game(8,6,8)
    if (len(keys),len(rows))!=(89,74009):
        raise ValueError('game size')
    paths = [WALK[k] for k in keys]
    whole = [(64*d,[facet(p,d) for p in paths]) for d in range(8)]
    audit(keys,rows,whole)
    points = []
    for d,w,start,end in [(4,11,293,320),(3,5,321,384)]:
        counts = [histogram(p,d,w) for p in paths]
        for q in range(start,end+1):
            points.append((q,projection(counts,d,w,q)))
    # Uniformly read q-384 of the 64 edges in the last internal direction.
    # Every test contains at most one edge on that axis.
    for q in range(385,448):
        t = F(q-384,64)
        points.append((q,[(1-t)*a+t*b for a,b in zip(whole[6][1],whole[7][1])]))
    if [q for q,_ in points]!=list(range(293,448)):
        raise ValueError('budget range')
    audit(keys,rows,points)
    print('Q8, 301 queries, exact risk',points[301-293][1][0]/2)


if __name__=='__main__':
    main()
