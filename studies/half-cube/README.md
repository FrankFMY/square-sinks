# When the two-input bound is exact on the Boolean cube

> [Study 09](../paired-tests/README.md) updates the calculators and the first-half results. The analytic proof reaches 126. The computer-assisted proof reaches 277 and every odd dimension through 341. The study below retains its historical scope.

**Square Sinks · 31 December 2026 · Research draft for review**

[Краткое объяснение на русском](docs/Half-Cube-RU.pdf) · [Калькулятор](docs/Half-Cube-Lab.html) · [Proofs](docs/Half-Cube.pdf) · [Earlier tree reduction](docs/Cube-Risk.pdf)

The unknown input is a unique-sink orientation of the Boolean cube. The algorithm commits to exactly $q$ edge queries before it receives any information. It then gets their directions and the sinks of all labelled squares. It must decide decomposability. Randomisation is allowed at both stages. The free square profile is exact and promised to be realisable.

> **Update from [study 06](../link-counts/README.md).** The later argument resolves the gap in dimension 50 and extends complete first-half coverage through dimension 79. The two PDFs here retain the original study 05 results. The calculator uses the later bounds described above.

## Main claims of study 05

Put $M=n2^{n-1}$ and $p=q/M$. In the following ranges the optimal worst-case probability of error equals $(1-p)/2$.

| Dimensions | Budgets covered |
| --- | --- |
| Every $n\ge3$ | $0\le p\le473/1024$ and $(n-3)/(2n)\le p\le1/2$ |
| 3 through 49 and 51, 53, 55, 57, 59 | Every $0\le p\le1/2$ |

These are sufficient ranges. The [block table](data/tiles.csv) has additional endpoints. At $n=50$ the interval $473/1024<p<206927/446592$ was left open by these constructions. See [the direct proof on page 5](../link-counts/docs/Link-Counts.pdf) for its resolution. To disprove the conjecture one needs a strict lower bound against all admissible batch laws for some instance.

A separate negative result concerns the law that chooses whole directions in one uniform facet. On the 33-cube with 10 directions its optimal error exceeds $14/33$ by at least $20357/532225980$. Another law attains $14/33$. Page 8 establishes an infinite family where that restricted law fails.

## Run the checks

Use Python 3.10+ from the package root. The following commands need only its standard library. The main verifier can take several minutes. It prints a line after completing each projection.

```sh
python3 code/check.py
python3 code/audit.py
python3 code/obstruction.py
python3 code/eight.py
```

- [check.py](code/check.py) reads the compressed integer weights, recomputes capacities and all block intervals, then checks the two finite obstructions. [Recorded output](data/verified.txt).
- [projections.py](code/projections.py) handles each of 23 masks and every unlabelled tree for that mask. The 3,380 pairs of masks and trees use 632,502 nonzero integer weights. No floating point arithmetic is used for certificate acceptance.
- [tiles.py](code/tiles.py) uses 0 to 6 split directions and searches $0\le h\le5$. It computes the union connected to $h=0$. Each line of [tiles.csv](data/tiles.csv) lists the dimension, a sufficient initial fraction, the largest connected offset found, the resulting start of the upper band and whether they meet. Different block counts represent exact budgets.
- [audit.py](code/audit.py) checks 732,216 small placement and threshold combinations and enumerates 111,210 small arm tests directly. It also checks 4,700 signed examples and 1,800 block averages with fixed seeds. These serve as tests of the proof and implementations. [Recorded output](data/audit.txt).
- [obstruction.py](code/obstruction.py) computes the generating polynomials and the exact gaps. [Recorded output](data/obstruction.txt).
- [eight.py](code/eight.py) independently evaluates the eight whole-direction counts and all 155 former open budgets in the earlier finite game. For budgets 293–320 and 321–384 it counts placements of the first and second masks, respectively. Crossings along distinct axes have independent half-samples. The probability of missing the black interior edges is hypergeometric. For budgets 385–447 it interpolates the last facet direction. The check regenerates 89 moments and 74,009 rows without reading the projection weights. [Recorded output](data/eight.txt).

### Certificate format

Each line of the decompressed [covers.json.gz](data/covers.json.gz) has the form `[d, w, goal, rows]`. A row is `[parents, denominator, entries]`. The j-th edge joins vertex j to its parent, with j starting at 1. Each entry is `[component_mask, numerator]`. The bit at position i selects vertex i. Use the entry as numerator divided by the row denominator in units of $1/(d!4^d)$. Missing entries have weight zero. Each row is checked against the exact capacity and the common goal at every site. Every stored denominator is 1.

The optional [build.py](code/build.py) can regenerate feasible witnesses with NumPy and SciPy. It overwrites the local certificate, so run it in a copy if retaining byte-identical evidence matters. The search used Python 3.12.16, NumPy 2.3.5 and SciPy 1.17.0. The optimiser only proposes weights. The exact verifier checks every proposed witness. A different solver version can select a different optimal face.

### Documents and calculator

Open [Half-Cube-Lab.html](docs/Half-Cube-Lab.html) locally in a modern browser. It uses integer arithmetic for inputs and decisions. The percentage display rounds. In an open interval it returns a valid upper bound by ignoring extra observations beyond the last proved lower-budget endpoint. It covers dimensions 3 to 360, restricted to the first half of the budget range. The full problem includes larger budgets.

To reproduce the documents, compile [Half-Cube.tex](docs/Half-Cube.tex) twice with XeLaTeX and Latin Modern. Run [brief_ru.py](docs/brief_ru.py) in the docs directory with ReportLab and PLEX_DIR pointing to the regular and bold IBM Plex Sans TTFs named in the script. Rebuild the calculator with `python3 docs/lab.py`. The offline calculator requires no data files. The optional `node code/lab_test.js` compares both modes with the sibling Python calculator in 11,534 numeric cases and checks input events using a lightweight DOM stub. This test does not render a browser.

### Provenance

The underlying reconstruction and realisation theorem is in the enclosed [Cube Risk](docs/Cube-Risk.pdf), pp. 2–3. Earlier results and the two reused modules, shapes.py and formula.py, come from [Square Sinks v0.2](https://github.com/FrankFMY/square-sinks/tree/v0.2/studies/cube-risk). This is a separate follow-up draft. No independent review or priority determination has been made.

Artem Prianishnikov initiated and directed the project, proposed randomised testing and requested the generalisation. OpenAI’s ChatGPT developed the mathematical arguments, implemented and ran the computations and prepared the documents.
