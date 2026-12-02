const assert = require("node:assert/strict");let p=9n;
for(let b=1n;b<=20n;b++,p*=9n){
 let fac=1n;for(let i=1n;i<=b;i++)fac*=i;
 if(b<=3n) assert(6n**(p/3n)*4n**b*fac<2n**((3n*p-3n)/2n));
 if(b>=2n) assert(p+2n*b+b*(b-1n)/2n<(3n*p-3n)/2n);
}
console.log("Passed: exact primitive-fiber order bounds and small endpoints.");
