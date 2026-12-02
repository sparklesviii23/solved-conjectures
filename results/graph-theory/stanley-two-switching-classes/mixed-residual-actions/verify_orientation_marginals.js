const assert = require("node:assert/strict");
const V=Array.from({length:81},(_,i)=>[0,1,2,3].map(j=>Math.floor(i/3**j)%3));
const enc=v=>v.reduce((a,x,j)=>a+x*3**j,0), neg=x=>(3-x)%3;
const K=[];
for(let a=0;a<4;a++)for(let b=0;b<4;b++)for(let j of [0,1])for(let k of [0,1]){
  if((a+b+j+k)%2) continue;
  K.push({a,b,f:([x,y,z,w])=>{
    for(let i=0;i<a;i++)[x,y]=[neg(y),x];
    for(let i=0;i<b;i++)[z,w]=[neg(w),z];
    if(j){x=neg(x);z=neg(z);}
    return k?[z,w,x,y]:[x,y,z,w];
  }});
}
const orbit=(s,G)=>new Set(G.map(({f})=>enc(f([...s].map(Number)))));
const O=["0000","1000","1100","1010","1110","2110","1111"].map(s=>orbit(s,K));
const row=U=>{
  const r=Array(7).fill(0);
  for(const z of U) for(const [e,m] of [[[1,1,1,1],1],[[2,1,1,1],-1]]){
    const c=enc(V[z].map((x,i)=>(x+e[i])%3));
    r[O.findIndex(o=>o.has(c))]+=m;
  }
  return r;
};
const R=["1000","1100","1110","1111"].map(s=>row(orbit(s,K.filter(({a,b})=>!(a%2||b%2)))));
assert.deepEqual(R,[[0,0,0,0,-1,1,0],[0,0,1,0,-1,-1,1],
                    [0,1,1,-2,-1,0,1],[1,-4,2,4,-2,-2,1]]);
assert.deepEqual(row(new Set([1,2,9,18])),R[0]);
const c=[21,3,12,1];
assert.deepEqual(O.map((o,j)=>o.size-R.reduce((s,r,i)=>s+c[i]*r[j],0)),[0,0,-9,36,54,0,0]);
console.log("Passed: four exact orientation-normalized count differences.");
