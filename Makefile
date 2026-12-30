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
