# Weighted branches in a random projection

> [Study 09](../paired-tests/README.md) updates the calculators and the first-half results. The analytic proof reaches 126. The computer-assisted proof reaches 277 and every odd dimension through 341. The study below retains its historical scope.

**Square Sinks · Study 07 · 31 December 2026 · Research draft**

[Proof, 15 pages](docs/Branch-Weights.pdf) · [Кратко на русском](docs/Branch-Weights-RU.pdf) · [Source](docs/Branch-Weights.tex) · [Offline calculator](../half-cube/docs/Half-Cube-Lab.html) · [Review questions](../../docs/REVIEW.md)

How accurately can we test decomposability when we must choose the measurements before seeing the free square profile? Let $M=n2^{n-1}$, let $q$ count measured edges and put $p=q/M$. Two opposite answers can differ on just one edge. The least frequently queried edge is missed with probability at least $1-p$, giving the lower bound $(1-p)/2$ on the worst-case error.

> [Study 08](../white-regions/README.md) supersedes the coverage below. It reaches 114 analytically and 119 using the earlier prefix. This note retains the original results of study 07.

## Where the lower bound is attained

| Dimension | Interval in $p$ | Proof |
| --- | --- | --- |
| Every $n\ge3$ | $\max(0,1/2-13/(8n))\le p\le1/2$ | Theorem 1, pp. 2–7 |
| $3\le n\le95$ | $473/1024\le p\le1/2$ | Theorem 2, pp. 8–11 |
| $96\le n\le140$ | $473/1024\le p\le(2983n+1300)/(6400n)$ | Single special block, p. 11 |

All three arguments are analytic. The small constants in the second proof follow from convexity and adjacent differences of binomial sums. No input tables or searches over dimension, tree shapes, schedules or budgets are needed. The free square profile remains part of the mathematical problem.

Combining these results with the [finite projection certificates](../half-cube/README.md) for the initial interval gives **every integer budget in the first half through dimension 95**. This combined statement retains a computer-assisted part. The first open interval in the combined coverage starts above $71917/153600$ in dimension 96. The two sides of that gap come from different arguments.

## Why the order of the argument matters

A mixed square profile reduces to a tree of possible roots. Project onto a random subset of axes. Fix the surviving positive edges **before** drawing the links to negative leaves. This fixes the branch masses. A weighted inequality at each site now accounts for the dependencies among the links, including when some masses are negative. Counting only the retained links discards this information.

Different parts of a random facet can use different numbers of split axes. A path in the tree never repeats an axis, so after measuring a split no observation component can straddle it. This makes the expectation a volume-weighted average even when neighbouring blocks have different depths. The construction spends the exact number of queries on every run.

## A limitation of this approach

At any limiting density $p<1/2$, the block designs defined on page 6 fail if the volume fraction using at most $c$ retained axes vanishes for every fixed $c$. Theorem 8 uses a positive path with many negative leaves at one endpoint. A count of occupied sites on a random subsequence bounds the probability that this endpoint is in a clean component. The bound holds even if the answer rule is optimal. Equation (5) gives a finite example at dimension one million and density 47% when every block retains at least 10,000 axes. It does not exclude other sampling laws or disprove the conjecture. This is a restriction on a wider family than the single-facet example in study 05.

## Verify the calculations

From the repository root, use Python 3.10+ and the standard library.

~~~sh
make branches
python3 studies/cube-risk/code/optimal.py 80 22486020244832102649534873
python3 studies/cube-risk/code/optimal.py 96 1787387346321803456110351519580
~~~

The first example has exact error about 26.75%. For the second, study 07 gave an interval of about 26.50% to 26.59%. The updated calculator now gives an exact value near 26.50%.

- [check.py](code/check.py) verifies the rational inequalities, adjacent slopes, overlap margins and integral query count for the example on page 15. It also checks the finite obstruction on page 14. It reads no stored certificates.
- [stress.py](code/stress.py) independently builds 5,000 local examples, 2,000 signed trees with unequal block depths and 1,000 path examples using seed 31072026. These checks can expose mistakes. They do not prove the general statements.
- [Reproduction guide](../../docs/REPRODUCE.md) covers the earlier studies, calculators and full test suite.

In the docs directory compile [Branch-Weights.tex](docs/Branch-Weights.tex) twice with XeLaTeX and Latin Modern. Run [brief_ru.py](docs/brief_ru.py) with ReportLab. Set PLEX_DIR to a directory containing IBMPlexSans_400Regular.ttf and IBMPlexSans_700Bold.ttf.

Artem Prianishnikov initiated and directed the project, proposed randomised tests and requested the generalisation. OpenAI’s ChatGPT developed the mathematical arguments, implemented and ran the checks and prepared the materials. Independent verification and scientific priority remain open.
