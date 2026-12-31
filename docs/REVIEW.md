# Questions for independent review

Each link points to a specific claim that can be checked separately. Corrections, references and small counterexamples are welcome as [GitHub issues](https://github.com/FrankFMY/square-sinks/issues). Please identify the release, page or command and provide enough data to reproduce a discrepancy.

## 1. Can the two proved intervals be joined?

Fix a dimension n ≥ 3. Let M = n · 2ⁿ⁻¹ be the number of cube edges. The unknown unique-sink orientation is fixed first. The algorithm chooses a random batch of exactly q distinct edges **before** receiving any observations. It then gets those edge directions and the sinks of all labelled squares for free. It decides decomposability, allowing a randomised answer.

**Conjecture.** The minimax error equals (M − q)/(2M) for every integer q between 0 and M/2.

[Study 08](../studies/white-regions/docs/White-Regions.pdf) gives a table-free argument through dimension 114. Including the earlier [projection certificates](../studies/half-cube/README.md) gives complete first-half coverage through 119. The first interval left in the combined results is at $n=120$ and $7213/15360 < q/M < 1442797/3072000$. At $q=37454594446814540087197521292106693345$ the error lies between 26.518579% and 26.520183%, rounded outward.

Suggested independent checks follow the argument in study 08.

1. On pp. 3–4, can an adjacent special region change a component's exit count? Check projected sites containing negative leaves and the sign of the exterior correction in (4).
2. On p. 5, verify the degree inequality for arbitrary signed masses, including ties for maximum degree. Can the degree estimate be strengthened after averaging the projection?
3. On pp. 6–8, check that the first draw of links takes place after fixing all masses. Verify convexity at the join to the improved terms and the neighbouring supporting slopes.
4. On pp. 9–11, check the exact cost of a partially sampled direction and both carries in the binary partition. Are there dimension-independent alternatives to the final overlap?
5. On p. 12, test the necessity of the white exit conditions outside the exceptional event. Could correlations between axes avoid this obstruction and also the distinct obstruction in [study 07, Theorem 8](../studies/branch-weights/docs/Branch-Weights.pdf)? A refutation must address every admissible law.
6. In Theorem 7, verify the uniform placement of each spoke's tip direction after conditioning on its starting edge. Can one strengthen the union bound using correlations between neighbouring sites? Check the parity construction on p. 15 against the feasible upper bound at the same budget.

[Track the conjecture in issue 1](https://github.com/FrankFMY/square-sinks/issues/1).

## 2. Is the incident-pair extremum known?

For the different threshold r = n − 1, [Before the Profile, pp. 3–4](../studies/before-the-profile/docs/Before-the-Profile.pdf) reduces the error formula to an extremal problem. Given m edges F of the n-cube, maximise the sum over vertices v of binomial(deg_F(v), 2). Equivalently, maximise the number of induced edges on m vertices of the line graph of the cube. We would welcome references for this specific host, especially beyond m = 2n − 1.

## 3. Does the realisation argument cover every reduced tree?

Check [Cube Risk, pp. 2–3](../studies/cube-risk/docs/Cube-Risk.pdf) against the [original reconstruction argument](../paper/Square-Sinks.pdf). In particular, check how the positive orientations survive repeated extensions and how reversing one new edge creates a negative leaf. The [direct verifier](../studies/cube-risk/code/faces.py) examines every face of each constructed example through dimension eight.

## 4. Can a computational discrepancy be isolated?

The [general solver](../studies/cube-risk/code/solve.py) returns weights for both players. For the six-dimensional example on page 11, four omissions give 227 rows and 12 columns, with optimal value 11/864. In dimension five the older strategy checker and the new game use different representations. They share inputs for some tests. The [reproduction guide](REPRODUCE.md) identifies which tables each program reads.
