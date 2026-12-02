const assert = require("node:assert/strict");
const V = Array.from({length: 81}, (_,i) => [0,1,2,3].map(j=>Math.floor(i/3**j)%3));
const enc = v=>v.reduce((s,x,j)=>s+x*3**j,0);
const neg = x=>(3-x)%3;
const rot1 = ([a,b,c,d])=>[neg(b),a,c,d], rot2 = ([a,b,c,d])=>[a,b,neg(d),c];
const tau = ([a,b,c,d])=>[neg(a),b,neg(c),d], sw = ([a,b,c,d])=>[c,d,a,b];
const flip = (v,j)=>v.map((x,k)=>k===j?neg(x):x);
const dot = (v,w)=>v.reduce((s,x,j)=>s+x*w[j],0)%3;
const basis = [[1,0,0,0],[0,1,0,0],[0,0,1,0],[0,0,0,1]];
const reps = [[0,0,0,0],[1,0,0,0],[1,1,0,0],[1,0,1,0],[1,1,1,0],[2,1,1,0],[1,1,1,1]];
let O, full;
for(const [r,t] of [[null,null],[0,0],[0,1],[1,0],[1,1]]) {
  const maps=[];
  for(let j=0;j<2;j++) for(let k=0;k<2;k++)
    for(let a=0;a<4;a++) for(let b=0;b<4;b++) {
      if(r!==null && (r*(a+b)+t*j+k)%2!==0) continue;
      maps.push(v=>{
        for(let l=0;l<a;l++) v=rot1(v);
        for(let l=0;l<b;l++) v=rot2(v);
        if(j) v=tau(v);
        if(k) v=sw(v);
        return v;
      });
    }
  assert.equal(new Set(maps.map(f=>basis.map(v=>enc(f(v))).join(","))).size, r===null?64:32);
  if(r===null) full=maps;
  const orbit=v=>new Set(maps.map(f=>enc(f(v))));
  for(const v of V.slice(1)) {
    assert(maps.some(f=>{
      const dual=basis.map(e=>dot(f(e),v));
      return enc(dual)!==enc(v) && enc(dual)!==enc(v.map(neg));
    }));
  }
  const misses=[0,0,0,0];
  for(const v of V) for(let j=0;j<4;j++) {
    const bad=(r===1 && t===1 && (orbit(reps[4]).has(enc(v)) || orbit(reps[5]).has(enc(v))));
    if(!bad) assert(orbit(v).has(enc(flip(v,j))));
    if(!orbit(v).has(enc(flip(v,j)))) misses[j]++;
  }
  if(r===1 && t===1) {
    O=reps.map(v=>orbit(v)); assert.deepEqual(misses,[16,16,16,16]);
    assert(full.every(f=>V.some(v=>!orbit(v).has(enc(flip(f(v),0))))));
    assert(O[4].size===16 && Array.from(O[4]).every(v=>O[5].has(enc(tau(V[v])))));
  }
  else assert.deepEqual(misses,[0,0,0,0]);
}
assert.deepEqual(O.map(o=>o.size),[1,8,8,16,16,16,16]);
assert.equal(new Set(O.flatMap(o=>Array.from(o))).size,81);
const expected=[[1,8,8,16,16,16,16],[1,5,2,4,-2,-2,-8],[1,2,5,-8,-2,-2,4],
                [1,2,-4,1,-2,-2,4],[1,-1,-1,-2,7,-2,-2],[1,-1,-1,-2,-2,7,-2],
                [1,-4,2,4,-2,-2,1]];
assert.deepEqual(reps.map(w=>O.map(os=>{
  const c=[0,0,0];
  for(const i of os) c[dot(V[i],w)]++;
  assert.equal(c[1],c[2]);
  return c[0]-c[1];
})),expected);
const h=V.map((_,i)=>O[4].has(i)?1:O[5].has(i)?-1:0);
for(let f=0;f<128;f++){
  const vals=reps.map((_,j)=>(f>>j)&1), w=V.map((_,i)=>vals[O.findIndex(o=>o.has(i))]);
  let sum=0;
  for(let x=0;x<81;x++) for(let y=0;y<81;y++)
    sum+=w[x]*w[y]*h[enc(V[x].map((z,j)=>(z-V[y][j]+3)%3))];
  const q2=2*(vals[0]-vals[1]-vals[2]-2*vals[3]-2*vals[6])+5*(vals[4]+vals[5]);
  assert.equal(sum,(16*q2*(vals[4]-vals[5]) || 0));
  if(vals[4]!==vals[5]) assert.notEqual(sum,0);
}
console.log("Passed: five affine groups, orbit and dual tests, Fourier matrix, and 128 binary profiles.");
