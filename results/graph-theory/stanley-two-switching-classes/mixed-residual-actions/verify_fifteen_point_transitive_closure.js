"use strict";
(function () {
function bin(n,k){let z=1n;for(let i=1;i<=k;i++)z=z*BigInt(n+1-i)/BigInt(i);return z;}
let b=[];for(let n=2;n<=15;n++)for(let k=1;2*k<=n;k++)for(let r=1;r<=4;r++)if(bin(n,k)**BigInt(r)===15n)b.push([n,k,r]);
const T=1n<<201n,A=23328n;
const tests=[A*(15n*14n*13n*11n)**9n<T,A*720n**9n<T,A*933120n**9n<T,303264n*1307674368000n**3n<T,16n**4n*9n>2n*A];
for(let m=25;m<=301;m+=2)if(303264n*(1n<<BigInt(9*(m-1)))>=(1n<<BigInt((27*m-3)/2)))throw Error('large primitive margin');
if(tests.some(x=>!x)||JSON.stringify(b)!=='[[6,2,1],[15,1,1]]')throw Error('primitive margin');
console.log({tests:tests.length,binomialActions:b});
})();
