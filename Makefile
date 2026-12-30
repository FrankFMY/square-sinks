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

full: verify test pairs five risk lab
