"use strict";
(function () {
function bin(n,k){let z=1n;for(let i=1;i<=k;i++)z=z*BigInt(n+1-i)/BigInt(i);return z;}
let b=[];for(let n=2;n<=14;n++)for(let k=1;2*k<=n;k++)for(let r=1;r<=4;r++)if(bin(n,k)**BigInt(r)===14n)b.push([n,k,r]);
const T=1n<<188n;
const tests=[11232n*87178291200n**3n<T,864n*21840n**9n<T,864n*645120n**9n<T,8n*15n**4n>2n*864n,2n**14n>2n*5616n];
if(tests.some(x=>!x)||JSON.stringify(b)!=='[[14,1,1]]')throw Error('margin');
for(let h=1;h<=14;h++)if(Math.ceil((27*h/2)/h)!==14)throw Error('slice');
console.log({comparisons:tests.length,binomialActions:b});
})();
