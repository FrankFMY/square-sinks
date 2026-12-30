# Square Sinks

**How much does it cost to choose measurements before you know what to look for?**

[Русский обзор](docs/README.ru.md) · [Main paper](studies/cube-risk/docs/Cube-Risk.pdf) · [Reproduce the results](#reproduce-the-results) · [Review questions](docs/REVIEW.md) · [Version history](CHANGELOG.md)

Suppose an unknown orientation of a Boolean cube has exactly one sink in each face. You will be given the sinks of all labelled squares for free. You can also measure the directions of a limited number of edges. Can you decide whether every face of positive dimension has an axis along which all its arrows agree?

The order of information matters. On a five-dimensional cube with 80 edges, the following budgets guarantee the same worst-case error of at most 20%.

| When you pick the edges | Minimum number of measurements | Evidence |
| --- | ---: | --- |
| After seeing the square sinks | **3** | [Reconstruction and decision, pp. 4–5](paper/Square-Sinks.pdf) |
| Before seeing them, with an optimised random batch | **48** | [All 81 budgets](studies/five-bit-curve/data/curve.csv) |
| Before seeing them, with a uniformly random batch | **53** | [Uniformity criterion](studies/five-bit-curve/docs/Five-Bit-Curve.pdf) |

The cube is fixed before the algorithm draws its random choices. The square data are exact and promised to come from a valid orientation. These assumptions matter because the free table is exponentially large.

## Results in v0.2

For edges chosen **before** the square data, let $M=n2^{n-1}$, $q$ be the number of measured edges and $m=M-q$. The error $R_n(q)$ is the smallest possible worst-case error when deciding decomposability.

- **Half the edges.** For every $n\ge 3$, the optimum is $R_n(M/2)=1/4$. Choose a random facet, measure all its internal edges and half of its crossing edges. [Proof, pp. 6–7](studies/cube-risk/docs/Cube-Risk.pdf)
- **Every budget.** A finite game and an equivalent determinant formula give an exact characterisation. Full evaluation can be expensive. The approximation $m/(2M)$ is a lower bound with a uniform additive error of order $1/n$. [Derivation, pp. 2–5 and 9](studies/cube-risk/docs/Cube-Risk.pdf)
- **Four omissions.** At $n=6$ and $q=188$, omit a randomly placed four-spoke star with probability 2/3 and a square with probability 1/3. The optimum is 11/864. In dimension nine and above a four-spoke star alone suffices. [Proof and certificates, pp. 10–11](studies/cube-risk/docs/Cube-Risk.pdf)

The claim that $R_n(q)=m/(2M)$ for **every** $q\le M/2$ remains a conjecture in general. The first interval left open by the current certificates is $n=8$, $293\le q\le447$. [What would settle it?](docs/REVIEW.md)

## Reading order

| Study | Question | Paper | Code and evidence |
| --- | --- | --- | --- |
| 01 · Square Sinks | What does the square profile determine? | [6 pages](paper/Square-Sinks.pdf) | [Decoder and census](experiments/README.md) |
| 02 · Before the Profile | How do adjacent omitted edges change risk? | [7 pages](studies/before-the-profile/docs/Before-the-Profile.pdf) | [Pair counts and certificates](studies/before-the-profile/README.md) |
| 03 · Five-Bit Curve | When does uniform sampling lose? | [10 pages](studies/five-bit-curve/docs/Five-Bit-Curve.pdf) | [Full five-dimensional curve](studies/five-bit-curve/README.md) |
| 04 · Cube Risk | What is the formula for arbitrary dimension and budget? | [12 pages](studies/cube-risk/docs/Cube-Risk.pdf) | [Solver, proofs and tests](studies/cube-risk/README.md) |

**Offline calculators in Russian.** Save [Cube-Risk-Lab.html](studies/cube-risk/docs/Cube-Risk-Lab.html) or [Five-Bit-Lab.html](studies/five-bit-curve/docs/Five-Bit-Lab.html) using the raw download button and open the file in a browser with JavaScript enabled. The first distinguishes certified intervals from exact results. The second compares the optimal and uniform curves for all five-dimensional budgets.

## Try two budgets

Use Python 3.10+ and the standard library from the repository root.

```sh
python3 studies/cube-risk/code/optimal.py 6 188
python3 studies/cube-risk/code/optimal.py 8 301
```

The first answer is exactly **11/864**. The second is bounded by **723/2048** and **23859/64640**. To reconstruct the six-dimensional game from scratch, run `python3 studies/cube-risk/code/solve.py 6 4`. Its second argument counts *omitted* edges.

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
make full
```

The integrity check uses SHA-256. The quick checks use Python only. The full run includes the original census, both five-dimensional certificate searches, all 35 new games, and the calculator comparison. Use Linux with GNU Make, Python 3.10+, GCC with C++17 and Node.js 18+. Use normal Python with assertions enabled. See the [reproduction guide](docs/REPRODUCE.md) for individual commands and the distinction between discovery and verification.

| Dimension | Labelled USOs | Distinct square lists | Lists with both decomposable and non-decomposable completions | Lists requiring two adaptive queries for decomposability |
| ---: | ---: | ---: | ---: | ---: |
| 3 | 744 | 216 | 48 | 0 |
| 4 | 5,541,744 | 1,594,224 | 425,856 | 61,056 |

The orientation totals are established counts. The finite checks test the arguments on small instances. The general claims rest on the [proofs](paper/Square-Sinks.tex).

## Status and contributions

**v0.2 · 30 December 2026 · Research drafts for independent review.** Scientific priority and independent verification of the proofs remain open. References to prior work, counterexamples and reproducible discrepancies are welcome in [Issues](https://github.com/FrankFMY/square-sinks/issues).

[Artem Prianishnikov](https://github.com/FrankFMY) initiated and directed the project, proposed randomised tests and requested repeated checks. OpenAI’s ChatGPT developed the mathematical formulation and proofs, implemented and ran the experiments and prepared the text and figures. The verification scripts are included so that readers can evaluate the results directly.

For citation metadata see [CITATION.cff](CITATION.cff). The [original release](https://github.com/FrankFMY/square-sinks/releases/tag/v0.1) preserves the initial study.
