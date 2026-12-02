const assert = require("node:assert/strict");
const V=Array.from({length:81},(_,i)=>[0,1,2,3].map(j=>Math.floor(i/3**j)%3));
const neg=x=>(3-x)%3;
for(const [r,t] of [[null,null],[0,0],[0,1],[1,0],[1,1]]){
  const maps=[];
  for(let a=0;a<4;a++)for(let b=0;b<4;b++)for(let j of [0,1])for(let k of [0,1]){
    if(r!==null&&(r*(a+b)+t*j+k)%2) continue;
    maps.push(([x,y,z,w])=>{
      for(let i=0;i<a;i++)[x,y]=[neg(y),x];
      for(let i=0;i<b;i++)[z,w]=[neg(w),z];
      if(j){x=neg(x);z=neg(z);}
      return k?[z,w,x,y]:[x,y,z,w];
    });
  }
  for(const v of V.slice(1)){
    const O=maps.map(f=>f(v));
    const ortho=V.filter(w=>O.every(u=>u.reduce((s,x,j)=>s+x*w[j],0)%3===0)).length;
    const onePlane=v.slice(0,2).every(x=>x===0)||v.slice(2).every(x=>x===0);
    assert.equal(ortho,(r===0&&t===0&&onePlane)?9:1);
  }
}
console.log("Passed: spans of all 400 nonzero vector orbits.");
