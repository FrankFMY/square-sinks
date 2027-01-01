# Reproduction guide

Use the repository root and a clean copy of the current main branch. The reference environment used Linux, Python 3.12, GCC 14 with C++17, GNU Make and Node.js 24. The numerical checks use the Python standard library. Run with assertions enabled. Keep at least 1 GB of available memory for the larger enumerations. Using more workers can increase memory use.

## Overview figure and table

Run `python3 paper/curve.py --check` to verify the plotted inputs, the 3, 48 and 53 query thresholds and all 81 rows against the archived five-dimensional table. This transcription check is separate from checking the proof certificates. Rebuild the [overview](../paper/README.md) with `make overview` in a fresh copy. The `make paper` target continues to build the original reconstruction paper.

## First checks

```sh
make verify
make quick
python3 studies/cube-risk/code/optimal.py 5 48
python3 studies/cube-risk/code/optimal.py 6 188
python3 studies/cube-risk/code/optimal.py 8 301
python3 studies/cube-risk/code/optimal.py 80 22486020244832102649534873
python3 studies/cube-risk/code/optimal.py 96 1787387346321803456110351519580
python3 studies/cube-risk/code/optimal.py 120 37454594446814540087197521292106693345
```

The first three answers are exactly 1/5, 11/864 and 723/2048. The fourth is now exact at approximately 26.75%. The fifth is exact at approximately 26.50%. The sixth is exact at approximately 26.518579%. The default program gives a certified interval when no applicable shortcut or stored certificate yields an exact value. The optional full enumeration can be extremely large.

## Full run

```sh
make full JOBS=2
```

The targets run sequentially under ordinary Make. JOBS controls the number of workers in the dimension-five branch searches. Set it to 1 if resources are limited. The slower checks can run for several minutes. Each study has its own instructions for rebuilding the reading copies.

| Target | What it checks | Inputs and limitations |
| --- | --- | --- |
| `make verify` | SHA-256 integrity of all distributed files except the root manifest itself | Run before regenerating files. |
| `make quick` | Example, quick certificate passes, signed masses, four omissions and seeded tests | Omits the large C++ enumerations and full game generation. |
| `make test` | [Original study](../experiments/README.md), census and stress checks | Compares generated counts with the stored rows. |
| `make pairs` | [Study 02](../studies/before-the-profile/README.md), including 24,040,016 sets of five omitted edges | The large count is for edge sets. The four-dimensional census is separate. |
| `make five` | [Study 03](../studies/five-bit-curve/README.md), rational strategies, 26 integer searches and criterion checks | Reads designs and dual data. One search addresses the number of pattern orbits. |
| `make risk` | [Study 04](../studies/cube-risk/README.md), 35 games from scratch, determinants on small cases, face tests, interval and sparse checks, five-dimensional audit | The audit uses earlier design weights and lower multipliers. It reconstructs risks without earlier decision probabilities and repeats 25 lower searches. |
| `make lab` | Exact outputs of the general HTML calculator against Python in 50,190 cases | Requires Node.js 18+ as `node`. Checks the arithmetic and status labels. |
| `make half` | [Study 05](../studies/half-cube/README.md), 23 projection certificates, block intervals, two obstructions, small direct checks, the eight-dimensional game and 11,534 calculator cases | Uses stored weights. The exact verifier recomputes capacities. The game regenerates its rows from scratch. The JavaScript test uses a lightweight DOM stub. |
| `make links` | [Study 06](../studies/link-counts/README.md), 1,418 rational segments, 202,488 endpoint inequalities, direct checks and 3,481 integer boundary tests | The verifier and discovery script share the score function. The verifier never calls the search. |
| `make branches` | [Study 07](../studies/branch-weights/README.md), rational inequalities, supporting lines, 5,000 local examples, 2,000 block tests and 1,000 path examples | Requires only Python. The three seeded tests are diagnostics. |
| `make gates` | [Study 08](../studies/white-regions/README.md), supporting lines, overlaps, the two obstructions and 6,120 diagnostics | Python standard library. The two programs read no stored witnesses. |
| `make paired` | [Study 09](../studies/paired-tests/README.md), all 1,908 finite support inequalities, interval joins, scalar bounds, two layer examples and seeded tests | Python standard library. The support calculation regenerates the signed vertices. |
| `make coverage` | `make half`, `make links`, `make branches`, `make gates` and `make paired` | Checks studies 05–09 together. |
| `make full` | Integrity, original tests, studies 02–09 and calculator comparisons | Does not run the optional witness searches, typeset PDFs or visually render web pages. |

The five-dimensional audit and the earlier verifier share integer-search source code. Agreement between them does not amount to independent peer review. The 35 games from scratch do not read previously computed risks.

## Following the proof across the studies

- [Study 04](../studies/cube-risk/docs/Cube-Risk.pdf) gives the finite game and the tree realisation used in lower bounds.
- [Study 05](../studies/half-cube/docs/Half-Cube.pdf) proves the common prefix and upper band. Its [compressed weights](../studies/half-cube/data/covers.json.gz) cover 3,380 mask–tree pairs. Verification uses integer arithmetic. Only optional regeneration of the projection weights needs NumPy and SciPy.
- [Study 06](../studies/link-counts/docs/Link-Counts.pdf) supplies the analytic extension and the [chain of intervals](../studies/link-counts/data/coverage.csv) for dimensions 50–100. The data remain available for reproducing historical boundaries.
- [Study 07](../studies/branch-weights/docs/Branch-Weights.pdf) gives the analytic upper interval for all dimensions, the overlap with the finite prefix through dimension 95 and the extended prefix through dimension 140. Theorem 8 is a separate limitation on a class of designs. Neither study 07 script reads certificate data.
- [Study 08](../studies/white-regions/docs/White-Regions.pdf) removes the finite prefix through dimension 114 and covers dimensions 115–119 with it.
- [Study 09](../studies/paired-tests/docs/Paired-Tests.pdf) extends the analytic first half through 126, the combined result through 277 and odd dimensions through 341. Both calculators derive their intervals from rational formulas. The first-half HTML test compares both modes to Python at the integer boundaries. Rebuild the offline page with `python3 studies/half-cube/docs/lab.py`.

From the root, `python3 studies/cube-risk/docs/calculator.py` and `python3 studies/half-cube/docs/lab.py` regenerate the two updated HTML files. Both calculator tests require Node.js 18+ as `node`.

## Reading solver output

For the smaller solver the second argument is the number of **omitted** edges. For the front end it is the number of **measured** edges.

```sh
python3 studies/cube-risk/code/solve.py 6 4
python3 studies/cube-risk/code/optimal.py 6 188
```

Both concern the same instance because the six-dimensional cube has 192 edges. The former gives the rational game certificate. Representative masks are randomised over cube symmetries. The [certificate guide](../studies/cube-risk/README.md#reading-the-certificates) defines the encoding.

For reproducible reports, include the tag, operating system, compiler and Python versions, the exact command, and the smallest differing output. The [review questions](REVIEW.md) identify current proof and prior-art checks.
