# When uniform edge sampling fails on the cube

**Square Sinks · 30 December 2026 · Research draft for independent review**

The input is a unique-sink orientation of a labelled Boolean cube. The algorithm chooses a fixed-size batch of edges before seeing any data. It then gets the directions on those edges and the sinks of all labelled squares. How small can the worst-case probability of an incorrect decomposability decision be?

- [English paper and proofs](docs/Five-Bit-Curve.pdf) · 10 pages
- [Краткое объяснение на русском](docs/Five-Bit-RU.pdf) · 2 страницы
- [Интерактивный просмотр результатов](docs/Five-Bit-Lab.html) · open locally in a browser with JavaScript enabled, no network needed
- [Exact table](data/curve.csv) · all 81 query budgets
- [Earlier project release](https://github.com/FrankFMY/square-sinks/releases/tag/v0.1) · the present follow-up uses a different order of information

## Results

In dimension five the full minimax curve and the fewest omission-pattern orbits in an optimal exact-size design are given in Theorems 1 and 2. At 48 measurements the optimum is 1/5. Uniformly choosing a batch needs 53 measurements to meet the same error cap. At budgets 50 through 54 the minimum orbit counts are 1, 2, 3, 2 and 3.

Theorem 3 characterises uniform optimality in every dimension n ≥ 4 for the property that all faces of dimension at least r are combed, 3 ≤ r ≤ n − 1. Its proof is analytic. It gives a strict improvement whenever uniform sampling is suboptimal. See the subsequent [Cube Risk](../cube-risk/README.md) for a finite formula in higher dimensions and an audit of this curve.

## Reproduce the checks

Use Python 3.10 or later and a C++17 compiler supporting GCC-style popcount and count-trailing-zero builtins. The proof check uses the Python standard library. It makes no network requests and invokes no numerical solver. Tested on Linux with Python 3.12.16 and GCC 14.2.0. Start in the directory containing this file.

```sh
python3 code/verify.py --jobs 4
python3 code/criterion.py
```

The first command compiles temporary binaries and regenerates the core list. It compares all resulting tables against the supplied CSV files. The second command checks the general formulas for dimensions 4 through 11. Both commands rely on assertions. Run Python without optimisation flags. The default compiler is g++ and the CXX environment variable can specify another executable.

| Command | Coverage |
|---|---|
| `python3 code/verify.py --quick` | All witnesses, rational upper strategies, lower-bound identities on the supplied masks, uniform benchmarks and numerical comparisons. Skips the universal integer searches. |
| `python3 code/verify.py --jobs 4` | Full verification, including all 26 searches. Reduce the worker count on a small machine. |
| `python3 code/verify.py --slow-cores --jobs 4` | Also compares the sorted representative list byte for byte with a separate direct traversal of all 2³² subsets. This needs an extra 512 MiB bit set and can take several minutes. |
| `python3 code/criterion.py` | 147,420 parameter combinations and 562,697 covariance checks on the elementary concave functions used in the proof. |

The default verifier reads the certificates as inputs and checks them. It does not recreate the exploratory optimisation that found them. To regenerate the CSV files deliberately, use `--write-tables` on verify.py and `--write` on criterion.py.

## Reading the data

| File | Contents |
|---|---|
| [curve.csv](data/curve.csv) | q observed edges, m omitted edges, minimax risk, uniform-batch risk, the lower bound m/160, uniform risk minus optimum, excess over m/160, and the minimum number of pattern orbits. All risks are fractions. |
| [certs.json](data/certs.json) | One record per m from 1 through 80. The m = 0 case is immediate. Each design lists orbit weights, a representative omission mask and its four counts. |
| [bounds.csv](data/bounds.csv) | Search counts, integer cutoff and lower and upper support certificates for each nontrivial support search. |
| [candidates.csv](data/candidates.csv) | Possible equality signatures for m = 4 through 28 and scores at or above the separate threshold for m = 29. Allowing unused budget can include extra candidates. |
| [criterion.csv](data/criterion.csv) | End of the initial interval of uniform optimality for decomposability and counts of algebraic checks by dimension. |

A mask is an array of 32 integers. Bit i of entry u indicates omission of the undirected edge joining u to u XOR 2ⁱ. Both endpoints must agree. Each orbit is sampled by a uniform coordinate permutation and a uniform XOR translation. The four counts are a, b, c and j on paper page 5.

The rule dictionary is indexed by the nine positive paths on page 3. A key within a rule is a decimal vertex bit set. Number the path vertices first, then the negative leaves grouped by parent. A value is the conditional probability of answering negative on that mixed component. Absent mixed keys have probability zero. Pure components are always answered exactly.

The dual weights are in the order L1 through L6 of page 5. For m = 4 through 28 the objective stores A, B, C, D and the upper bound. At m = 29 the same field selects a superlevel set for the single-orbit impossibility test. It is not a universal upper bound there. Search counts reflect pruning, not a count of all orientations.

## What was checked

The exact verifier examines 15 witness orientations on all 243 faces each. It checks every supplied design on all nine possible reduced trees and all 3,840 placements. The lower-bound search uses 1,228,158 core representatives in each of 26 runs. These runs visited 77,094,850 recursive nodes, including 635,023 terminal assignments. The two core enumeration algorithms produced identical lists. The rational checks certify the supplied results conditional on the structural proofs and correctness of the verification code.

The general analytic result uses finite minimax and a perturbation of the uniform law. The consistency script checks finite specialisations. It does not establish a theorem by extrapolation. Useful targets for independent review include the conditioning argument on page 9, the critical-prior reduction on page 10, and the branch upper bounds on page 6.

## Rebuild the reading copies

All reading copies are included. From the docs directory, run `python3 figures.py` and then twice run `xelatex Five-Bit-Curve.tex`. The English figure generator uses ReportLab and its bundled Vera fonts. XeLaTeX needs the packages named in the preamble and Latin Modern fonts. For the Russian brief set PLEX_DIR to a directory with IBMPlexSans_400Regular.ttf and IBMPlexSans_700Bold.ttf, then run `python3 brief_ru.py`. The offline reader is regenerated by `python3 explore.py` from the exact tables and explore.template.

## Provenance and limitations

Artem Prianishnikov initiated and directed the project and proposed randomised testing. OpenAI’s ChatGPT developed the mathematical formulation and proofs, implemented and ran the exploratory search and checks, and prepared the text and visualisations. Candidate designs were located using heuristic search and numerical linear programming. The final claims use rational certificates and integer checks.

This is a research draft. It has not undergone independent peer review. No priority claim is made. The result concerns a mathematical model with exact, promised square-sink data. No physical or cosmological inference is part of it.
