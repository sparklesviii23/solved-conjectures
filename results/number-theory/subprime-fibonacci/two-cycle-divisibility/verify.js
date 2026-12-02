const assert = require("node:assert/strict");
const lim=2200, lpf=new Int32Array(lim+1);
for(let p=2;p<=lim;p++)if(!lpf[p])for(let n=p;n<=lim;n+=p)if(!lpf[n])lpf[n]=p;
const divisor=x=>{
  const z=Math.abs(x);
  assert(z<=lim);
  return z<=1||lpf[z]===z?1:lpf[z];
};
const step=(a,b,x,y)=>{
  const z=a*y+b*x;
  return z/divisor(z);
};
const prime=p=>Number.isSafeInteger(p)&&p>=2&&p<=lim&&lpf[p]===p;
let tested=0, unequal=0, negative=0;
for(let a=-24;a<=24;a++)if(a)for(let b=-24;b<=24;b++)
 for(let x=-32;x<=32;x++)for(let y=x+1;y<=32;y++){
  const actual=step(a,b,x,y)===x&&step(a,b,y,x)===y;
  if(actual) assert(x!==0&&y!==0&&(x%y===0||y%x===0));
  if(Math.abs(x)!==Math.abs(y)){
   const [u,v]=Math.abs(x)<Math.abs(y)?[x,y]:[y,x];
   const t=v/u,k=a/t,p=b+k,q=b+k*t*t;
   const predicted=Math.abs(u)>=2&&Number.isInteger(t)&&Number.isInteger(k)&&k>0
                    &&prime(p)&&prime(q)&&lpf[Math.abs(t)]>=p&&lpf[Math.abs(u)]>=q;
   assert.equal(actual,predicted);
   if(actual){unequal++;negative+=Number(b<0);}
  }
  tested++;
 }
assert.equal(step(6,-1,11,22),11);
assert.equal(step(6,-1,22,11),22);
assert.equal(step(0,1,2,3),2);
assert.equal(step(0,1,3,2),3);
console.log({tested,unequal,negative});
