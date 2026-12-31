"""Diagnostic tests of the new arguments, independent of check.py."""
from fractions import Fraction as F
from math import comb
from random import Random


def require(ok, *info):
    if not ok:
        raise ArithmeticError(info)


def clean(parent, mass, measured):
    """Vertex i+1 is the child on axis i. Links have the highest indices."""
    cell = [0]
    totals = [mass[0]]
    dirty = set()
    for i, v in enumerate(parent):
        r = cell[v]
        if i+1 < len(mass):
            if i in measured:
                r = len(totals)
                totals.append(0)
            totals[r] += mass[i+1]
            cell.append(r)
        elif i in measured:
            dirty.add(r)
    return sum(max(0, x) for j, x in enumerate(totals) if j not in dirty)


def coordinates(parent):
    pos = [0]
    for i, v in enumerate(parent):
        pos.append(pos[v] ^ (1 << i))
    return pos


def blocks(rng):
    # Different depths, optional contacts with the exterior, and signed masses.
    n = rng.randrange(6, 19)
    m = rng.randrange(1, n+1)
    parent = [rng.randrange(min(i+1, m)) for i in range(n)]
    mass = [rng.randint(-5, 5) for _ in range(m)]
    mass[0] += 1-sum(mass)
    pos = coordinates(parent)
    pivot, *order = rng.sample(range(n), n)
    side = rng.randrange(2)
    inside = {i for i, v in enumerate(parent)
              if i != pivot and (pos[v] >> pivot) & 1 == side}
    # A prefix partition of depths 1, 2, 3 and 4.
    masks = []
    for depth in (1, 2, 3, 4, 4):
        kept = set(order[:depth])
        kept.update(rng.sample(order[depth:], rng.randrange(n-depth)))
        mask = inside & kept
        if rng.randrange(2):
            mask.add(pivot)
        masks.append(mask)
    uniform = sum(w*clean(parent, mass, mask)
                  for w, mask in zip((8, 4, 2, 1, 1), masks))
    mixed = 0
    for flip in range(16):
        measured = set()
        for i, v in enumerate(parent):
            block = 0
            while block < 4 and ((pos[v] >> order[block]) ^ (flip >> block)) & 1:
                block += 1
            if i in masks[block]:
                measured.add(i)
        mixed += clean(parent, mass, measured)
    require(mixed == uniform, 'block identity', parent, mass, masks)


def local(rng):
    k = rng.randint(2, 90)
    x = rng.randint(0, k-1)
    d = rng.randint(1, k-x)
    b = rng.randint(max(x, 1), 120)
    a = rng.randint(0, b)
    u = F(comb(b-a, x), comb(b, x))
    w = F(a*comb(b-a, x-1), comb(b, x)) if x else F(0)
    theta = F(rng.randint(1, 100), 37)
    branch = [F(rng.randint(-6, 10), 8) for _ in range(d)]
    s = 1-sum(branch)
    charge = sum(min(1, max(r, 0)) for r in branch)
    left = ((k-d)*u+w)*max(0, s) + u*sum(max(0, s+r) for r in branch) + theta*charge
    right = min(k*u+w, theta+u)
    if d > 1:
        right = min(right, d*theta/(d-1))
    require(left >= right, 'local', k, x, a, b, d)


def path(rng):
    length, t = rng.randint(2, 24), rng.randint(1, 14)
    n = 2*length+t
    parent = [*range(length), *range(1, length+1), *([0]*t)]
    mass = [1]+[0]*length
    pos = coordinates(parent)
    k = rng.randint(1, n)
    active = set(rng.sample(range(n), k))
    letters = [i >= length for j in range(length)
               for i in (j, j+length) if i in active]
    count = sum(not a and b for a, b in zip(letters, letters[1:]))
    # Independent finite expectation from pair probabilities (p. 13).
    # Choose the endpoints of an occupied transition and no intervening letter.
    total = sum((length-j)*comb(n-2*j-2, k-2) for j in range(length)) if k >= 2 else 0
    occupancy = F(total, comb(n, k))
    scaled = 2*occupancy/k
    rhs = F(n, 2*n-k)-F(t, n)-F(2, k)-F(1, 2*length-1)
    require(scaled >= rhs, 'occupancy estimate', length, t, k)
    cells = {0: 0}
    occupied = set()
    for j in range(length):
        cells[j+1] = j+1 if j in active else cells[j]
        if j+length in active:
            occupied.add(cells[j+1])
    require(count == len(occupied-{0}), 'path count')
    hub_hits = int(0 in occupied) + sum(i >= 2*length for i in active)
    hits = sum(i >= length for i in active)
    no = full = 0
    for axis in active:
        for side in (0, 1):
            measured = {i for i in active if i != axis and
                        (pos[parent[i]] >> axis) & 1 == side}
            no += clean(parent, mass, measured)
            full += clean(parent, mass, measured | {axis})
    require(no <= k-count+k*(not hub_hits)+1, 'missed cut', no, k, count)
    require(full <= k-hits+2*k*(not hub_hits), 'full cut', full, k, hits)


if __name__ == '__main__':
    rng = Random(31072026)
    for test, trials in ((local, 5000), (blocks, 2000), (path, 1000)):
        for _ in range(trials):
            test(rng)
        print(test.__name__, trials, 'passed')
