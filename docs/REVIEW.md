# Questions for independent review

Each link points to a specific claim that can be checked separately. Corrections, references and small counterexamples are welcome as [GitHub issues](https://github.com/FrankFMY/square-sinks/issues). Please identify the release, page or command and provide enough data to reproduce a discrepancy.

## 1. Can the two proved intervals be joined?

Fix a dimension n ≥ 3. Let M = n · 2ⁿ⁻¹ be the number of cube edges. The unknown unique-sink orientation is fixed first. The algorithm chooses a random batch of exactly q distinct edges **before** receiving any observations. It then gets those edge directions and the sinks of all labelled squares for free. It decides decomposability, allowing a randomised answer.

**Conjecture.** The minimax error equals (M − q)/(2M) for every integer q between 0 and M/2.

The former dimension-eight gap in v0.2 is resolved. In particular $R_8(301)=723/2048$. The [projection certificates](../studies/half-cube/README.md) give the prefix through $473/1024$ in all dimensions. The [link-count proof](../studies/link-counts/docs/Link-Counts.pdf) extends the band near one half. With the additional [rational schedules](../studies/link-counts/data/schedules.json), the full first half is covered up to dimension 79.

The first remaining gap in our results occurs for $n=80$ and $473/1024 < q/M < 134564197/286560736$. One example is $q=22486020244832102649534873$, close to 46.5% of the edges. The risk is between $(M-q)/(2M)$ and $551/2048$. The upper bound follows by padding the earlier prefix and ignoring the extra observations. A matching design with a verified decision rule or a lower bound strictly above the pair bound would decide this instance. A failure of one family of designs alone cannot refute the conjecture.

Three points are especially useful for review.

1. Does the component marking rule on page 5 of [study 05](../studies/half-cube/docs/Half-Cube.pdf) preserve equal probabilities when a projected component has multiple exits?
2. Check the pruning, branch charges and population balancing in Lemma 3 on pages 3–4 of [study 06](../studies/link-counts/docs/Link-Counts.pdf). Can the occupancy bound be sharpened for large projections?
3. Is there a construction reaching the prefix without a finite list of projected masks? A counterexample must address all admissible batch laws. The obstruction in study 05 applies only to a particular law.

[Track the conjecture in issue 1](https://github.com/FrankFMY/square-sinks/issues/1).

## 2. Is the incident-pair extremum known?

For the different threshold r = n − 1, [Before the Profile, pp. 3–4](../studies/before-the-profile/docs/Before-the-Profile.pdf) reduces the error formula to an extremal problem. Given m edges F of the n-cube, maximise the sum over vertices v of binomial(deg_F(v), 2). Equivalently, maximise the number of induced edges on m vertices of the line graph of the cube. We would welcome references for this specific host, especially beyond m = 2n − 1.

## 3. Does the realisation argument cover every reduced tree?

Check [Cube Risk, pp. 2–3](../studies/cube-risk/docs/Cube-Risk.pdf) against the [original reconstruction argument](../paper/Square-Sinks.pdf). In particular, check how the positive orientations survive repeated extensions and how reversing one new edge creates a negative leaf. The [direct verifier](../studies/cube-risk/code/faces.py) examines every face of each constructed example through dimension eight.

## 4. Can a computational discrepancy be isolated?

The [general solver](../studies/cube-risk/code/solve.py) returns weights for both players. For the six-dimensional example on page 11, four omissions give 227 rows and 12 columns, with optimal value 11/864. In dimension five the older strategy checker and the new game use different representations. They share inputs for some tests. The [reproduction guide](REPRODUCE.md) identifies which tables each program reads.
