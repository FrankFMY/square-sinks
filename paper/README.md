# Query timing and decomposability of unique-sink orientations

**[English overview · 5 pages](Query-Timing.pdf)** · [Source](Query-Timing.tex) · [BibTeX](references.bib) · [Nine original papers](../README.md#reading-order)

The overview connects the nine studies. It gives the observation model and the root representation, derives the post-profile minimax error, compares timing protocols for the five-dimensional cube, and lists the regions covered by analytic or computer-assisted arguments. The last page links each stage of the argument to the supporting manuscript.

For the original proof of reconstruction and post-profile query bounds, read [Square-Sinks.pdf](Square-Sinks.pdf). For the strongest bounds before the profile arrives, read [Paired-Tests.pdf](../studies/paired-tests/docs/Paired-Tests.pdf). The complete first-half statement in every dimension remains open.

## Build the overview

Use a fresh writable copy, Python 3.10+ and XeLaTeX with Latin Modern, Unicode Math, TikZ and the standard LaTeX packages from TeX Live. From the repository root run

```sh
make overview
```

[Figure 1](two-cubes.pdf) comes from the original reconstruction paper. For Figure 2 and Table 1, [curve.py](curve.py) consumes the [rational risk data](../studies/five-bit-curve/data/curve.csv). Run `python3 paper/curve.py --check` to check the thresholds and figure data without rebuilding the PDF. This tests the transcription of the five-dimensional curve. The [replication suite](../docs/REPRODUCE.md) checks its certificates.

To rebuild the original manuscript, run `make paper`. Local TeX versions can change the bytes of regenerated PDFs. The distributed checksums refer to the committed files.

## Attribution

The evidence links use [the source snapshot](https://github.com/FrankFMY/square-sinks/tree/277154b39ee1ef862b2810fc33f5576403379d00). The current repository includes the subsequent overview. Contributions of Artem Prianishnikov, ChatGPT and the supplied Hermes Agent draft are documented in the [contribution record](../README.md#status-and-contributions). The manuscripts are research drafts awaiting independent review.
