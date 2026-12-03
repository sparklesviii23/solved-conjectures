"use strict";
(function () {
function f(n){let a=1n;for(let i=2;i<=n;i++)a*=BigInt(i);return a;}
let best=0n,hist=0;
function go(a,n){if(a.length===5){a=[...a,n];let q=a[2]+a[3],g=(120n/(a.reduce((p,x)=>p*f(x),1n)))<<BigInt(q);if(g>best)best=g;hist++;return;}for(let j=0;j<=n;j++)go([...a,j],n-j);}
go([],5);
const A=303264n,T=1n<<201n;
const tests=[A*120n**9n<T,A*20n**27n<T,2n*A*120n**9n<2n**101n,2n**202n>(2n*A)**10n,best===480n];
if(tests.some(x=>!x))throw Error('margin');console.log({margins:tests.length,hist,maxOrbit:String(best)});
})();
