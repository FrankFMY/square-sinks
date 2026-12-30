"""Generate the self-contained half-budget calculator from the verified table."""
from pathlib import Path
import csv
import json

root = Path(__file__).resolve().parent
with open(root.parent/'data'/'tiles.csv') as src:
    table = {r['n']:r['band_start'] for r in csv.DictReader(src) if int(r['n'])>=12}

from fractions import Fraction as F
with open(root.parents[1]/'link-counts'/'data'/'coverage.csv') as src:
    table.update({r['n']:r['band_start'] for r in csv.DictReader(src)})
for n in range(101,129):
    j=(n-1).bit_length()
    k=j+1+j%2
    table[str(n)]=str(F(n-3-F(1,2*k),2*n))

template = (root/'lab.template').read_text(encoding='utf8')
(root/'Half-Cube-Lab.html').write_text(template.replace('@BANDS@',json.dumps(table)),encoding='utf8')
