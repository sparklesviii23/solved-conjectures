"use strict";
(function () {
const a=303264n,b=23328n,T=1n<<201n;
const tests=[a*6n**9n*10n**27n<T,a*6n**9n*5n**27n<T,b*(6n*10n**3n)**9n<T,2n*a*6n**9n<2n*6n**20n,2n*a*6n**3n<4n*6n**13n,2n*b*6n**9n>4n*6n**13n];
let profiles=new Map();for(let x=0;x<32;x++){let rot=x, orbit=x,k=0,e=0;for(let i=0;i<5;i++){k+=(x>>i)&1;e+=((x>>i)&(x>>((i+1)%5)))&1;rot=((rot<<1)|(rot>>4))&31;orbit=Math.min(orbit,rot);}const key=[k,e].join(',');if(profiles.has(key)&&profiles.get(key)!==orbit)throw Error('profile');profiles.set(key,orbit);}
if(tests.some(x=>!x)||profiles.size!==8)throw Error('comparison');
console.log({comparisons:tests.length,subsets:32,profiles:profiles.size});
})();
