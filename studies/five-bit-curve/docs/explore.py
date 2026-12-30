"""Generate a self-contained, offline reader for the rational output tables."""
from pathlib import Path
import json
import csv
folder=Path(__file__).resolve().parent
data=folder.parent/'data'
def records(file):
    return list(csv.DictReader((data/file).open(encoding='utf-8')))
rows=records('curve.csv')
certs=json.loads((data/'certs.json').read_text(encoding='utf-8'))
for d in rows:
    m=int(d['m'])
    pats=certs[m-1]['design'] if m else [dict(weight='1',mask=[0]*32)]
    d['design']=[[t['weight'],''.join(chr(65+s) for s in t['mask'])] for t in pats]
page=(folder/'explore.template').read_text(encoding='utf-8')
page=page.replace('__DATA__',json.dumps(rows,separators=(',',':'))).replace(
    '__DIMS__',json.dumps(records('criterion.csv'),separators=(',',':')))
(folder/'Five-Bit-Lab.html').write_text(page,encoding='utf-8')
