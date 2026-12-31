/* Headless arithmetic and event tests without a browser. Use Node.js 18+. */
const fs = require('node:fs'), vm = require('node:vm'), path = require('node:path');
const assert = require('node:assert/strict');
const html = fs.readFileSync(path.join(__dirname,'../docs/Half-Cube-Lab.html'),'utf8');
const js = html.split('<script>')[1].split('</script>')[0];
const elements = Object.fromEntries([...html.matchAll(/\bid="([^"]+)"/g)].map(m=>[m[1],{style:{}}]));
const buttons = [...html.matchAll(/data-n="(\d+)" data-q="(\d+)"/g)].map(m=>({dataset:{n:m[1],q:m[2]}}));
const map = {};
elements.n.value='8';
elements.q.value='301';
const sandbox = {document:{getElementById:id=>elements[id],querySelectorAll:()=>buttons,querySelector:()=>map}};
vm.runInNewContext(js, sandbox);
const out = ()=>elements.fraction.textContent;
assert.equal(out(),'723/2048');
buttons[1].onclick();
assert.equal(out(),'14/33');
buttons[2].onclick();
assert.ok(!out().includes("≤"));
buttons[3].onclick();
assert.ok(!out().includes('≤'));
buttons[4].onclick();
assert.ok(!out().includes("≤"));
buttons[5].onclick();
assert.ok(!out().includes("≤"));
buttons[6].onclick();
assert.ok(!out().includes("≤"));
buttons[7].onclick();
assert.ok(!out().includes("≤"));
elements.analytic.checked=true;
elements.analytic.onchange();
assert.ok(out().includes("≤"));
elements.analytic.checked=false;
buttons[8].onclick();
assert.ok(out().includes("≤"));
elements.half.onclick();
assert.equal(out(),'1/4');
elements.q.value='-1';
elements.q.oninput();
assert.ok(map.hidden);
// Compare the BigInt implementation with Python's exact fractions. Also
// test historical examples and both neighbours of every interval boundary.
const {execFileSync}=require("node:child_process");
const expected=JSON.parse(execFileSync(process.env.PYTHON||"python3",["-c",`
from optimal import first_half_bands,cube_size
import json
def points(n,a):
    M=cube_size(n)
    return [[str(-((-l*M)//1)),str(r*M//1)] for l,r in first_half_bands(n,a)]
print(json.dumps([[points(n,a) for n in range(3,361)] for a in (False,True)]))
`],{cwd:path.join(__dirname,"../../cube-risk/code"),encoding:"utf8"}));
let count=0;
for(const mode of [0,1]) for(let n=3;n<=360;n++){
 const M=BigInt(n)*2n**BigInt(n-1);
 const spans=expected[mode][n-3].map(p=>p.map(BigInt));
 assert.equal(spans.length===1,mode?n<=126:!!(n<=277 || (n%2 && n<=341)));
 const budgets=new Set([0n,M/2n,M/3n,473n*M/1024n,15n*M/32n]);
 for(const x of spans.flat()) for(const delta of [-1n,0n,1n]) budgets.add(x+delta);
 for(const q of budgets){
  if(q<0n||q>M/2n) continue;
  elements.n.value=String(n);
  elements.q.value=String(q);
  elements.analytic.checked=!!mode;
  elements.analytic.onchange();
  assert.ok(!map.hidden);
  let known=spans.some(([a,b])=>a<=q&&q<=b);
  assert.equal(!out().includes("≤"),known,n+" "+q+" mode="+mode);
  const [x,y]=out().split(" ")[0].split("/").map(BigInt);
  assert.equal(2n*M*x,y*(M-q));
  if(!known){
   const [r,s]=out().split(" ").at(-1).split("/").map(BigInt);
   const lo=spans.filter(([a])=>a<=q).at(-1)[1];
   assert.equal(2n*M*r,s*(M-lo));
  }
  count++;
 }
}
console.log(count,"first-half calculator tests in two modes, dimensions 3 to 360");
