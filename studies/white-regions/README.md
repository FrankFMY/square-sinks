# Sampling across white regions

> [Study 09](../paired-tests/README.md) updates the calculators and the first-half results. The analytic proof reaches 126. The computer-assisted proof reaches 277 and every odd dimension through 341. The study below retains its historical scope.

**Square Sinks · Study 08 · 31 December 2026 · Research draft**

[Proof, 15 pages](docs/White-Regions.pdf) · [Кратко на русском](docs/White-Regions-RU.pdf) · [TeX source](docs/White-Regions.tex) · [Calculator](../half-cube/docs/Half-Cube-Lab.html) · [Review questions](../../docs/REVIEW.md)

Choose exactly $q$ of the $M=n2^{n-1}$ edges before receiving any information about a fixed unique-sink orientation of the labelled cube. Read those directions and the sinks of all squares. The decision asks whether every positive-dimensional face has an axis with all arrows pointing the same way. Sampling and decoding may be randomised. Let $p=q/M$.

## Where the optimal error is half the unread fraction

| Scope | Result | Argument |
| --- | --- | --- |
| Every $n\ge3$ | $0\le p\le7/16$ | Half of each boundary and a degree inequality, pp. 2–5 |
| Every $n\ge3$ | $15/32-1/40000\le p\le15/32$ | A uniform lower estimate for five retained axes, pp. 6–11 |
| Every $n\ge3$ | $\max(0,1/2-13/(8n))\le p\le1/2$ | [Study 07, Theorem 1](../branch-weights/docs/Branch-Weights.pdf) |
| $3\le n\le114$ | Every $0\le p\le1/2$ | All three arguments together and the overlaps on pp. 9–11 |
| $115\le n\le119$ | Every $0\le p\le1/2$ | Adds the [finite prefix certificates](../half-cube/README.md) |

The first four rows use analytic inequalities. They require a few fixed rational comparisons, with no tables of tree shapes, budgets or schedules. The free square data in the model remain exponentially large. The proof uses minimax for the answer rule and gives no efficient general decoder.

## Two sampling laws

In the first law the exterior facet and a few interior subcubes are white. Read exactly half the boundary edges on each axis, including shared boundaries of distinct interior regions. Each exit of a tree component uses a different axis. This gives a product probability for the required observations. The main step bounds the resulting signed score by the maximum degree of the contracted tree. It replaces the equalisation calculation in [study 05](../half-cube/docs/Half-Cube.pdf) on the initial interval through 7/16.

The second law reads whole splits and varies the number of retained directions on different parts of a facet. The projection sizes 5 through 8 keep positive weight. We bound their scores by conditioning on the positive tree edges before drawing links. A small region with eight retained axes bridges an interval left between two other designs. This uses the block identity of [study 07](../branch-weights/docs/Branch-Weights.pdf).

**The obstruction on p. 12 applies only to the first law with a single added region at its maximum budget.** When $4\mid n$, $k\ge24$ and $n\ge32k$, two links per site on a path with extra links at the endpoint defeat this law. The obstruction in study 07 concerns a different class. Neither addresses all possible laws.

## A necessary condition for every law

[Theorem 7, pp. 13–14](docs/White-Regions.pdf) gives a lower bound for any fixed batch law. At a uniformly random vertex, count the measured edges there and at the neighbours reached by unread edges. A test tree with a hub, spokes and negative leaves converts these local statistics into a necessary condition on the best possible error. Independence of the measurements is unnecessary. Corollary 8 applies it to unsuccessful examples at every dyadic limiting density in $(0,1/2]$.

At the dimension-120 budget below, try measuring edges only between vertices of odd parity in the first seven coordinates, trimming one direction to meet the budget. The error exceeds 26.6530% even with the best decoder. A different law has error below 26.520183%. This excludes the parity construction at an unresolved budget.

## Reproduce

Run these commands from the repository root using Python 3.10+ and the standard library, with assertions enabled.

~~~sh
make gates
python3 studies/cube-risk/code/optimal.py 96 1787387346321803456110351519580
python3 studies/cube-risk/code/optimal.py 120 37454594446814540087197521292106693345
~~~

The first budget now has exact error about 26.50%. For the second, study 09 now proves the exact pair bound of approximately 26.518579%. It lay inside the first gap in study 08, $7213/15360 < p < 1442797/3072000$. The entire first half in arbitrary dimension remains an [open question](https://github.com/FrankFMY/square-sinks/issues/1).

- [check.py](code/check.py) uses exact arithmetic for convex supporting lines, endpoints and the obstruction. It reads no input files.
- [stress.py](code/stress.py) checks 5,000 signed degree examples, 500 projection identities and 500 tests of touching subcubes. Another 120 small tests compare the neighbourhood inequality with direct permutations of the test axes. It uses seed 88034. These diagnostics are separate from the proof.
- [optimal.py](../cube-risk/code/optimal.py) exposes the closed density intervals as `first_half_bands(n, analytic_only=True)`. The default includes the computer-assisted prefix. The HTML calculator has a matching switch.
- In `docs`, compile [White-Regions.tex](docs/White-Regions.tex) twice with XeLaTeX and Latin Modern. Run [brief_ru.py](docs/brief_ru.py) with ReportLab and set PLEX_DIR to a directory with IBMPlexSans_400Regular.ttf and IBMPlexSans_700Bold.ttf.

## Status

Independent review and scientific priority checks remain open. Artem Prianishnikov directed the investigation, proposed randomised tests and requested a change of strategy in light of Theorem 8. OpenAI’s ChatGPT developed the arguments, implemented and ran the checks and prepared the documents.
