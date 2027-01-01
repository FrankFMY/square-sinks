# Square Sinks

**Author** · [Artem Prianishnikov](https://github.com/FrankFMY)  ·  [Method and tools](README.md#method-and-tools)

**Query timing and decomposability of unique-sink orientations**

[Overview · 5-page PDF](paper/Query-Timing.pdf) · [Proofs](#reading-order) · [Reproduce](#reproduce-the-results) · [Open problems](docs/REVIEW.md) · [По-русски](docs/README.ru.md)

An unknown orientation of a Boolean cube has exactly one sink in each nonempty face. Suppose the sinks of all labelled squares are supplied for free. How many edge directions must we read to decide whether every positive-dimensional face has an axis along which all its arrows agree?

![Two orientations with the same six square sinks. Reversing the orange edge changes whether the cube has a uniformly directed coordinate.](docs/two-cubes.png)

*The smallest example.* Both cubes have the same square sinks. The single reversed edge between 000 and 001 changes the answer. [Run the example](examples/three_bit.py) · [Reconstruction theorem](paper/Square-Sinks.pdf)

## The cost of choosing a batch early

In dimension five there are 80 edges. The following are the **minimum budgets for worst-case error at most 20%**. The input is fixed before sampling. The profile is exact, realisable and exponentially large. Only extra edge readings count.

| When the batch is chosen | Edges | Evidence |
| --- | ---: | --- |
| After seeing the profile | **3** | [Study 01, Theorems 4–5](paper/Square-Sinks.pdf) |
| Before the profile, optimised random batch | **48** | [All 81 rational values](studies/five-bit-curve/data/curve.csv) |
| Before the profile, uniform random batch | **53** | [Study 03, uniform sampling](studies/five-bit-curve/docs/Five-Bit-Curve.pdf) |

## Where the exact answer is known

Let $M=n2^{n-1}$, let $q$ count edges selected before the profile arrives and write $p=q/M$. A pair of inputs differing in one edge gives the following lower bound on minimax error.

$$R_n(q)\ge \frac{M-q}{2M}.$$

**Does equality hold for every budget through half the edges in every dimension $n\ge3$?** The general case is open. The table separates two kinds of evidence for the full first half.

| Evidence for equality at every integer budget up to half | Dimensions | Where to check |
| --- | --- | --- |
| Analytic argument | 3–126 | [Study 09, pp. 12–15](studies/paired-tests/docs/Paired-Tests.pdf) |
| Analytic arguments with finite certificates | 3–277, also odd dimensions through 341 | [Study 09, Theorem 9](studies/paired-tests/README.md) · [Certificate](studies/paired-tests/data/coupled.txt) |

For **all** dimensions from three onward, the combined arguments cover $0\le p\le15/32$ and a separate interval ending at one half. The first unresolved interval in this analysis occurs in dimension **278**. [All ranges and examples](docs/RESULTS.md) · [Precise gap and review questions](docs/REVIEW.md) · [Discuss the conjecture](https://github.com/FrankFMY/square-sinks/issues/1)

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

## Reproduce the results

```sh
make verify
make quick
python3 paper/curve.py --check
```

The integrity check uses SHA-256. The quick checks use Python only. The last command checks the overview against the archived five-dimensional table. Run `make paired` for the latest certificates or `make full JOBS=2` for the complete suite. The full run includes the original census, both five-dimensional certificate searches, 35 general games, the projection and link-count certificates, the branch and white-region inequalities, the paired tests, the coupled finite checks and both calculator tests. Use Linux with GNU Make, Python 3.10+, GCC with C++17 and Node.js 18+. Use normal Python with assertions enabled. See the [reproduction guide](docs/REPRODUCE.md) for individual commands and the distinction between discovery and verification.

| Dimension | Labelled USOs | Distinct square lists | Lists with both decomposable and non-decomposable completions | Lists requiring two adaptive queries for decomposability |
| ---: | ---: | ---: | ---: | ---: |
| 3 | 744 | 216 | 48 | 0 |
| 4 | 5,541,744 | 1,594,224 | 425,856 | 61,056 |

The orientation totals are established counts. The finite checks test the arguments on small instances. The table refers to [the reconstruction paper](paper/Square-Sinks.tex). The other results rely on the arguments and certificates linked above.

## Status and citation

**Working papers awaiting independent review.** The English overview is dated 1 January 2027. The underlying papers retain their own dates. No claim of scientific priority is made. References to prior work, counterexamples and reproducible discrepancies are welcome in [Issues](https://github.com/FrankFMY/square-sinks/issues).

[BibTeX for the overview](paper/references.bib) · [Typesetting and figures](paper/README.md) · [Version history](CHANGELOG.md)

For the original papers, cite the study, commit and theorem alongside the [repository metadata](CITATION.cff). The latest tagged snapshot is [v0.3](https://github.com/FrankFMY/square-sinks/releases/tag/v0.3). Earlier snapshots remain available in [v0.1](https://github.com/FrankFMY/square-sinks/releases/tag/v0.1) and [v0.2](https://github.com/FrankFMY/square-sinks/releases/tag/v0.2).

## Method and tools

Artem Prianishnikov directed the research and takes responsibility for all claims. He used ChatGPT to develop and draft proofs, write and run code, and prepare the text and figures. [Study 09](studies/paired-tests/README.md#provenance) also draws on a Hermes Agent draft for the coupling, supporting lines and potential.

`make verify` checks file hashes. `make full` runs the [computational tests](docs/REPRODUCE.md), including finite certificates. The general proofs require mathematical review.

## Licensing

| Material | License |
| --- | --- |
| Source code, including scripts, tests and the code in interactive labs | [MIT](LICENSE) |
| Original research text, reports (including PDFs), figures, tables and project-generated data, where rights apply | [CC BY 4.0](LICENSES/CC-BY-4.0.txt) |

For a lab or a file that generates a report, the license follows each part. Third-party material retains its own terms.

For project material under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), credit Artem Prianishnikov, link to [Square Sinks](https://github.com/FrankFMY/square-sinks) and the license, and indicate any changes. Including the study and commit helps readers find the exact result. See [CITATION.cff](CITATION.cff) for citation details.
