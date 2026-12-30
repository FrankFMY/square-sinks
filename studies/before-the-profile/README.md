# Choosing edge queries before seeing the square sinks

Study 02 · Follow-up to [Square Sinks v0.1](https://github.com/FrankFMY/square-sinks/releases/tag/v0.1) · 30 December 2026

[Research note in English](docs/Before-the-Profile.pdf) · [Краткое объяснение на русском](docs/Edge-Queries-RU.pdf)

Suppose a complete list of labelled square sinks of a cube USO will be given to the observer. The observer has to pick a batch of edges **before** seeing that list or any edge directions. A single query reports one edge direction. The input is fixed independently of the observer's random coins. The objective is the worst-case error in deciding whether all faces of dimension at least r are combed. The profile, though exponential in size, is free. Only the extra edge queries count.

## Findings to review

| Parameter range | Result | Where to check |
| --- | --- | --- |
| r = n − 1, all budgets | Exact reduction to the maximum number of incident pairs among omitted edges | Pages 3–4, [risk.csv](data/risk.csv) |
| r = n − 1, m = n omissions | A uniformly random full star is the unique optimal omission law | Page 4, last paragraph |
| n = 4, r = 3, 28 of 32 edges read | Worst-case error 1/16, compared with 59/744 for a uniform batch | [cube4.csv](data/cube4.csv), [verify_cube.cpp](code/verify_cube.cpp) |
| n = 5, r = 3, 75 of 80 edges read | Worst-case error 107/3040, compared with 3/80 for a single star and 2927/65728 for a uniform batch | Pages 5–7, [scores.csv](data/scores.csv), [certificate.csv](data/certificate.csv) |
| Uniform sampling, all r | Exact expression via a hypergeometric variable | Page 7, [masks.py](code/masks.py) |

The two rows with r = 3 concern decomposability. The r = n − 1 result is about a different property once n exceeds four. The subsequent [Five-Bit Curve](../five-bit-curve/README.md) gives the complete curve in dimension five. [Cube Risk](../cube-risk/README.md) gives the general finite game and bounds on the number of patterns needed. These later works address the question at the end of page 7.

## Reproduce

From the extracted directory, with Python 3.10+ and a C++17 compiler such as GCC on Linux, run

```sh
sha256sum -c SHA256SUMS
python3 reproduce.py
```

Set CXX to a compatible compiler if needed. The numerical checks require no third-party packages, network connection or precomputed input. The driver uses a temporary directory, keeps assertions enabled and compares four regenerated CSV files byte for byte. Allow about 1 GB of available RAM. Python 3.12 and GCC 14.2 were used for the reference run.

For a faster check, `python3 reproduce.py --quick` regenerates the risk and decision tables in Python. It reads the bundled five-edge histogram and skips both C++ enumerations.

## Evidence map

- **Four-dimensional census.** The USO generator and face tests in [audit_v01.cpp](code/audit_v01.cpp) come from [v0.1](https://github.com/FrankFMY/square-sinks/blob/v0.1/experiments/audit.cpp), with a compile guard around its original main function. The new program groups 5,541,744 USOs by their 1,594,224 profiles, finds all pairs of neighbouring roots with opposite labels, and tests the measurement rule under each of 16 missing stars for mixed profiles. It checks constancy within every observed class. Pure profiles have zero error by inspection. The last three columns count orientations at each error value, with probabilities over the design and any coin toss. Distance −1 means fewer than two boundaries.
- **Omission sets in dimension five.** [count5.cpp](code/count5.cpp) checks the score on every set of five edges of the 80-edge cube. Each scores.csv row groups omission sets with equal a, b and c from page 5. The final column sums to 24,040,016. This count refers to edge sets. It is not a census of five-dimensional USOs.
- **Five-dimensional decision rule.** [certificate.py](code/certificate.py) checks the two lower-bound examples directly on all 243 nonempty faces per orientation. It enumerates cube symmetries of both omission patterns, then uses exact fractions to evaluate the answer rule on each possible reduced decision tree. The 32 stars have mass 4/608 each and the 480 double stars have mass 1/608 each. The 512 masses sum to one. The rules were first located by exploratory linear programming, then exported as explicit rational numbers. The verification does not call an optimiser.
- **Cell notation.** Read the columns positive_path and mixed_cell as strings, preserving leading zeros. Each digit of positive_path counts negative leaves attached at that positive vertex. Number positives along the path from 0, then leaves by parent order. For example, 21 has positive vertices 0 and 1 and leaves 2 and 3 attached to 0 and 4 attached to 1. In a row for cell 012, vertices 0, 1 and 2 have identical observations. The probability of that cell is the probability that a random omission pattern makes it a component, without a prior on the root. Cells can coexist. For each fixed root, sum only rows containing that root. Pure cells have the correct label with probability one.
- **Curves for two boundaries.** The 1,781 rows of risk.csv cover dimensions 4 through 8 and all budgets, using r = n − 1. The design column names the distribution over missing edges. The block design uses a prefix of the square-centred order on page 4 and applies a uniform cube symmetry. A mixture puts the specified weight on that design and the rest on uniform omissions. A blank incident-pair maximum means only a sufficient lower bound on that maximum was used. The error remains exact. A separate check verifies matching rational rules for 3,339 uniform-batch parameter triples in dimensions 3 through 7.
- **Compression check.** For dimension four, push selected edges parallel to each facet towards the low facet in one coordinate, merging the two facet edge sets by union on the low side and intersection on the high side. Edges in the compression direction stay put. At each pair of matched vertices the sum of degrees stays fixed and the larger degree cannot decrease after sorting. Convexity ensures the incident-pair score cannot decrease. Repeat until stable, since any change decreases the total endpoint Hamming weight. Each direction then has one of 20 downsets on three bits. Checking all 160,000 tuples gives the exact maximum. An additional uncompressed pass at m = 4 finds exactly 16 maximisers among 35,960 sets.

## Inspect or rebuild the documents

The vector illustrations are included. From docs, run XeLaTeX twice on Before-the-Profile.tex with the usual Latin Modern fonts, unicode-math, titlesec, fancyhdr, geometry, amsmath, amsthm, booktabs, enumitem, xcolor, graphicx and hyperref. Optional regeneration of the drawings with diagram.py uses the Vera fonts bundled with ReportLab. The Russian brief uses brief_ru.py and ReportLab with IBM Plex Sans. Set PLEX_DIR to a directory containing IBMPlexSans_400Regular.ttf and IBMPlexSans_700Bold.ttf. Document metadata may vary across environments.

## Status

The source note cites the earlier tree representation, the definition of decomposability and prior work on adjacent edge pairs. The literature search was limited. Please check the reduction from the positive subtree to four path types, the axis restriction in the score and the extension of the two-boundary rule to separated endpoints. The numerical checks complement the proofs. No peer review or claim of priority is implied.

Artem Prianishnikov initiated and directed the project and proposed randomised testing. He used OpenAI’s ChatGPT to develop the mathematical formulation, proofs, experiments, code, diagrams and writing. This package has not been submitted to a journal.
