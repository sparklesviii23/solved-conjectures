const assert = require("node:assert/strict");
const inv=(x,M)=>{x=(x%M+M)%M;for(let i=1;i<M;i+=2)if(x*i%M===1)return i;throw Error();};
const r=(a,b,M)=>((a*inv(b,M))%M+M)%M;
for(let s=1;s<1024;s+=2){
 const A=x=>r(6-x,3*x-8,1024),D=x=>r(4-21*x,35*x-8,1024);
 assert.equal(A(A(s))%8,3);
 assert.equal(D(s)%8,5);
}
const cross=(x,y,u,v)=>x*v-y*u;
for(let X of [8,16,24,32]){
 const H=Math.ceil(Math.log2(2*X*X))+1;
 const M=2**(H+1),seen=new Map();
 for(let x=1;x<=X;x+=2)for(let y=1;y<=X;y+=2){
  const k=r(y,x,M);
  if(seen.has(k)) {const [u,v]=seen.get(k);assert.equal(cross(x,y,u,v),0);}
  else seen.set(k,[x,y]);
 }
}
console.log("Passed: 512 exact separation checks and four rational-height residue audits.");
