"""Build the first-half calculator with exact integer endpoints."""
from pathlib import Path
import csv
import json

root = Path(__file__).resolve().parent
with open(root.parents[1]/'link-counts'/'data'/'coverage.csv') as src:
    table = {r['n']:r['band_start'] for r in csv.DictReader(src) if 96<=int(r['n'])<=100}
template = (root/'lab.template').read_text(encoding='utf8')
(root/'Half-Cube-Lab.html').write_text(template.replace('@BANDS@',json.dumps(table)),encoding='utf8')
