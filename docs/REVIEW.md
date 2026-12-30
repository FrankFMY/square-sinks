# Questions for independent review

Each link points to a specific claim that can be checked separately. Corrections, references and small counterexamples are welcome as [GitHub issues](https://github.com/FrankFMY/square-sinks/issues). Please identify the release, page or command and provide enough data to reproduce a discrepancy.

## 1. Can the two proved intervals be joined?

Fix a dimension n ≥ 3. Let M = n · 2ⁿ⁻¹ be the number of cube edges. The unknown unique-sink orientation is fixed first. The algorithm chooses a random batch of exactly q distinct edges **before** receiving any observations. It then gets those edge directions and the sinks of all labelled squares for free. It decides decomposability, allowing a randomised answer.

**Conjecture.** The minimax error equals (M − q)/(2M) for every integer q between 0 and M/2.

[Cube Risk, pp. 6–7](../studies/cube-risk/docs/Cube-Risk.pdf) gives two intervals for every n and the [prefix certificates](../studies/cube-risk/data/prefix.csv) complete the first half through dimension seven. For n = 8 the intervals end at 292 and begin again at 448. The 155 budgets from 293 to 447 remain open in this work.

At q = 301 the pair lower bound is 723/2048 and the available upper bound is 23859/64640. A matching design with a verified decision rule or a dual certificate strictly above the lower bound would decide this instance. Failure of one family of designs alone cannot refute the conjecture.

## 2. Is the incident-pair extremum known?

For the different threshold r = n − 1, [Before the Profile, pp. 3–4](../studies/before-the-profile/docs/Before-the-Profile.pdf) reduces the error formula to an extremal problem. Given m edges F of the n-cube, maximise the sum over vertices v of binomial(deg_F(v), 2). Equivalently, maximise the number of induced edges on m vertices of the line graph of the cube. We would welcome references for this specific host, especially beyond m = 2n − 1.

## 3. Does the realisation argument cover every reduced tree?

Check [Cube Risk, pp. 2–3](../studies/cube-risk/docs/Cube-Risk.pdf) against the [original reconstruction argument](../paper/Square-Sinks.pdf). In particular, check how the positive orientations survive repeated extensions and how reversing one new edge creates a negative leaf. The [direct verifier](../studies/cube-risk/code/faces.py) examines every face of each constructed example through dimension eight.

## 4. Can a computational discrepancy be isolated?

The [general solver](../studies/cube-risk/code/solve.py) returns weights for both players. For the six-dimensional example on page 11, four omissions give 227 rows and 12 columns, with optimal value 11/864. In dimension five the older strategy checker and the new game use different representations. They share inputs for some tests. The [reproduction guide](REPRODUCE.md) identifies which tables each program reads.
