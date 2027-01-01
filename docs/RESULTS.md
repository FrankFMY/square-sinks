# Results and worked examples

[Overview · PDF](../paper/Query-Timing.pdf) · [Nine manuscripts](../README.md#reading-order) · [Checks](REPRODUCE.md)

## Where the exact answer is known

For edges chosen **before** the square data, let $M=n2^{n-1}$, $q$ be the number of measured edges and $m=M-q$. Write $p=q/M$. The error $R_n(q)$ is the smallest possible worst-case error when deciding decomposability.

**For dimensions 3 through 126, an analytic proof covers every budget up to half the edges.** The optimal error is half the fraction of edges left unread.

$$R_n(q)=\frac{M-q}{2M},\qquad 3\le n\le126,\quad 0\le q\le M/2.$$

Two inputs can have the same square sinks and disagree on the answer after reversing a single edge. If that edge is missed, no decision can distinguish the pair. The challenge is attaining the resulting lower bound for all inputs with the same random sampling strategy.

| Domain | Result | Evidence |
| --- | --- | --- |
| Every $n\ge3$ | $0\le q/M\le7/16$ | [White regions, pp. 2–5](../studies/white-regions/docs/White-Regions.pdf) |
| Every $n\ge3$ | $15/32-1/3200\le q/M\le15/32$ | [Five retained axes, pp. 12–14](../studies/paired-tests/docs/Paired-Tests.pdf) |
| Every $n\ge3$ | $\max(0,1/2-13/(8n))\le q/M\le1/2$ | [Branch weights, pp. 2–7](../studies/branch-weights/docs/Branch-Weights.pdf) |
| $n\ge25600$ | $1/2-(\lfloor\sqrt{2n/3+400}\rfloor-18)/(8n)\le p\le1/2$ | [Study 09, Theorem 10](../studies/paired-tests/docs/Paired-Tests.pdf), analytic |
| $3\le n\le126$ | Every budget up to half | [Study 09, Theorem 1](../studies/paired-tests/README.md), analytic |
| Every $n\ge3$ | $0\le p\le15/32$ | [Study 09, Theorem 9](../studies/paired-tests/README.md) and [study 05](../studies/half-cube/README.md), computer-assisted |
| $3\le n\le277$ and odd dimensions through 341 | Every budget up to half | [Finite support checks and parity](../studies/paired-tests/data/coupled.txt), computer-assisted |

**What correlations can do.** Suppose each batch leaves some facet almost untouched, with internal measured density at most $2^{-96}$. Allow arbitrary dependence and let the facet change with the batch. The largest interval ending at half on which this family attains the pair bound has width $\Theta(1/\sqrt n)$ in $p$. [Study 09, pp. 7–11 and 19–22](../studies/paired-tests/docs/Paired-Tests.pdf) proves both directions analytically. The explicit upper restriction requires enormous dimensions.

**Open problem.** The first interval left in the combined results is in dimension 278, with $4173267/8896000 < q/M < 23224141993/49461760000$. The full first half in arbitrary dimension remains a conjecture. [Review the argument](../docs/REVIEW.md) or [discuss the conjecture](https://github.com/FrankFMY/square-sinks/issues/1).

### Beyond half the edges

- **Every budget.** A finite game and an equivalent determinant formula give an exact characterisation. Full evaluation can be expensive. The approximation $m/(2M)$ is a lower bound with a uniform additive error of order $1/n$. [Derivation, pp. 2–5 and 9](../studies/cube-risk/docs/Cube-Risk.pdf)
- **Four omissions.** At $n=6$ and $q=188$, omit a randomly placed four-spoke star with probability 2/3 and a square with probability 1/3. The optimum is 11/864. In dimension nine and above a four-spoke star alone suffices. [Proof and certificates, pp. 10–11](../studies/cube-risk/docs/Cube-Risk.pdf)

## Try five budgets

Use Python 3.10+ and the standard library from the repository root.

```sh
python3 studies/cube-risk/code/optimal.py 6 188
python3 studies/cube-risk/code/optimal.py 8 301
python3 studies/cube-risk/code/optimal.py 80 22486020244832102649534873
python3 studies/cube-risk/code/optimal.py 96 1787387346321803456110351519580
python3 studies/cube-risk/code/optimal.py 120 37454594446814540087197521292106693345
```

The first answer is **11/864**. The second is now exactly **723/2048**, resolving an example from v0.2. The third is now exact at approximately **26.75%**, resolving the dimension-80 example from v0.3. The fourth now has exact error about **26.50%**. The fifth is exact at approximately **26.518579%**. To reconstruct the six-dimensional game from scratch, run `python3 studies/cube-risk/code/solve.py 6 4`. Its second argument counts *omitted* edges.

## The original experiment

A *unique-sink orientation* (USO) directs the edges of a cube so that every face has exactly one sink. Suppose you know the sink of each labelled square. The main result in this draft is that **every remaining choice can be represented by the root of one tree**. In dimension *n*, the tree has at most *n* edges and there are at most *n* + 1 compatible orientations.

![Two labelled cubes. Reversing the edge from 000 to 001 moves the source and breaks uniformity in direction 3.](../docs/two-cubes.png)

Both cubes have the same six square sinks. In the first cube every edge along coordinate 3 points to the same side. Reversing the orange edge destroys that property. The solid vertex is the source. Try the [12-edge example](../examples/three_bit.py) to recover all four possibilities from the six observations alone.

```sh
python3 examples/three_bit.py
```

## How many more directions must you read?

An orientation is *combed* if all edges along some coordinate point to the same side. It is *decomposable* if every positive-dimensional face is combed. A query reveals the direction of a single edge.

| Task in dimension *n* ≥ 3 | Exact worst-case number of extra queries |
| --- | ---: |
| Decide whether the cube is combed | 1 |
| Decide whether every face of dimension at least *r* is combed, 3 ≤ *r* ≤ *n* | *n* − *r* + 1 |
| Decide decomposability | *n* − 2 |
| Recover the whole orientation | *n* |

These bounds assume a **complete, realisable, labelled list** of square sinks supplied for free. Its size is exponential. The algorithm can choose a single batch once it sees the list. Allowing adaptive queries gives the same worst-case bounds across all lists. Committing to the batch before seeing the list requires every edge for an exact answer.

For the threshold task, put *k* = *n* − *r* + 1. With at most *q* extra queries on every run, 0 ≤ *q* ≤ *k*, the claimed optimal worst-case error is **(*k* − *q*) / (2*k* − *q*)**. The proof and a matching family appear on pages 4–5.
