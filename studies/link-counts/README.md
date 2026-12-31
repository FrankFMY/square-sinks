# Counting links in a random projection

> [Study 09](../paired-tests/README.md) updates the calculators and the first-half results. The analytic proof reaches 126. The computer-assisted proof reaches 277 and every odd dimension through 341. The study below retains its historical scope.

**Square Sinks · Study 06 · 31 December 2026 · Research draft**

[Proofs, 6 pages](docs/Link-Counts.pdf) · [Кратко на русском, 2 страницы](docs/Link-Counts-RU.pdf) · [Exact intervals](data/coverage.csv) · [Offline calculator](../half-cube/docs/Half-Cube-Lab.html) · [Open question](../../docs/REVIEW.md)

An unknown orientation of a labelled Boolean cube has exactly one sink in each nonempty face. Choose exactly $q$ distinct edges before seeing any data. Then read their directions and the sinks of all squares. Decide whether each positive-dimensional face has an axis with every arrow pointing the same way. The input is fixed before the random choices. Randomisation is allowed at both stages.

> [Study 07](../branch-weights/README.md) resolves the dimension-80 gap, extends first-half coverage through dimension 95 and updates the calculators. [Study 08](../white-regions/README.md) extends the analytic proof through 114 and the combined result through 119. The paper and the interval data below retain their original scope.

## Results in v0.3

Write $M=n2^{n-1}$, $p=q/M$ and $h=n-1-2np$. The pair of opposite answers differing in only one edge forces worst-case error at least $(1-p)/2$. The proofs identify ranges where this is the exact minimax error.

- **With no finite tables**, for every $n\ge16$, let $K_{\ast}$ be the least odd integer strictly greater than $\lceil\log_2 n\rceil$. Theorem 1 proves equality for $-1\le h\le 2+1/(2K_{\ast})$. This extends the interval ending at half the edges. Page 5 also gives a direct proof on the entire former gap in dimension 50, using one exceptional block out of sixteen.
- **With the certificates** in [study 05](../half-cube/README.md) and this study, all integer budgets up to and including $M/2$ are covered in every dimension from **3 through 79**. The first open interval in our coverage is $473/1024 < p < 134564197/286560736$ at $n=80$. The endpoint fractions describe intervals in $p$. Actual query counts are integers.

The same arguments apply if the condition on faces is tested only from dimension $r$ upward, with $3\le r\le n$. They rely on the tree reduction of [study 04](../cube-risk/docs/Cube-Risk.pdf) and the signed-weight argument of [study 05](../half-cube/docs/Half-Cube.pdf). The upper bound permits an optimal decision rule by finite minimax. Reading the free table of square sinks may take exponential time.

## What changes in the proof

In the reduced tree the positive roots form a connected set. A link is an edge to a negative leaf. After projection, the probability of distinguishing opposite answers depends on how the remaining links are distributed. Lemma 3 counts the links, the occupied sites and the sites carrying at least two links. A balancing argument reduces the worst case for this bound to populations differing by at most one. A short recurrence then computes a sufficient score for each block without generating the trees.

Each interval certificate describes a random batch with fixed cost for every integer budget in the interval. Its performance bound is affine in the variable fraction. Checking the endpoints suffices because the target is affine as well. This replaces a check of exponentially many budgets with two tests per possible number of links. The earlier uniform prefix still requires separate finite projection certificates.

## Verify the results

Use Python 3.10+ with assertions enabled. These commands use the standard library from the directory containing this file. Keep the sibling studies in place.

```sh
python3 code/verify.py
python3 code/stress_links.py
python3 code/check_cli.py
sha256sum -c SHA256SUMS
```

| Check | Expected result | Dependence |
| --- | --- | --- |
| [Schedule verifier](code/verify.py) | [1,418 segments and 202,488 endpoint inequalities](data/check.txt), dimensions 50–100 | Reads the schedules, recomputes scores and compares the entire CSV. Does not call the search. Both use [score.py](code/score.py). |
| [Direct checks](code/stress_links.py) | [1,257 population cases, 5,076 signed examples, 9,985 dimension checks](data/tests.txt) | Enumerates subsets in small populations, tests the facet bound using direct observation cells with seed 31122026 and checks the auxiliary inequalities through dimension 10,000. Reuses tree utilities from study 05. |
| [Command-line checks](code/check_cli.py) | [3,481 boundary cases](data/boundaries.txt) | Tests the Python shortcut in study 04 against historical and current boundaries, including neighbours one edge away, and selected dimensions through 10,000. |

From the repository root, `make coverage` also verifies the earlier projection data, the eight-dimensional example and the first-half calculator. The [reproduction guide](../../docs/REPRODUCE.md) lists the full suite.

## Reading the data

[coverage.csv](data/coverage.csv) gives a dimension, the largest connected offset reached by the stored chain, the corresponding starting fraction of the interval ending at one half, and a flag indicating overlap with the earlier prefix. A flag of zero marks an unresolved region in these results.

[schedules.json](data/schedules.json) maps each dimension to ordered segments of the form `[left, right, [[k, count], ...], v]`. The first two fields are rational endpoints in $h$. The multiplicities sum to a power of two $C$. Choose $\log_2 C$ random split axes inside a uniform facet. Measure them throughout the facet. Randomly assign the blocks their listed numbers $k$ of omitted internal directions. Write $h_0$ for the average of those numbers.

- For `v = -1`, measure a fraction $(h_0-h)/2$ of the edges across the facet cut.
- Otherwise, in one block with $k=v$, omit a fraction $C(h-h_0)$ of one additional direction. No edge across the cut is measured.

All partial choices use a uniform subset of the prescribed integer size. The verifier checks capacity, exact adjacency of the intervals and nonnegative slack for every possible original link count. It makes no claim that the search found the largest possible interval.

## Optional regeneration

In a disposable copy run `python3 code/find.py` to replace the schedules, then `python3 code/verify.py --write-table` to regenerate the CSV. These commands are unnecessary for verification. Both offline tools are already included. Rebuild the first-half tool with `python3 ../half-cube/docs/lab.py` after changing the template. The latest tool computes the intervals directly.

In `docs`, compile [Link-Counts.tex](docs/Link-Counts.tex) twice with XeLaTeX and Latin Modern. Run [brief_ru.py](docs/brief_ru.py) with ReportLab and set PLEX_DIR to a directory containing IBMPlexSans_400Regular.ttf and IBMPlexSans_700Bold.ttf.

Artem Prianishnikov initiated and directed the project, proposed randomised tests and requested the generalisation. OpenAI’s ChatGPT developed the mathematical arguments, implemented and ran the experiments and prepared these materials. Independent review and scientific priority are pending.
