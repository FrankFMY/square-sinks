"""Small reference decoder and independent family tests. Standard Python 3.10+."""
from itertools import combinations, product
from functools import lru_cache
from collections import defaultdict, Counter
from fractions import Fraction
import csv
from pathlib import Path

if not __debug__:
    raise RuntimeError("Enable assertions.")

# A vertex is encoded by an integer. Coordinate 1 is its least significant bit.
# An edge is (its lower endpoint, one-hot direction). Values are its heads.
def bits(mask):
    while mask:
        yield mask & -mask
        mask &= mask - 1

def submasks(mask):
    v=mask
    while True:
        yield v
        if not v: break
        v=(v-1)&mask

def edges(n):
    for d in bits((1<<n)-1):
        for v in range(1<<n):
            if not v & d:
                yield v,d

def faces(n,k):
    for axes in combinations(bits((1<<n)-1),k):
        mask=sum(axes)
        for base in submasks(((1<<n)-1)^mask):
            yield base,mask

def inspect(n,a):
    """Check all face sinks directly. Return square data, maximum bad dimension."""
    out=[0]*(1<<n)
    for (x,d),y in a.items():
        assert y in (x,x|d)
        out[y^d] |= d
    assert len(a)==n*2**(n-1)
    data={}
    bad=0
    for k in range(2,n+1):
        for b,f in faces(n,k):
            sinks=[b|v for v in submasks(f) if not out[b|v]&f]
            assert len(sinks)==1
            if k==2:
                data[b,f]=sinks[0]
            if not any(len({bool(a[b|v,d]&d) for v in submasks(f^d)})==1 for d in bits(f)):
                bad=k
    return data,bad

def decode(n,data):
    """Complete a promised realizable square profile. Key each completion by source."""
    seen={}
    nverts=1<<n
    anchors=set()
    for (b,f),s in data.items():
        anchors.add(s)
        for d in bits(f):
            e=(s&~d,d)
            assert seen.setdefault(e,s)==s
    missing=set(edges(n))-seen.keys()
    assert len(missing)==n and len({d for _,d in missing})==n
    adj=[[] for _ in range(nverts)]
    for x,d in missing:
        adj[x].append(x^d)
        adj[x^d].append(x)
    def away(root):
        tree={}
        stack=[(root,-1)]
        while stack:
            x,parent=stack.pop()
            for y in adj[x]:
                if y==parent: continue
                tree[x&y,x^y]=y
                stack.append((y,x))
        return tree
    free=set(range(nverts))
    for root in anchors:
        part=away(root)
        assert not (set(part.values())&anchors)
        seen.update(part)
        free.discard(root)
        free.difference_update(part.values())
    assert 1<=len(free)<=n+1
    result={}
    for x in free:
        t=away(x)
        assert set(t.values())==free-{x}
        result[x]=seen|t
    return result

def witness(n,r):
    controls=((1<<n)-1)^((1<<(r-1))-1)
    def right(x,d):
        if d&controls: return True
        if x&controls: return d!=1 or not (x&2)
        return d==1 or not (x&(d>>1))
    return {(x,d): x|d if right(x,d) else x for x,d in edges(n)}

def transcript(n,a):
    """Hidden port j copies its own input. Observe only the other coordinates."""
    result={}
    for x,j in edges(n):
        y=a[x,j]
        for i in bits(((1<<n)-1)^j):
            result[x,j,i]=a[y&~i,i]&i
    return result

def labels(n,r):
    a=witness(n,r)
    data,bad=inspect(n,a)
    assert not bad
    sol=decode(n,data)
    assert sol[0]==a
    t=transcript(n,a)
    for (x,j,i),answer in t.items():
        assert answer==(data[x&~i,j|i]&i)
    labels={}
    for root,law in sorted(sol.items()):
        s,bad=inspect(n,law)
        assert s==data and t==transcript(n,law)
        labels[root]=bad
    for i in range(r-1,n):
        d=1<<i
        assert labels[d]>=r and sol[d]==a|{(0,d):0}
    assert [x for x,v in labels.items() if v>=r]==[1<<i for i in range(r-1,n)]
    return labels

def check_minimax(k):
    # Under a distribution on the hard inputs, the least expected error
    # of any deterministic depth-q tree is a lower bound for randomised trees.
    # Hard input 0 is positive. Input j (1..k) changes only the j-th reply.
    for q in range(k+1):
        value=Fraction(k-q,2*k-q)
        # Put mass value on the centre, and the rest uniformly on leaves.
        @lru_cache(None)
        def risk(states,left):
            yes=value if 0 in states else Fraction(0)
            no=(len(states)-(0 in states))*Fraction(1,2*k-q)
            best=min(yes,no)
            if left and best:
                for j in states:
                    if j:
                        best=min(best,risk(states-{j},left-1)+risk(frozenset({j}),left-1))
            return best
        assert risk(frozenset(range(k+1)),q)==value
        assert (1-value)*Fraction(k-q,k)==value

def check_three():
    # A separate enumeration of the complete set of 2^12 edge assignments.
    n=3
    edge=list(edges(n))
    groups=defaultdict(list)
    for packed in range(1<<len(edge)):
        a={(x,d):(x|d if packed>>i&1 else x) for i,(x,d) in enumerate(edge)}
        out=[0]*8
        for (_,d),head in a.items(): out[head^d]|=d
        if any(sum(not (out[b|v]&f) for v in submasks(f))!=1
               for k in (2,3) for b,f in faces(n,k)):
            continue
        data,bad=inspect(n,a)
        t=transcript(n,a)
        assert all(t[x,j,i]==(data[x&~i,i|j]&i) for x,j,i in t)
        groups[tuple(sorted(data.items()))].append((a,bad))
    stats=Counter()
    for key,answers in groups.items():
        by_root=decode(n,dict(key))
        assert len(by_root)==len(answers)
        assert all(a in by_root.values() for a,_ in answers)
        stats[len(answers),sum(bad==0 for _,bad in answers)]+=1
    assert sum(map(len,groups.values()))==744
    assert stats=={(1,0):16,(3,3):72,(4,3):48,(4,4):80}
    print('Direct n=3 census verified, including all 216 profiles.')

def check_csv():
    tbl=list(csv.reader(Path(__file__).with_name('census.csv').open()))[1:]
    stats=defaultdict(Counter)
    for row in tbl:
        n,r,s,p,b,d,c=map(int,row)
        z=stats[n,r]
        z['groups']+=c
        z['total']+=c*s
        z['positive']+=c*p
        z['mixed']+=c*(b>0)
        z['two']+=c*(d==2)
    for (n,r),(g,t,p,m) in {
            (2,0):(4,12,0,4),(3,0):(216,744,0,200),
            (3,3):(216,744,680,48),(4,0):(1594224,5541744,0,1374480),
            (4,3):(1594224,5541744,3209712,425856),
            (4,4):(1594224,5541744,3938800,316928)}.items():
        z=stats[n,r]
        assert (z['groups'],z['total'],z['positive'],z['mixed'])==(g,t,p,m)
    assert stats[4,3]['two']==61056
    print('Census aggregates match the note.')

def all_tree_shapes(n):
    # Every rooted shape can be numbered with parents before children.
    count=0
    for parent in product(*(range(i) for i in range(1,n+1))):
        paths=[0]
        for j,u in enumerate(parent):
            paths.append(paths[u]|(1<<j))
        desc={d:sum(1<<t for t,x in enumerate(paths[1:]) if x&d)-(d)
              for d in bits((1<<n)-1)}
        a={(x,d):(x if x&desc[d] else x|d) for x,d in edges(n)}
        data,bad=inspect(n,a)
        assert not bad
        sol=decode(n,data)
        assert set(sol)==set(paths) and sol[0]==a
        for j,u in enumerate(parent,1):
            assert [e for e in a if sol[paths[j]][e]!=sol[paths[u]][e]]==[(paths[u],1<<(j-1))]
        count+=1
    print('Checked',count,'parent lists with',n,'edges.')

if __name__=='__main__':
    check_csv()
    check_three()
    for n in range(2,7): all_tree_shapes(n)
    for n in range(3,9):
        for r in range(3,n+1):
            laws=labels(n,r)
            if (n,r)==(4,3):
                print('n=4 r=3, source (first coordinate at left) and largest uncombed dimension')
                print({format(x,'04b')[::-1]:bad for x,bad in laws.items()})
        print('Witness families and decoder checked for n =',n)
    for k in range(1,11):
        check_minimax(k)
    print('Exact minimax check passed for all 1 <= k <= 10 and 0 <= q <= k.')
