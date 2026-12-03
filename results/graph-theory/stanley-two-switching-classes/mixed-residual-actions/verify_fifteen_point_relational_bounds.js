"use strict";
(function () {
const a=303264n,b=23328n,T=1n<<201n;
const tests=[b*933120n**9n<T,b*77760n**9n<T,2n*b*3n**9n<4n*6n**13n,2n*2591n*6n**9n<4n*6n**13n,2n*2592n*6n**9n===4n*6n**13n];
let sizeSolutions=0;
for(let a0=1;a0<=5;a0++)for(let a1=1;a1<=5;a1++)for(let a2=1;a2<=5;a2++)for(let a3=1;a3<=5;a3++)for(let a4=1;a4<=5;a4++){let x=[a0,a1,a2,a3,a4];if(x.every((_,i)=>x[(i+4)%5]+x[(i+1)%5]===6)){if(x.some(v=>v!==3))throw Error('class sizes');sizeSolutions++;}}
if(tests.some(x=>!x)||sizeSolutions!==1)throw Error('margin');console.log({comparisons:tests.length,sizeSolutions});
})();
