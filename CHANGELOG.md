# Square Sinks releases

## English overview · 1 January 2027

[Query timing and decomposability of unique-sink orientations](paper/Query-Timing.pdf) collects the observation model, the tree reduction, the five-dimensional comparison, the distinction between analytic and computer-assisted bounds, and the first open interval. [Source and build](paper/README.md). The nine original papers and their evidence are unchanged.

## Working draft after v0.3 · 31 December 2026

[Correlated batches and long branches](studies/paired-tests/README.md) proves a matching square-root order near half for the class of batches with a nearly unread facet. It sharpens the necessary condition of study 08 and separates short and long tests. The analytic first half reaches 126. With finite certificates it reaches 277 and all odd dimensions through 341. The first combined gap is in dimension 278. The study incorporates and extends the common permutation and potential from the [review draft](studies/paired-tests/README.md#provenance). Run `make paired` to reproduce the new checks. The first-half calculator now covers dimensions 3–360.

### Earlier update on the same day

[White regions](studies/white-regions/README.md) extends the analytic first half through dimension 114 and the combined result through 119. It gives a degree bound for boundary sampling, a strengthened projection bound and a path obstruction for a single small white region. A separate necessary condition applies to arbitrary batch laws and excludes a parity construction at the open budget. The first gap in the reported ranges moves to dimension 120. Run `make gates` to reproduce the new checks. The first-half calculator now has an analytic-only switch. The command-line tool can use several disjoint intervals and finds an induced-edge prefix in one pass over its bits.

### Earlier update on the same day

[Weighted branches](studies/branch-weights/README.md) adds an analytic interval near one half for every dimension, covers the interval from 473/1024 to 1/2 through dimension 95 and extends the prefix for dimensions 96–140. With the earlier finite certificates the full first half is now covered through dimension 95. The first unresolved interval in the reported coverage is in dimension 96.

The path argument in Theorem 8 rules out a class of growing projections at fixed densities below half. The general conjecture remains open. The Python and first-half HTML calculators include these results. The old papers and certificate files are preserved. Run `make branches` to check the new scalar arguments and seeded examples.

## v0.3 · 31 December 2026

[Compare against v0.2](https://github.com/FrankFMY/square-sinks/compare/v0.2...v0.3)

The pair lower bound is attained for every precommitted budget up to half the edges in dimensions 3–79. The first remaining interval in these results is in dimension 80. [The general conjecture is open](docs/REVIEW.md).

- [Half Cube](studies/half-cube/README.md) adds an analytic facet bound, 23 projection certificates and a counterexample to one restricted sampling law. The unresolved budgets at dimension eight in v0.2 are now covered.
- [Link Counts](studies/link-counts/README.md) adds an analytic extension for every dimension from 16 onward, a direct proof on the earlier gap in dimension 50 and 1,418 rational interval certificates across dimensions 50–100.
- The [Python calculator](studies/cube-risk/code/optimal.py) and the [general offline tool](studies/cube-risk/docs/Cube-Risk-Lab.html) include the new results. The [first-half calculator](studies/half-cube/docs/Half-Cube-Lab.html) accepts exact integers through dimension 128. Existing articles are preserved with their original scope.
- Both studies include English proofs, Russian summaries, source files, machine-readable evidence and instructions. Run `make coverage` to check the new studies and `make full` for the whole series. See [reproduction details](docs/REPRODUCE.md).

## v0.2 · 30 December 2026

[Compare against v0.1](https://github.com/FrankFMY/square-sinks/compare/v0.1...v0.2)

Three studies consider the problem in which an algorithm must choose a fixed number of edge queries before it receives the square sinks. The original paper, examples and experiments remain in their original locations.

- [Before the Profile](studies/before-the-profile/README.md) reduces the two-boundary case to counting incident pairs of omitted edges. It gives exact error tables in dimensions 4–8 for the threshold r = n − 1 and a five-omission example for decomposability in dimension five.
- [Five-Bit Curve](studies/five-bit-curve/README.md) gives all 81 minimax values in dimension five, the minimum number of pattern orbits at each budget and a criterion for when uniform sampling is optimal.
- [Cube Risk](studies/cube-risk/README.md) constructs every required tree of alternative inputs and gives a finite exact formula. It proves two intervals of linear risk and a uniform additive bound. It also covers all budgets with at most four omitted edges.

The release includes PDF notes, Russian summaries, source files, exact certificates, independent computational checks and two standalone Russian HTML tools. Run `make verify` for integrity and [see the guide](docs/REPRODUCE.md) for reproduction. [Open questions](docs/REVIEW.md) distinguish proved ranges, finite checks and conjectures.

## v0.1 · 30 December 2026

[Initial release](https://github.com/FrankFMY/square-sinks/releases/tag/v0.1) with the reconstruction theorem, profile-dependent queries, labelled cube census, three-dimensional example and seeded decoder checks.
