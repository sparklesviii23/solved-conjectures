const assert = require("node:assert/strict");
const phase=[[6,-1,3,-8,1],[2,-5,15,-4,1],[10,-3,5,-26,2],[4,-21,35,-8,2]];
const mod=(a,M)=>(a%M+M)%M;
const inverse=(x,M)=>{
  x=mod(x,M); for(let v=1;v<M;v+=2)if(x*v%M===1)return v;
  throw Error("nonunit");
};
const back=([a,b,c,d],s,M)=>mod((a+b*s)*inverse(c*s+d,M),M);
for(const q of phase)for(let t=2;t<=10;t++){
 const h=q[4],M=2**(t+h);
 const got=new Set(Array.from({length:2**(t-1)},(_,i)=>back(q,2*i+1,M)));
 assert.equal(got.size,2**(t-1));
 assert([...got].every(x=>mod(x,2**(h+1))===1+2**h));
}
for(let a of phase)for(let b of phase)for(let c of phase){
 const h=a[4]+b[4]+c[4],M=2**(h+5);
 const S=new Set(Array.from({length:16},(_,i)=>back(a,back(b,back(c,2*i+1,M),M),M)));
 assert.equal(S.size,16);
 assert.equal(new Set([...S].map(x=>mod(x,2**(h+1)))).size,1);
}
console.log("Passed: 36 phase and 64 three-phase cylinder residue checks.");
