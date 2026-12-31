# Questions for independent review

Each link points to a specific claim that can be checked separately. Corrections, references and small counterexamples are welcome as [GitHub issues](https://github.com/FrankFMY/square-sinks/issues). Please identify the release, page or command and provide enough data to reproduce a discrepancy.

## 1. Can the two proved intervals be joined?

Fix a dimension n ≥ 3. Let M = n · 2ⁿ⁻¹ be the number of cube edges. The unknown unique-sink orientation is fixed first. The algorithm chooses a random batch of exactly q distinct edges **before** receiving any observations. It then gets those edge directions and the sinks of all labelled squares for free. It decides decomposability, allowing a randomised answer.

**Conjecture.** The minimax error equals (M − q)/(2M) for every integer q between 0 and M/2.

The former dimension-eight and dimension-80 gaps are resolved. [Study 07](../studies/branch-weights/docs/Branch-Weights.pdf) reaches the interval from $473/1024$ to $1/2$ analytically through dimension 95 and extends the interval near one half for all $n\ge3$. The [projection certificates](../studies/half-cube/README.md) still give the earlier prefix. The combined result for every budget through dimension 95 therefore has a computer-assisted part.

The first remaining gap in the reported ranges is at $n=96$ and $71917/153600 < q/M < 17431949333/36878459072$. The left endpoint comes from study 07, page 11. The right endpoint comes from the [study 06 schedule](../studies/link-counts/data/coverage.csv). At $q=1787387346321803456110351519580$, about 47% of the edges, we obtain an interval from about 26.50% to 26.59% by ignoring observations beyond the extended prefix for the upper bound.

Four points are especially useful for review.

1. In [study 07, pp. 3–5](../studies/branch-weights/docs/Branch-Weights.pdf), is the conditional draw of links applied with the same masses throughout? Does the degree penalty cover every signed branch pattern?
2. In Lemma 6, can a primary crossing affect two different blocks when the two blocks have unequal depths? The proof assigns the exterior contribution to the block of the unique interior endpoint.
3. In Theorem 8, check the occupancy count on a retained subsequence and the limit as the retained fraction tends to zero. This argument excludes a class of designs. A counterexample to the conjecture must address **every** admissible batch law.
4. Is there a construction reaching the initial range without finite projection certificates? Can a nonvanishing fraction of bounded projections be combined with a design outside the obstruction in Theorem 8?

[Track the conjecture in issue 1](https://github.com/FrankFMY/square-sinks/issues/1).

## 2. Is the incident-pair extremum known?

For the different threshold r = n − 1, [Before the Profile, pp. 3–4](../studies/before-the-profile/docs/Before-the-Profile.pdf) reduces the error formula to an extremal problem. Given m edges F of the n-cube, maximise the sum over vertices v of binomial(deg_F(v), 2). Equivalently, maximise the number of induced edges on m vertices of the line graph of the cube. We would welcome references for this specific host, especially beyond m = 2n − 1.

## 3. Does the realisation argument cover every reduced tree?

Check [Cube Risk, pp. 2–3](../studies/cube-risk/docs/Cube-Risk.pdf) against the [original reconstruction argument](../paper/Square-Sinks.pdf). In particular, check how the positive orientations survive repeated extensions and how reversing one new edge creates a negative leaf. The [direct verifier](../studies/cube-risk/code/faces.py) examines every face of each constructed example through dimension eight.

## 4. Can a computational discrepancy be isolated?

The [general solver](../studies/cube-risk/code/solve.py) returns weights for both players. For the six-dimensional example on page 11, four omissions give 227 rows and 12 columns, with optimal value 11/864. In dimension five the older strategy checker and the new game use different representations. They share inputs for some tests. The [reproduction guide](REPRODUCE.md) identifies which tables each program reads.
