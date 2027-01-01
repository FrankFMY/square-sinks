# Square Sinks

**How much does it cost to choose measurements before you know what to look for?**

[Русский обзор](docs/README.ru.md) · [Latest proof](studies/paired-tests/docs/Paired-Tests.pdf) · [General formula](studies/cube-risk/docs/Cube-Risk.pdf) · [Reproduce the results](#reproduce-the-results) · [Review questions](docs/REVIEW.md) · [Version history](CHANGELOG.md)

Suppose an unknown orientation of a Boolean cube has exactly one sink in each face. You will be given the sinks of all labelled squares for free. You can also measure the directions of a limited number of edges. Can you decide whether every face of positive dimension has an axis along which all its arrows agree?

The order of information matters. On a five-dimensional cube with 80 edges, the following budgets guarantee the same worst-case error of at most 20%.

| When you pick the edges | Minimum number of measurements | Evidence |
| --- | ---: | --- |
| After seeing the square sinks | **3** | [Reconstruction and decision, pp. 4–5](paper/Square-Sinks.pdf) |
| Before seeing them, with an optimised random batch | **48** | [All 81 budgets](studies/five-bit-curve/data/curve.csv) |
| Before seeing them, with a uniformly random batch | **53** | [Uniformity criterion](studies/five-bit-curve/docs/Five-Bit-Curve.pdf) |

The cube is fixed before the algorithm draws its random choices. The square data are exact and promised to come from a valid orientation. These assumptions matter because the free table is exponentially large.

## Where the exact answer is known

For edges chosen **before** the square data, let $M=n2^{n-1}$, $q$ be the number of measured edges and $m=M-q$. The error $R_n(q)$ is the smallest possible worst-case error when deciding decomposability.

**For dimensions 3 through 126, an analytic proof covers every budget up to half the edges.** The optimal error is half the fraction of edges left unread.

$$R_n(q)=\frac{M-q}{2M},\qquad 3\le n\le126,\quad 0\le q\le M/2.$$

Two inputs can have the same square sinks and disagree on the answer after reversing a single edge. If that edge is missed, no decision can distinguish the pair. The challenge is attaining the resulting lower bound for all inputs with the same random sampling strategy.

| Domain | Result | Evidence |
| --- | --- | --- |
| Every $n\ge3$ | $0\le q/M\le7/16$ | [White regions, pp. 2–5](studies/white-regions/docs/White-Regions.pdf) |
| Every $n\ge3$ | $15/32-1/3200\le q/M\le15/32$ | [Five retained axes, pp. 12–14](studies/paired-tests/docs/Paired-Tests.pdf) |
| Every $n\ge3$ | $\max(0,1/2-13/(8n))\le q/M\le1/2$ | [Branch weights, pp. 2–7](studies/branch-weights/docs/Branch-Weights.pdf) |
| $n\ge25600$ | $1/2-(\lfloor\sqrt{2n/3+400}\rfloor-18)/(8n)\le p\le1/2$ | [Study 09, Theorem 10](studies/paired-tests/docs/Paired-Tests.pdf), analytic |
| $3\le n\le126$ | Every budget up to half | [Study 09, Theorem 1](studies/paired-tests/README.md), analytic |
| Every $n\ge3$ | $0\le p\le15/32$ | [Study 09, Theorem 9](studies/paired-tests/README.md) and [study 05](studies/half-cube/README.md), computer-assisted |
| $3\le n\le277$ and odd dimensions through 341 | Every budget up to half | [Finite support checks and parity](studies/paired-tests/data/coupled.txt), computer-assisted |

**What correlations can do.** Suppose each batch leaves some facet almost untouched, with internal measured density at most $2^{-96}$. Allow arbitrary dependence and let the facet change with the batch. The largest interval ending at half on which this family attains the pair bound has width $\Theta(1/\sqrt n)$ in $p$. [Study 09, pp. 7–11 and 19–22](studies/paired-tests/docs/Paired-Tests.pdf) proves both directions analytically. The explicit upper restriction requires enormous dimensions.

**Open problem.** The first interval left in the combined results is in dimension 278, with $4173267/8896000 < q/M < 23224141993/49461760000$. The full first half in arbitrary dimension remains a conjecture. [Review the argument](docs/REVIEW.md) or [discuss the conjecture](https://github.com/FrankFMY/square-sinks/issues/1).

### Beyond half the edges

- **Every budget.** A finite game and an equivalent determinant formula give an exact characterisation. Full evaluation can be expensive. The approximation $m/(2M)$ is a lower bound with a uniform additive error of order $1/n$. [Derivation, pp. 2–5 and 9](studies/cube-risk/docs/Cube-Risk.pdf)
- **Four omissions.** At $n=6$ and $q=188$, omit a randomly placed four-spoke star with probability 2/3 and a square with probability 1/3. The optimum is 11/864. In dimension nine and above a four-spoke star alone suffices. [Proof and certificates, pp. 10–11](studies/cube-risk/docs/Cube-Risk.pdf)

## Reading order

| Study | Question | Paper | Code and evidence |
| --- | --- | --- | --- |
| 01 · Square Sinks | What does the square profile determine? | [6 pages](paper/Square-Sinks.pdf) | [Decoder and census](experiments/README.md) |
| 02 · Before the Profile | How do adjacent omitted edges change risk? | [7 pages](studies/before-the-profile/docs/Before-the-Profile.pdf) | [Pair counts and certificates](studies/before-the-profile/README.md) |
| 03 · Five-Bit Curve | When does uniform sampling lose? | [10 pages](studies/five-bit-curve/docs/Five-Bit-Curve.pdf) | [Full five-dimensional curve](studies/five-bit-curve/README.md) |
| 04 · Cube Risk | What is the formula for arbitrary dimension and budget? | [12 pages](studies/cube-risk/docs/Cube-Risk.pdf) | [Solver, proofs and tests](studies/cube-risk/README.md) |
| 05 · Half Cube | How far can small projections certify the linear rule? | [8 pages](studies/half-cube/docs/Half-Cube.pdf) | [Projection weights and checks](studies/half-cube/README.md) |
| 06 · Link Counts | Can we work with link counts instead of listing trees? | [6 pages](studies/link-counts/docs/Link-Counts.pdf) | [Rational intervals and verifier](studies/link-counts/README.md) |
| 07 · Branch Weights | Which budgets can be handled without a table, and why can growing projections fail? | [15 pages](studies/branch-weights/docs/Branch-Weights.pdf) | [Analytic bounds and checks](studies/branch-weights/README.md) |
| 08 · White Regions | What if we measure half of each boundary? | [15 pages](studies/white-regions/docs/White-Regions.pdf) | [Proof checks and counterexample for one law](studies/white-regions/README.md) |
| 09 · Paired Tests | Which correlations pass the star test and fail on long branches? | [23 pages](studies/paired-tests/docs/Paired-Tests.pdf) | [Analytic bounds, finite verification and code](studies/paired-tests/README.md) |

**Offline calculators in Russian.** Download the raw HTML file and open it locally with JavaScript enabled.

- [Half-Cube-Lab.html](studies/half-cube/docs/Half-Cube-Lab.html) covers the first half in dimensions 3–360 and has a switch to use analytic proofs alone.
- [Cube-Risk-Lab.html](studies/cube-risk/docs/Cube-Risk-Lab.html) accepts every budget in dimensions 3–30 and distinguishes exact values from bounds.
- [Five-Bit-Lab.html](studies/five-bit-curve/docs/Five-Bit-Lab.html) compares optimal and uniform sampling at every five-dimensional budget.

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

![Two labelled cubes. Reversing the edge from 000 to 001 moves the source and breaks uniformity in direction 3.](docs/two-cubes.png)

Both cubes have the same six square sinks. In the first cube every edge along coordinate 3 points to the same side. Reversing the orange edge destroys that property. The solid vertex is the source. Try the [12-edge example](examples/three_bit.py) to recover all four possibilities from the six observations alone.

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

## Reproduce the results

```sh
make verify
make quick
make paired
make full
```

The integrity check uses SHA-256. The quick checks use Python only. The full run includes the original census, both five-dimensional certificate searches, 35 general games, the projection and link-count certificates, the branch and white-region inequalities, the paired tests, the coupled finite checks and both calculator tests. Use Linux with GNU Make, Python 3.10+, GCC with C++17 and Node.js 18+. Use normal Python with assertions enabled. See the [reproduction guide](docs/REPRODUCE.md) for individual commands and the distinction between discovery and verification.

| Dimension | Labelled USOs | Distinct square lists | Lists with both decomposable and non-decomposable completions | Lists requiring two adaptive queries for decomposability |
| ---: | ---: | ---: | ---: | ---: |
| 3 | 744 | 216 | 48 | 0 |
| 4 | 5,541,744 | 1,594,224 | 425,856 | 61,056 |

The orientation totals are established counts. The finite checks test the arguments on small instances. The general claims rest on the [proofs](paper/Square-Sinks.tex).

## Status and contributions

**Working draft after v0.3 · 31 December 2026 · Research drafts for independent review.** Scientific priority and independent verification of the proofs remain open. References to prior work, counterexamples and reproducible discrepancies are welcome in [Issues](https://github.com/FrankFMY/square-sinks/issues).

[Artem Prianishnikov](https://github.com/FrankFMY) initiated and directed the project, proposed randomised tests and requested repeated checks. OpenAI’s ChatGPT developed the mathematical formulation and proofs, implemented and ran the experiments and prepared the text and figures. The [latest study](studies/paired-tests/README.md) also uses the coupling and potential from a Hermes Agent draft supplied by the project lead. The verification scripts are included so that readers can evaluate the results directly.

For studies 07–09, cite the commit and theorem alongside the [repository metadata](CITATION.cff). The latest tagged snapshot is [v0.3](https://github.com/FrankFMY/square-sinks/releases/tag/v0.3). Earlier snapshots remain available in [v0.1](https://github.com/FrankFMY/square-sinks/releases/tag/v0.1) and [v0.2](https://github.com/FrankFMY/square-sinks/releases/tag/v0.2).

## Licensing

| Material | License |
| --- | --- |
| Source code, including scripts, tests and the code in interactive labs | [MIT](LICENSE) |
| Original research text, reports (including PDFs), figures, tables and project-generated data, where rights apply | [CC BY 4.0](LICENSES/CC-BY-4.0.txt) |

For a lab or a file that generates a report, the license follows each part. Third-party material retains its own terms.

For project material under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), credit Artem Prianishnikov, link to [Square Sinks](https://github.com/FrankFMY/square-sinks) and the license, and indicate any changes. Including the study and commit helps readers find the exact result. See [CITATION.cff](CITATION.cff) for citation details.
