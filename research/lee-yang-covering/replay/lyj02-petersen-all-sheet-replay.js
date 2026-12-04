// Node 18 or later. Exact witness signs for all three 2+2 split graph types.
"use strict";
const assert = require("node:assert/strict");
const P = [[0,0,0],[0,0,1],[0,1,0],[0,1,1],[0,1,2]];
const A=157n,B=1000n,spin=[-1,1];
const add=([a,b],[c,d])=>[a+c,b+d], mul=([a,b],[c,d])=>[a*c-b*d,b*c+a*d];
const C=s=>[B,A*BigInt(s)], weight=(w,c)=>[w*c[0],w*c[1]];
const pend = Object.fromEntries(spin.map(t=>[t,spin.reduce((acc,s)=>
  add(acc,weight(t===s?4n:1n,mul(C(s),spin.reduce((a,v)=>
    add(a,weight(s===v?8n:1n,C(v))),[0n,0n])))),[0n,0n])]));
const sts=[];
for(let z=0;z<64;z++) {
  const s=Array.from({length:6},(_,j)=>(z>>j&1)?1:-1);
  const w=8n**BigInt([0,1,2].filter(h=>s[2*h]===s[2*h+1]).length);
  sts.push([s,weight(w,s.reduce((a,v)=>mul(a,C(v)),[1n,0n]))]);
}
// One zero-field-free complex terminal message: g lists the three half-spin
// signs as three bits; the selected partition determines which coincide.
const msg=new Map();
for(let code=0;code<8;code++)for(let pattern=0;pattern<5;pattern++)for(let ext=0;ext<2;ext++){
  const g=P[pattern],h=[0,1,2].map(j=>(code>>j&1)?1:-1);
  let u=[1n,0n];
  for(let l=0;l<=Math.max(...g);l++){
    const indices=[0,1,2].filter(i=>g[i]===l);let m=[0n,0n];
    for(const v of spin){
      const w=4n**BigInt(indices.filter(i=>h[i]===v).length);
      let q=weight(w,C(v));
      if(ext)for(let d=indices.length;d<3;d++)q=mul(q,pend[v]);
      m=add(m,q);
    }
    u=mul(u,m);
  }
  msg.set(10*code+2*pattern+ext,u);
}
let ncase=0;
for(let a=1;a<4;a++)for(let b=1;b<4;b++)for(let c=1;c<4;c++){
  const split=[a,b,c];
  const states=sts.map(([s,w])=>[w,[0,1,2,3].map(n=>
    [0,1,2].reduce((v,h)=>v+((s[2*h+(n!==0&&n!==split[h]?1:0)]===1?1:0)<<h),0))]);
  for(let i=0;i<5;i++)for(let j=0;j<5;j++)for(let k=0;k<5;k++){
    if(i+j+k===0)continue;
    const types=[0,i,j,k], sizes=types.map(ix=>1+Math.max(...P[ix]));
    const expand=sizes.indexOf(Math.max(...sizes));
    let total=[0n,0n];
    for(const [w,codes] of states){
      let z=w;
      for(let n=0;n<4;n++)z=mul(z,msg.get(10*codes[n]+2*types[n]+(n===expand?1:0)));
      total=add(total,z);
    }
    assert.equal(total[1],0n); assert(total[0]<0n); ncase++;
  }
}
assert.equal(ncase,3348);
let z=[1n,0n];for(let j=0;j<10;j++)z=mul(z,[B,A]);assert(z[0]>0n);
console.log("PASS: 3348 strict signs (all 124 nontrivial local patterns x 27 splits).");
