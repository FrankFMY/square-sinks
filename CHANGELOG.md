# Square Sinks releases

## v0.2 · 30 December 2026

[Compare against v0.1](https://github.com/FrankFMY/square-sinks/compare/v0.1...v0.2)

Three studies consider the problem in which an algorithm must choose a fixed number of edge queries before it receives the square sinks. The original paper, examples and experiments remain in their original locations.

- [Before the Profile](studies/before-the-profile/README.md) reduces the two-boundary case to counting incident pairs of omitted edges. It gives exact error tables in dimensions 4–8 for the threshold r = n − 1 and a five-omission example for decomposability in dimension five.
- [Five-Bit Curve](studies/five-bit-curve/README.md) gives all 81 minimax values in dimension five, the minimum number of pattern orbits at each budget and a criterion for when uniform sampling is optimal.
- [Cube Risk](studies/cube-risk/README.md) constructs every required tree of alternative inputs and gives a finite exact formula. It proves two intervals of linear risk and a uniform additive bound. It also covers all budgets with at most four omitted edges.

The release includes PDF notes, Russian summaries, source files, exact certificates, independent computational checks and two standalone Russian HTML tools. Run `make verify` for integrity and [see the guide](docs/REPRODUCE.md) for reproduction. [Open questions](docs/REVIEW.md) distinguish proved ranges, finite checks and conjectures.

## v0.1 · 30 December 2026

[Initial release](https://github.com/FrankFMY/square-sinks/releases/tag/v0.1) with the reconstruction theorem, profile-dependent queries, labelled cube census, three-dimensional example and seeded decoder checks.
