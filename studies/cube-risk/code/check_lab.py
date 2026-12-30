"""Cross-check the exact JavaScript arithmetic against Python. Requires Node 18+."""
from pathlib import Path
import random
import json
import subprocess
from optimal import fast, generic_bounds, cube_size
if not __debug__:
    raise RuntimeError('Assertions must be enabled')

sample=[]
rng=random.Random(30122026)
for n in range(3,31):
    M=cube_size(n)
    if n<=12:
        points=range(M+1)
    else:
        points={0,M,M//2,(n-1)*(1<<(n-2)),n*M//(4*(n-1))}
        points|={i+offset for i in list(points) for offset in range(-10,11) if 0<=i+offset<=M}
        points=sorted(points|{rng.randrange(0,M+1) for _ in range(200)})
    for q in points:
        r,_=fast(n,q)
        a,b=generic_bounds(n,q) if r is None else (r,r)
        sample.append([n,q,str(a),str(b),r is not None])
text=(Path(__file__).resolve().parents[1]/'docs'/'Cube-Risk-Lab.html').read_text(encoding='utf-8')
code=text.split('<script>')[1].split('// UI')[0]
code+="""
const sample=JSON.parse(require('node:fs').readFileSync(0,'utf-8'));
for(const [n,q,a,b,exact] of sample){
 const r=risk(n,q);
 if(show(r.lo)!==a||show(r.hi)!==b||(r.why!=="range")!==exact)throw Error([n,q,a,b,show(r.lo),show(r.hi),r.why]);
}
console.log("Passed",sample.length,"exact JavaScript vs Python comparisons");
"""
subprocess.run(['node','-e',code],check=True,input=json.dumps(sample),text=True)
