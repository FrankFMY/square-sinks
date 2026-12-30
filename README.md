# Square Sinks

**How much of an oriented cube can you recover from the sink of every square?**

[Research note · 6 pages](paper/Square-Sinks.pdf) · [Объяснение на русском](paper/One-Bit-RU.pdf) · [Русский README](docs/README.ru.md) · [Experiments and data](experiments/README.md)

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

Use Python 3.10+ and a C++17 compiler such as GCC on Linux. No downloads or third-party Python packages are needed for the computations.

```sh
python3 experiments/reproduce.py
python3 experiments/stress.py
```

The first command rebuilds the labelled census, compares every row and runs the small cases. The second compares the tree decoder with a direct search on 300 seeded examples in dimensions 4–6. See the [methods and column definitions](experiments/README.md) and [raw counts](experiments/census.csv).

| Dimension | Labelled USOs | Distinct square lists | Lists with both decomposable and non-decomposable completions | Lists requiring two adaptive queries for decomposability |
| ---: | ---: | ---: | ---: | ---: |
| 3 | 744 | 216 | 48 | 0 |
| 4 | 5,541,744 | 1,594,224 | 425,856 | 61,056 |

The orientation totals are established counts. The finite checks test the arguments on small instances. The general claims rest on the [proofs](paper/Square-Sinks.tex).

## Review draft 0.1 · 30 December 2026

Independent human review and a check for prior results are pending. No claim of priority is made. Two questions would be particularly useful in an issue or a reply.

- Is the tree of completions in Theorem 1 known under another description, for example through edge flips or partial USOs?
- Can the induction in Theorem 4 fail when the receiving facet intersects the tree? A counterexample should include the dimension, threshold and edge directions.

[Artem Prianishnikov](https://github.com/FrankFMY) initiated and directed the project, proposed randomised tests and requested repeated checks. He used OpenAI’s ChatGPT to formulate the mathematical problem, develop the proofs, write and run the code, and prepare the figures and text.
