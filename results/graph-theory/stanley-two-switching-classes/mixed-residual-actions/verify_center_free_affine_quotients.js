console.log((()=>{
'use strict';
let n=0;
for(let d=4n;d<=20n;d++){
 const q=3n**d;
 if(5n*(q-1n)/2n<=5n+8n*d*(d+1n))throw Error('rank bound');
 n++;
}
const mod=x=>(x+30)%3;
for(let ci=0;ci<3;ci++)for(let cj=0;cj<3;cj++){
 const lhs=[cj,0,ci];
 const rhs=[mod(cj+ci),mod(2*ci),ci];
 if(lhs.every((x,i)=>x===rhs[i])!==(ci===0))throw Error('cocycle elimination');
 n++;
}
return n;
})());