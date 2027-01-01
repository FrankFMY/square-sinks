# Questions for independent review

Each link points to a specific claim that can be checked separately. Corrections, references and small counterexamples are welcome as [GitHub issues](https://github.com/FrankFMY/square-sinks/issues). Please identify the release, page or command and provide enough data to reproduce a discrepancy.

## 1. Can the two proved intervals be joined?

Fix a dimension n ≥ 3. Let M = n · 2ⁿ⁻¹ be the number of cube edges. The unknown unique-sink orientation is fixed first. The algorithm chooses a random batch of exactly q distinct edges **before** receiving any observations. It then gets those edge directions and the sinks of all labelled squares for free. It decides decomposability, allowing a randomised answer.

**Conjecture.** The minimax error equals (M − q)/(2M) for every integer q between 0 and M/2.

[Study 09](../studies/paired-tests/docs/Paired-Tests.pdf) proves the full first half analytically through dimension 126. With finite certificates the result reaches 277 and all odd dimensions through 341. The first remaining interval in the combined results is at $n=278$ and $4173267/8896000<q/M<23224141993/49461760000$. At $q=261\cdot2^{276}$ the error lies between 26.52877% and 26.54414%, rounded outward.

**A short argument to check first.** On pp. 2–3 compare the hub with a specified attached negative leaf on their common missed-link event. Is it valid to charge the other $b-1$ links only? Check the without-replacement coefficient on the five-axis example. Pages 4 and 11 show why testing all positive stars is insufficient.

1. On pp. 7–11, condition on the primary pair and check the role swaps in the two different arms. In (9), only the extra term drops the second arm condition. Does the estimate hold for an arbitrary fixed mask with a sparse facet?
2. On p. 15, check the use of $D=2b-n$ at the two integers around a parity change. Review the case $T<0$ in (11), including the use of pattern 29 at dimension 276.
3. On pp. 16–18, check the shared population cap before minimising over the link count distribution. Verify that every signed cell has a minimising vertex. [The implementation](../studies/paired-tests/code/coupled.py) uses a separate enumeration from the [review draft](../studies/paired-tests/README.md#provenance).
4. On pp. 19–22, the local potential, mixed second moment and third factorial moment are the key steps for the positive direction. Can either asymptotic constant for $W_n$ be improved?
5. The main open question is about mixtures that include batches with no sparse facet. Can a common distribution satisfy all signed tree constraints, or can one prior force excess error against every distribution at the same integer budget?

[Track the conjecture in issue 1](https://github.com/FrankFMY/square-sinks/issues/1).

## 2. Is the incident-pair extremum known?

For the different threshold r = n − 1, [Before the Profile, pp. 3–4](../studies/before-the-profile/docs/Before-the-Profile.pdf) reduces the error formula to an extremal problem. Given m edges F of the n-cube, maximise the sum over vertices v of binomial(deg_F(v), 2). Equivalently, maximise the number of induced edges on m vertices of the line graph of the cube. We would welcome references for this specific host, especially beyond m = 2n − 1.

## 3. Does the realisation argument cover every reduced tree?

Check [Cube Risk, pp. 2–3](../studies/cube-risk/docs/Cube-Risk.pdf) against the [original reconstruction argument](../paper/Square-Sinks.pdf). In particular, check how the positive orientations survive repeated extensions and how reversing one new edge creates a negative leaf. The [direct verifier](../studies/cube-risk/code/faces.py) examines every face of each constructed example through dimension eight.

## 4. Can a computational discrepancy be isolated?

The [general solver](../studies/cube-risk/code/solve.py) returns weights for both players. For the six-dimensional example on page 11, four omissions give 227 rows and 12 columns, with optimal value 11/864. In dimension five the older strategy checker and the new game use different representations. They share inputs for some tests. The [reproduction guide](REPRODUCE.md) identifies which tables each program reads.
