PYTHON ?= python3
.PHONY: test example census stress paper verify

test: example census stress

example:
	$(PYTHON) examples/three_bit.py

census:
	$(PYTHON) experiments/reproduce.py

stress:
	$(PYTHON) experiments/stress.py

verify:
	sha256sum -c SHA256SUMS

paper:
	cd paper && xelatex -interaction=nonstopmode -halt-on-error Square-Sinks.tex
	cd paper && xelatex -interaction=nonstopmode -halt-on-error Square-Sinks.tex

JOBS ?= 2
export PYTHONDONTWRITEBYTECODE = 1
.PHONY: quick full pairs five risk lab

quick:
	$(PYTHON) paper/curve.py --check
	$(PYTHON) studies/paired-tests/code/bounds.py
	$(PYTHON) studies/paired-tests/code/layers.py
	$(PYTHON) studies/white-regions/code/check.py
	$(PYTHON) studies/branch-weights/code/check.py
	$(PYTHON) studies/link-counts/code/stress_links.py
	$(PYTHON) examples/three_bit.py
	$(PYTHON) studies/before-the-profile/reproduce.py --quick
	$(PYTHON) studies/five-bit-curve/code/verify.py --quick
	$(PYTHON) studies/cube-risk/code/q5_audit.py --quick
	$(PYTHON) studies/cube-risk/code/four.py
	$(PYTHON) studies/cube-risk/code/signed.py
	$(PYTHON) studies/cube-risk/code/stress.py

pairs:
	$(PYTHON) studies/before-the-profile/reproduce.py

five:
	$(PYTHON) studies/five-bit-curve/code/verify.py --jobs $(JOBS)
	$(PYTHON) studies/five-bit-curve/code/criterion.py

risk:
	$(PYTHON) studies/cube-risk/code/faces.py
	$(PYTHON) studies/cube-risk/code/check_ranges.py
	$(PYTHON) studies/cube-risk/code/bands.py
	$(PYTHON) studies/cube-risk/code/signed.py
	$(PYTHON) studies/cube-risk/code/four.py
	$(PYTHON) studies/cube-risk/code/stress.py
	$(PYTHON) studies/cube-risk/code/series.py
	$(PYTHON) studies/cube-risk/code/corners.py
	$(PYTHON) studies/cube-risk/code/q5_audit.py --jobs $(JOBS)

lab:
	$(PYTHON) studies/cube-risk/code/check_lab.py

full: verify test pairs five risk lab coverage

.PHONY: half links coverage

half:
	$(PYTHON) studies/half-cube/code/check.py
	$(PYTHON) studies/half-cube/code/audit.py
	$(PYTHON) studies/half-cube/code/eight.py
	node studies/half-cube/code/lab_test.js

links:
	$(PYTHON) studies/link-counts/code/check_cli.py
	$(PYTHON) studies/link-counts/code/verify.py
	$(PYTHON) studies/link-counts/code/stress_links.py

.PHONY: branches
branches:
	$(PYTHON) studies/branch-weights/code/check.py
	$(PYTHON) studies/branch-weights/code/stress.py

coverage: half links branches gates paired

.PHONY: gates
gates:
	$(PYTHON) studies/white-regions/code/check.py
	$(PYTHON) studies/white-regions/code/stress.py

.PHONY: paired
paired:
	$(PYTHON) studies/paired-tests/code/coupled.py
	$(PYTHON) studies/paired-tests/code/bounds.py
	$(PYTHON) studies/paired-tests/code/layers.py
	$(PYTHON) studies/paired-tests/code/stress.py

.PHONY: overview
overview:
	$(PYTHON) paper/curve.py
	cd paper && xelatex -interaction=nonstopmode -halt-on-error Query-Timing.tex
	cd paper && xelatex -interaction=nonstopmode -halt-on-error Query-Timing.tex
