"""Compare the decoder with exhaustive completion on seeded cube samples."""
from itertools import combinations, product
from random import Random

from verify import decode, edges, inspect


def legal(n, orientation):
    # The pair condition of Szabó and Welzl (2001), applied directly.
    # Every pair must differ in some outgoing bit on a differing coordinate.
    out = [0] * (1 << n)
    for (_, axis), head in orientation.items():
        out[head ^ axis] |= axis
    return all((x ^ y) & (out[x] ^ out[y])
               for x, y in combinations(range(1 << n), 2))


def three_cubes():
    order = list(edges(3))
    for choices in product((0, 1), repeat=len(order)):
        a = {(x, d): x | (b * d) for (x, d), b in zip(order, choices)}
        if legal(3, a):
            yield a


def sample(n, rng, pool):
    # Give opposite facets independent USOs and direct all bridges uniformly.
    if n == 3:
        return rng.choice(pool)
    axis = 1 << (n - 1)
    a = dict(sample(n - 1, rng, pool))
    b = sample(n - 1, rng, pool)
    a.update({(x | axis, d): h | axis for (x, d), h in b.items()})
    side = rng.choice((0, axis))
    a.update({(x, axis): x | side for x in range(axis)})
    return a


def check(n, a):
    assert legal(n, a)
    data, _ = inspect(n, a)
    # Use only the two forced arrows per square. Try all remaining assignments
    # without inferring anchors, identifying a tree or selecting its root.
    fixed = {}
    for (_, axes), sink in data.items():
        for i in range(n):
            d = 1 << i
            if d & axes:
                fixed[sink & ~d, d] = sink
    unknown = sorted(set(edges(n)) - fixed.keys())
    assert len(unknown) == n
    direct = set()
    for heads in product(*[(x, x | d) for x, d in unknown]):
        trial = fixed | dict(zip(unknown, heads))
        if legal(n, trial):
            assert inspect(n, trial)[0] == data
            direct.add(heads)

    predicted = decode(n, data)
    for trial in predicted.values():
        assert all(trial[e] == h for e, h in fixed.items())
    assert len(predicted) == len(direct)
    assert {tuple(t[e] for e in unknown) for t in predicted.values()} == direct
    return len(direct)


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    rng = Random(20261230)
    pool = list(three_cubes())
    assert len(pool) == 744
    for n in (4, 5, 6):
        sizes = [check(n, sample(n, rng, pool)) for _ in range(100)]
        print(f"n={n}  samples={len(sizes)}  assignments={len(sizes) << n}"
              f"  compatible={sum(sizes)}  mismatches=0")


if __name__ == "__main__":
    main()
