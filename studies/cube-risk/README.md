# Optimal error on cube orientations

> [Study 09](../paired-tests/README.md) updates the calculators and the first-half results. The analytic proof reaches 126. The computer-assisted proof reaches 277 and every odd dimension through 341. The study below retains its historical scope.

**Square Sinks · 30 December 2026 · Research draft for independent review**

How well can we decide whether a unique-sink orientation of a labelled Boolean cube is decomposable? A batch of exactly q distinct edge queries is chosen before seeing any data. The directions on those edges and the sinks of all squares are then supplied. The input is fixed before the random choices. Both the choice of edges and the decision may be randomised.

- [Research note and proofs](docs/Cube-Risk.pdf) · 12 pages
- [Краткое объяснение на русском](docs/Cube-Risk-RU.pdf) · 2 страницы
- [Калькулятор](docs/Cube-Risk-Lab.html) · сохраните HTML и откройте в современном браузере с JavaScript. Он работает локально без подключения к сети.
- [Exact games](data/games.csv) · [designs and dual witnesses](data/games.json) · [prefix constructions](data/prefix.csv) · [five-dimensional curve](data/q5.csv)
- [Earlier project release](https://github.com/FrankFMY/square-sinks/releases/tag/v0.1) · the order of information differs from the earlier query model

> **Historical v0.3 update.** The original PDF records the results of study 04. The [next study](../half-cube/README.md) and [link-count bounds](../link-counts/README.md) extend the exact first half through dimension 79. [Study 07](../branch-weights/README.md) extends coverage through dimension 95. [Study 08](../white-regions/README.md) gives analytic coverage through 114 and combined coverage through 119. The Python shortcut uses rational formulas and no longer needs the sibling data to resolve the first half.

## Main results of the original note

For n at least three, let N = 2ⁿ, M = nN/2, m = M − q, and δ = m/M. In smaller dimensions every promised input is decomposable.

1. Pages 2–5 reduce the exact minimax error to a finite matrix of connected tree counts. The optimum is rational and has a finite determinant formula. No enumeration of all cube orientations is needed. The number of rows and columns can still be prohibitive.
2. Pages 6–7 give two intervals on which the risk equals δ/2 in every dimension. These are q at most nM/[4(n−1)] and (n−1)N/4 ≤ q ≤ M/2. Certificates close the gap between them through dimension seven. In particular the midpoint error is always 1/4 for n ≥ 3.
3. Pages 8–10 give an exact sparse formula, two-sided bounds and the exact answer with up to four omitted edges in every dimension. In particular for m = 4 a uniformly placed four-spoke star is optimal once n ≥ 9. On page 11 a different design gives 11/864 at n = 6 and q = 188.
4. For every budget the gap above δ/2 is at most (floor(2N/3) + n − 2)/(4nN). The guarantee is absolute. With just one omitted edge the ratio to that approximation approaches two.

The linear rule across the first half remains a conjecture in arbitrary dimension. The general finite game is exact even in the remaining gaps. No elementary expression for all budgets is claimed.

## Run a calculation

Use Python 3.10+ without optimisation flags. The core calculation uses the standard library only. Start in the directory containing this file.

```sh
python3 code/optimal.py 6 188
python3 code/optimal.py 8 301
python3 code/optimal.py 10 5116
python3 code/solve.py 6 4
```

The first three commands take **n and q measured edges**. They print 11/864, 723/2048, and 91/168960, respectively. Without an applicable theorem or certificate, the default reports exact rational bounds. Adding `--enumerate` to optimal.py invokes the full game if necessary. Its labelled-mask fallback may require astronomical time and memory.

The last command takes **n and m omitted edges**. It solves the finite game and prints representative omission patterns, their weights, and dual priors. For other thresholds use `--r` with 3 ≤ r ≤ n. The default r is 3. The connected-block method generates every moment column when m ≤ n. For m > n it can produce a relaxation. The solver checks explicit packings for the entire selected support before returning a value. If this fails it stops. For tiny examples `--brute` gives the full labelled column set.

## Reproduce the results

Every command below checks exact values. None needs network access. The four-omission verifier uses only rational arithmetic. The independent small determinant check and the dimension-five branch searches may take a few minutes.

| Command | Scope |
|---|---|
| `python3 code/faces.py` | All 165 reduced trees in dimensions 3 through 8. Checks 1,161 constructed orientations and 5,338,683 faces, including the square profiles. |
| `python3 code/check_ranges.py` | Interval, prefix-bound and dimension-four checks. Covers 45,062 dimension-budget pairs and 73,232 labelled face placements. |
| `python3 code/bands.py` | Both endpoints of the facet interval via tree counts. Certifies the 90 intervening budgets in dimensions 4 through 7 by deterministic prefix masks and uniform symmetry. |
| `python3 code/signed.py` | Direct cell sums and tree inequalities for 29,334 nonzero signed measures with weights in {−1, 0, 1} on trees with 2 to 7 vertices. |
| `python3 code/four.py` | The 4,357 active components for dimensions 9 through 15. Checks the three exceptional allocations explicitly and tests the sparse criterion at 16 and 17. |
| `python3 code/stress.py` | The six-dimensional example and 4,367 randomly generated admissible trees for the sparse rule. Fixed seed 30122026. |
| `python3 code/series.py` | Generates 35 rational games from scratch. Compares every output field with games.csv and games.json. |
| `python3 code/corners.py` | Cross-checks prior rays with signed cofactors through dimension five, evaluates the determinant expression for eight small cases, and compares with labelled masks for four cases. |
| `python3 code/q5_audit.py --jobs 3` | Re-evaluates all 81 earlier values with the general rows. Repeats 25 integer lower-bound searches over 1,228,158 core representatives each. Requires a C++17 compiler with GCC-style builtins. Set CXX to select the compiler. |
| `python3 code/q5_audit.py --quick` | Short audit that skips the 25 universal lower-bound searches. |
| `python3 code/check_lab.py` | Uses Node.js 18+ to compare the calculator with Python at 50,190 points. Checks the exact fractions and the result type. |

To check file integrity run `sha256sum -c SHA256SUMS` before rebuilding. The scripts faces.py, check_ranges.py, bands.py and series.py accept `--write` for deliberate table regeneration. Their normal mode compares against the packaged data.

## Reading the certificates

- An edge is [u, i] with bit i clear in u. Its other endpoint is u XOR 2ⁱ. A design always applies a uniform coordinate permutation and a uniform XOR translation after drawing a listed pattern.
- In games.json a tree name lists the parent of each successive positive site after the root, followed by a vertical bar and the attached leaf counts of all sites. A ray gives per-vertex weights by automorphism class, ordered by first occurrence, with positive sites first and leaves grouped by parent. Normalise using the multiplicity of each class.
- In prefix.csv the lex order is ascending lower endpoint followed by axis, starting from axis zero. The facet order first takes edges within the lower facet of the highest bit. All budgets that use it fit in this facet.
- The earlier [Five-Bit Curve study](../five-bit-curve/README.md) supplies the five-dimensional inputs. Those results enter only as supplied designs, multipliers and comparison values in q5-seeds.json and q5.csv. Masks there use an integer at each vertex with one bit for each omitted direction. The general verifier derives the upper risks without using earlier decision probabilities. This is a certificate audit. The independent 35-game series imports no earlier results. The extra columns of q5.csv describe the prior study. Here the audit concerns the minimax column.
- The shortcut script is for decomposability. The general matrix solver also supports the relaxed face threshold from the paper. All guarantees assume promised exact square-sink data, noiseless probes and a precommitted batch.

## Reading copies and provenance

The documents and HTML are included. To rebuild them, work in docs. Run `python3 patterns.py` with ReportLab and its bundled Vera fonts, then run `xelatex Cube-Risk.tex` twice with Latin Modern and the packages named in the preamble. For the Russian brief set PLEX_DIR to a directory with IBMPlexSans_400Regular.ttf and IBMPlexSans_700Bold.ttf and run `python3 brief_ru.py`. Run `python3 calculator.py` to embed the verified data in the offline calculator.

Artem Prianishnikov initiated and directed the project and proposed randomised testing. OpenAI’s ChatGPT developed the mathematical formulation and proofs, implemented and ran the experiments and prepared the text and visualisations. Numerical optimisation helped locate three exceptional allocations. Their final probabilities are verified as exact fractions. The manuscript is a draft with no claim of independent peer review or scientific priority. The result concerns this discrete model alone.
