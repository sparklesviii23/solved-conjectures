const assert = require("node:assert/strict");
const V=Array.from({length:729},(_,i)=>Array.from({length:6},(_,j)=>Math.floor(i/3**j)%3));
const enc=v=>v.reduce((s,x,j)=>s+x*3**j,0), neg=x=>(3-x)%3;
const G=[];
for(let j of [0,1]) for(let h of [0,1]) for(let k of [0,1])
 for(let a=0;a<4;a++) for(let b=0;b<4;b++) for(let c=0;c<4;c++)
  G.push({a,b,c,h,k,f(v){
    let w=v.slice();
    for(const [i,r] of [[0,a],[2,b],[4,c]]) for(let q=0;q<r;q++)
      [w[i],w[i+1]]=[neg(w[i+1]),w[i]];
    if(j){w[0]=neg(w[0]);w[2]=neg(w[2]);}
    if(h){w[0]=neg(w[0]);w[4]=neg(w[4]);}
    return k?[w[2],w[3],w[0],w[1],w[4],w[5]]:w;
  }});
const dirs=V.filter(v=>v.filter(x=>x===1).length===1 && v.every(x=>x<2));
assert.equal(new Set(G.map(({f})=>dirs.map(v=>enc(f(v))).join(","))).size,512);
for(const tag of ["full","000","001","010","011","100","101","110","111"]){
  const [r,s,t]=[...tag].map(Number);
  const K=G.filter(({a,b,c,h,k})=>tag==="full"||!( (r*(a+b)+s*c+t*h+k)%2));
  assert.equal(K.length, tag==="full"?512:256);
  const orbit=Array(729).fill(-1);
  for(let i=0;i<729;i++) if(orbit[i]<0) for(const {f} of K) orbit[enc(f(V[i]))]=i;
  const misses=Array.from({length:6},(_,j)=>V.filter((v,i)=>{
    const w=v.slice(); w[j]=neg(w[j]);
    return orbit[i]!==orbit[enc(w)];
  }).length);
  assert.deepEqual(misses,tag==="011"?[0,0,0,0,192,192]:[0,0,0,0,0,0]);
}
console.log("Passed: nine six-dimensional orbit partitions and all 39,366 axis-reflection tests.");
