"use strict";
(function () {
function F(n){let a=1n;for(let i=2;i<=n;i++)a*=BigInt(i);return a;}
const t=[
11232n*40320n**3n<2n**107n,
864n*1152n**9n<2n**107n,
864n*384n**9n<2n**107n,
5n*9n**4n>2n*864n,
F(9)>2n*11232n,
11232n*8n**9n*4n**27n<2n**107n,
11232n*24n**9n*2n**27n<2n**107n,
3n**54n>2n*11232n*24n**9n];
if(t.includes(false))throw Error('margin');
for(let d=2;d<=4;d++)if(d*(d-1)%7===0)throw Error('design');
console.log({tests:t.length,orders:t});
})();
