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
assert.ok(out().includes('≤'));
elements.half.onclick();
assert.equal(out(),'1/4');
elements.q.value='-1';
elements.q.oninput();
assert.ok(map.hidden);
const bands = new Map(fs.readFileSync(path.join(__dirname,'../data/tiles.csv'),'utf8').trim().split('\n').slice(1).map(x=>{
 const [n,,,start] = x.split(',');
 return [Number(n),start];
}));
for(const row of fs.readFileSync(path.join(__dirname,'../../link-counts/data/coverage.csv'),'utf8').trim().split('\n').slice(1)){
 const [n,,start]=row.split(',');
 bands.set(Number(n),start);
}
for(let n=101;n<=128;n++){
 const j=Math.ceil(Math.log2(n)),k=j+1+j%2;
 bands.set(n,((n-3)*2*k-1)+'/'+(4*n*k));
}
let count=0;
for(let n=3;n<=128;n++){
 const M = BigInt(n)*2n**BigInt(n-1);
 const [a,b=1n] = (bands.get(n) || (n-3)+'/'+(2*n)).split('/').map(BigInt);
 const upper = n<12 ? 0n : (M*a+b-1n)/b;
 const lower = M*473n/1024n;
 for(const q of new Set([0n,M/2n,lower,lower+1n,upper-1n,upper,upper+1n,M/3n])){
  if(q<0n || q>M/2n) continue;
  elements.n.value=String(n);
  elements.q.value=String(q);
  elements.q.oninput();
  assert.ok(!map.hidden);
  const known = q<=lower || q>=upper;
  assert.equal(!out().includes('≤'),known);
  const [x,y]=out().split(' ')[0].split('/').map(BigInt);
  assert.equal(2n*M*x,y*(M-q));
  if(!known){
   const [r,s]=out().split(' ').at(-1).split('/').map(BigInt);
   assert.equal(2n*M*r,s*(M-lower));
  }
  count++;
 }
}
console.log(count,'exact boundary and sample tests in dimensions 3 to 128');
