# Correlated batches and long branches

**Author** · [Artem Prianishnikov](https://github.com/FrankFMY)  ·  [Method and tools](../../README.md#method-and-tools)

**Square Sinks · Study 09 · 31 December 2026 · Research draft for independent review**

[Proof, 23 pages](docs/Paired-Tests.pdf) · [Две страницы по-русски](docs/Paired-Tests-RU.pdf) · [TeX](docs/Paired-Tests.tex) · [Calculator](../half-cube/docs/Half-Cube-Lab.html) · [Review questions](../../docs/REVIEW.md)

Choose exactly $q$ of the $M=n2^{n-1}$ edges before any observations. Read their directions and all labelled square sinks of a fixed unique-sink orientation. Test decomposability. Write $p=q/M$, $z=(1-p)/2$ and let $R$ be the minimax error. A pair of inputs gives $R\ge z$. The conjecture $R=z$ for every $n\ge3$ and every $p\le1/2$ remains open.

## A sharp order for one family

Allow arbitrary correlations. Require only that each realised batch have some facet with internal measured density at most $2^{-96}$. The facet may change from batch to batch. Let $W_n$ be the largest width of a consecutive interval of grid budgets ending at half on which some law of this family attains $z$ at each budget. Width is measured in units of $q/M$.

**Theorems 2 and 10 give $W_n=\Theta(n^{-1/2})$.** This statement is analytic. It uses no finite tree or schedule certificates.

- For $n\ge25600$ put $m=\lfloor\sqrt{2n/3+400}\rfloor-20$. Every budget with $1/2-(m+2)/(8n)\le p\le1/2$ works even with an entirely untouched facet interior. The guaranteed width is asymptotic to $1/(4\sqrt{6n})$. See pp. 19–22.
- If $0<1-2p\le2^{-96}$ and $(n-1)(1-2p)^2\ge2^{20}$, no law of the family attains $z$. The explicit constants require at least $2^{212}+1$ dimensions. The argument on pp. 7–11 uses six long arms and the first pair containing a measured edge on each arm. The upper restriction does not apply to all laws.

## What changes in the general problem

| Scope | Sufficient range for equality | Method |
| --- | --- | --- |
| All $n\ge3$ | $p\le7/16$ and $15/32-1/3200\le p\le15/32$ | [Study 08](../white-regions/README.md) and Theorem 1 |
| $3\le n\le126$ | $p\le1/2$ | Analytic proof, pp. 12–15 |
| All $n\ge3$ | $p\le15/32$ | Theorem 9 and [study 05](../half-cube/README.md), computer-assisted |
| $3\le n\le277$ and odd $n\le341$ with $n\ge3$ | $p\le1/2$ | Theorem 9, computer-assisted |

The first gap in the reported combined coverage is $4173267/8896000<p<23224141993/49461760000$ in dimension 278. For example $q=261\cdot2^{276}$ gives $h=n-1-2np=16$. The exact pair bound is $295/1112$. Padding the preceding covered budget gives an upper bound below 26.54414%.

**Short check for a reader.** Page 2 improves the denominator in [study 08, Theorem 7](../white-regions/docs/White-Regions.pdf) from $2b+1$ to $2b-1$ by keeping one specified missed link in the comparison. Page 3 gives an additional coefficient bound for sampling without replacement. A single law passes all the positive-star tests but fails on long arms. At two explicit budgets a Hamming-layer threshold fails even with arbitrary choices inside its boundary layer. Those failures apply to specific sampling laws.

## Reproduce

Run `make paired` from the repository root with Python 3.10+ and assertions enabled. No third-party modules or user files are needed for these checks.

- [bounds.py](code/bounds.py) verifies the analytic scalar comparisons with exact fractions, sharing the conditional formulas in [study 08](../white-regions/code/check.py).
- [coupled.py](code/coupled.py) reconstructs the finite certificate. It enumerates small trees by Prüfer words, intersects sign planes with integer arithmetic and checks 1,908 support inequalities, the original 1,710 pattern choices and the new parity intervals. [Recorded minima](data/coupled.txt). The separate prefix below $473/1024$ uses study 05. Run `make half` for its certificates.
- [layers.py](code/layers.py) uses a quadratic recurrence and rounds upper bounds outward. [Exact output](data/layers.txt). The optional uniform-boundary comparison couples distinct boundary draws to independent draws, charging a collision by a union bound.
- [stress.py](code/stress.py) checks 100 small stars, 1,500 role swaps and eight small layer masks with seed 93306. These diagnostics are separate from the proofs.
- From `docs` compile [Paired-Tests.tex](docs/Paired-Tests.tex) twice with XeLaTeX and Latin Modern. [brief_ru.py](docs/brief_ru.py) uses ReportLab and IBM Plex Sans. Set PLEX_DIR to the folder containing the two fonts named in that script.

## Provenance

The [draft described in Method and tools](../../README.md#method-and-tools), *Coupling positive cuts. Two short bridges and wider bounds* (31 December 2026), proposed the common permutation, the 12 finite lines through dimension 266, an analytic extension through 124 and the clipped potential. This repository reproduces the required arguments and supplies a separate implementation. Its twelve minimum margins agree exactly with the supplied results. The source archive and private run histories are not part of this repository.

This study adds the long-arm tests and refines the parity and moment bounds. Agreement between implementations does not certify the underlying lemmas. Independent mathematical review and priority assessment remain open.
