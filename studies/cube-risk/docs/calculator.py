"""Generate the standalone Russian calculator from the verified tables."""
from pathlib import Path
import sys
import json
base=Path(__file__).resolve().parent
sys.path.insert(0,str(base.parent/'code'))
from optimal import known
rows={f'{n},{q}':str(z) for (n,q),z in sorted(known().items())}
text=(base/'calculator.template').read_text(encoding='utf-8')
assert text.count('@DATA@')==1
(base/'Cube-Risk-Lab.html').write_text(text.replace('@DATA@',json.dumps(rows,separators=(',',':'))),encoding='utf-8')
