"use strict";
(function () {
const a=303264n,T=1n<<201n;
const tests=[a*82944n**9n<T,a*3840n**9n<T,a*120n**9n<T,a*20n**27n<T,2n*a*120n**9n<2n**101n];
let rows=[];for(let d=1;d<=2;d++)for(let r of [1,2,5,10]){let n=10/r,m=d===1?5:10;if(r<=10&&n<=m&&n%5===0)rows.push([d,r,n]);}
if(tests.some(x=>!x)||JSON.stringify(rows)!=='[[1,2,5],[2,1,10],[2,2,5]]')throw Error('margin');console.log({margins:tests.length,rows});
})();
