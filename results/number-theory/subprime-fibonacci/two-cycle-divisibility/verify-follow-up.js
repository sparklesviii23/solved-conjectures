const assert = require("node:assert/strict");
const lpf=n=>{n=Math.abs(n);for(let p=2;p*p<=n;p++)if(n%p===0)return p;return n;};
const prime=n=>n>=2&&lpf(n)===n;
const C=n=>{const p=lpf(n);return p>=2&&p<Math.abs(n)?n/p:n;};
let cases=0;
for(let s=1;s<=10;s++)for(let sign of [-1,1]){
 const a=sign*2**s;
 for(let j=1;j<=s;j++){
  const t=sign*2**j,k=a/t,b=2-k,q=b+k*t*t;
  const good=prime(q);
  assert.equal(good,j===s&&prime(4**s+1));
  if(good){assert.equal(C(a*q+b*t*q),t*q);assert.equal(C(a*t*q+b*q),q);}
  cases++;
 }
}
let family=0;
for(let q=11;q<=1000;q+=6)if(prime(q)){
 const k=(q-2)/3,a=2*k,b=2-k;
 assert(b<0);
 assert.equal(C(a*q+b*2*q),2*q);
 assert.equal(C(a*2*q+b*q),q);
 family++;
}
console.log({cases,family});
