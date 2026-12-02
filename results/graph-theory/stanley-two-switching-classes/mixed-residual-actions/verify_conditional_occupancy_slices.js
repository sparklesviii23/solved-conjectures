console.log((()=>{
'use strict';
let n=0;
const mod=x=>(x+9)%3;
const v=Array.from({length:8},(_,j)=>[(j+1)%3,Math.floor((j+1)/3)]);
const mats=[];
for(let a=0;a<3;a++)for(let b=0;b<3;b++)for(let c=0;c<3;c++)for(let d=0;d<3;d++)if(mod(a*d-b*c)){
 mats.push(([x,y])=>[mod(a*x+b*y),mod(c*x+d*y)]);
}
const same=(a,b)=>a[0]===b[0]&&a[1]===b[1];
for(const x of v)for(const y of v){
 const flip=mats.some(M=>same(M(x),x.map(z=>mod(-z)))&&same(M(y),y));
 if(flip!==(mod(x[0]*y[1]-x[1]*y[0])!==0))throw Error('flip equivalence');
 n++;
}
return n;
})());
