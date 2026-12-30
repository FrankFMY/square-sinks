"""Brute-force signed measures, including arbitrary labels, for Theorem 3a."""
from itertools import product
from shapes import trees, adjacency

if not __debug__:
    raise RuntimeError('Assertions must be enabled')


def bias(weights, groups):
    return sum(abs(sum(weights[i] for i in cell)) for cell in groups)


def faces(parent):
    # Work in the ambient cube with one spare axis. Directions outside
    # the tree can put all vertices in the measured or unmeasured side.
    n=len(parent)+1
    pos=[0]
    for i,x in enumerate(parent):
        pos.append(pos[x]^(1<<i))
    for j in range(n):
        for side in range(2):
            inside={i for i in range(n) if (pos[i]>>j)&1==side}
            outside=set(range(n))-inside
            join=inside & ({j+1,parent[j]} if j<n-1 else set())
            uncut=[tuple(outside|join)]+[(i,) for i in inside-join]
            cut=[tuple(outside)]+[(i,) for i in inside]
            yield uncut,cut


def main():
    count=0
    for n in range(2,8):
        for tree in trees(n):
            adj=adjacency(tree)
            pairs=list(faces(tree))
            branches=[]
            for v,neighbours in enumerate(adj):
                for u in neighbours:
                    part=[u]
                    for w in part:
                        part.extend(i for i in adj[w] if i!=v and i not in part)
                    branches.append(tuple(part+[v]))
            for s in product(range(-1,2),repeat=n):
                W=sum(map(abs,s))
                if not W:
                    continue
                count+=1
                a=sum(bias(s,i) for i,_ in pairs)
                b=sum(bias(s,j) for _,j in pairs)
                assert a>=(n-1)*W
                assert a+b>=2*n*W
                z=bias(s,branches)
                d=sum(len(row)*abs(x) for row,x in zip(adj,s))
                assert z>=d-W
                assert a==abs(sum(s))+n*W-d+z
    print(count,'nonzero signed measures passed on all free trees with 2 to 7 vertices.')


if __name__=='__main__':
    main()
