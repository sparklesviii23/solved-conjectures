"use strict";
(function () {
const a=864n,T=1n<<188n;
const tests=[a*BigInt(2*14**2)**9n<T,a*336n**9n<T,a*20160n**9n<T,a*112896n**9n<T,a*40320n**9n<T,a*98n**9n<T,8n**9n>2n*a*2n**9n];
let triples=[];for(let i=1;i<8;i++)for(let j=i+1;j<8;j++){let k=i^j;if(k>j)triples.push([i,j,k]);}
const line=(a,b)=>triples.find(v=>v.includes(a)&&v.includes(b)).find(x=>x!==a&&x!==b);
let bases=0;
for(let a=1;a<8;a++)for(let b=1;b<8;b++)for(let c=1;c<8;c++)if(a!==b&&c!==a&&c!==b&&c!==line(a,b)){
 if(new Set([a,b,c,line(a,b),line(a,c),line(b,c)]).size!==6)throw Error('Steiner frame');
 bases++;
}
if(tests.some(x=>!x)||bases!==168)throw Error('margin');console.log({margins:tests.length,bases});
})();
