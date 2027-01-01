# Reproducibility

**Author** · [Artem Prianishnikov](https://github.com/FrankFMY)  ·  [Method and tools](../README.md#method-and-tools)

[Research note](../paper/Square-Sinks.pdf) · [Inputs and results](census.csv) · [Overview](overview.txt) · [Return to project](../README.md)

## Reproduce the checks

On a Linux host with Python 3.10+ and a C++17 compiler supporting __builtin_popcount and __builtin_ctz, run the following command from the `experiments` directory. From the project root, `make test` runs the example, the census and the seeded checks.

    python3 reproduce.py

The driver uses a temporary directory, compiles audit.cpp, recomputes census.csv and overview.txt, and compares them with the distributed files. It then runs verify.py against the fresh census and compares its output with tests.txt. Python uses only the standard library. The reference environment is Python 3.12.16 and GCC 14.2.0. Set CXX to a compiler executable if needed. Keep assertions enabled. A single thread and about 1 GB of available RAM are sufficient. No network or external data are required.

To run just the small Python checks, use the bundled census and run

    python3 verify.py

## What the two programs do

- audit.cpp generates labelled orientations by pairing facets and trying every set of bridge directions. The bridge criterion follows by looking at the two possible sinks of each crossing face. The program checks each survivor directly on every face of dimension at least two. It groups by the two actual free bits of the sink of each square, retaining all labels. There is no quotient by symmetry or normalization of the global sink. No step in the generator relies on the tree representation.
- Within each group, the program compares sources, edge differences, acyclicity, connectivity of the positive set, and the number of crossing edges in the tree of completions. It solves the exact adaptive decision problem by minimizing one plus the larger of the two residual depths over every splitting edge. Separately it tries all subsets of the varying edges, requiring separation of every pair with different labels. It checks that every location can be the sole differing edge for profiles with different answers.
- verify.py independently tries all 4,096 orientations in dimension three. It computes the observations with a hidden copying port, builds the forest from the sink list and compares its completions with the direct census. It checks all parent arrays with parents preceding their children for 2–6 edges. Different arrays can represent the same abstract tree.
- The Python tests check one family per parameter pair for dimensions 3–8, including all its compatible roots. The exact rational calculation tests the lower bound on the centre and the k alternatives for every 1 ≤ k ≤ 10 and every budget. Its prior gives mass (k−q)/(2k−q) to the centre and 1/(2k−q) to each leaf. It is a check on the exhibited hard inputs. The general upper and lower bounds are proved in the note.
- The examples write coordinate 1 on the left. Python represents it by the least significant bit and reverses the printed bit strings accordingly.

## Seeded comparison with direct completion

    python3 stress.py

The sample uses Python's `Random(20261230)` and the Szabó–Welzl pair condition, see [reference 1](https://doi.org/10.1109/SFCS.2001.959931). On each pair of distinct vertices, at least one outgoing bit must differ on a coordinate where the vertices differ.

First enumerate all legal 3-cubes by the pair condition. To draw a higher-dimensional sample, choose independent legal facets recursively and a common direction for the bridges. Every crossing face then has its unique sink in the receiving facet. This produces a biased family with a combed direction. Samples are drawn with replacement. These tests target the decoder on larger inputs, with no inference about the prevalence of properties.

Fix both incoming edges of every listed square sink. For every assignment to all other edges, test the pair condition directly without building a forest. For each survivor check all face sinks as well. Compare the entire set of survivors with the decoder output.

| Dimension | Samples | Assignments tried | Compatible assignments across samples | Disagreements |
| ---: | ---: | ---: | ---: | ---: |
| 4 | 100 | 1,600 | 402 | 0 |
| 5 | 100 | 3,200 | 445 | 0 |
| 6 | 100 | 6,400 | 457 | 0 |

Counts use the reference Python version. A different sampling implementation may change the draws. Exact agreement of both methods on each input is the required invariant.

## Reading the aggregate data

Each row of census.csv counts profiles with the same parameters.

| Column | Meaning |
| --- | --- |
| n | Cube dimension |
| r_or_zero_for_reconstruction | Threshold r for the property in the note. Zero requests full reconstruction |
| completions | Number of orientations with this profile |
| positive_roots | Number satisfying the property, zero by convention for reconstruction |
| batch | Smallest exact batch chosen after the profile is known |
| adaptive | Optimal worst-case depth after the profile is known |
| profiles | Number of labelled profiles of that type |

Multiply profiles by completions before summing to recover the number of orientations for a fixed choice of n and task. Do not sum different tasks together. In overview.txt the field mixed counts profiles with positive query cost, and sensitive counts locations that can be the sole differing edge between inputs with different answers. For reconstruction each orientation has its own label.

## Rebuild the documents

Run the following commands in [paper](../paper/). The two vector figures are included. With a normal XeLaTeX installation containing Latin Modern, unicode-math, titlesec, fancyhdr, geometry, amsmath, amsthm, booktabs, enumitem, xcolor, graphicx and hyperref, run the next command twice in a working copy.

    xelatex -interaction=nonstopmode -halt-on-error Square-Sinks.tex

Optional regeneration of the figures and the Russian explainer uses ReportLab 4.4.10. The latter requires IBM Plex Sans in the directory PLEX_DIR as IBMPlexSans_400Regular.ttf and IBMPlexSans_700Bold.ttf. The figures use the Vera fonts supplied with ReportLab.

    python3 figures.py
    python3 russian.py

Generated document files can differ in metadata across platforms. The computation checks compare text and CSV files, independent of typesetting.

Check the distributed files with `make verify` in the project root on Linux before rebuilding the documents. The manifest covers every distributed file except itself. The illustration in the main README is a rasterisation of [Figure 1](../paper/two-cubes.pdf) at 216 dpi.
