"use strict";
(function () {
const a=303264n,T=1n<<201n,U=2n*a*2n**9n;
const tests=[a*2n**27n*120n**9n<T,a*120n**9n<T,2n**202n>U**7n,1759218604441600n>U];
const edges=[];for(let i=0;i<5;i++)for(let j=i+1;j<5;j++)edges.push((1<<i)|(1<<j));
let x=edges[0],intersection=0,disjoint=0;
for(let y of edges.slice(1))if(x&y)intersection++;else disjoint++;
if(tests.some(z=>!z)||edges.length!==10||intersection!==6||disjoint!==3)throw Error('margin');
console.log({margins:tests.length,quotient:String(U),intersection,disjoint});
})();
