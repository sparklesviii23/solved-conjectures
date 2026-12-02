console.log((()=>{
'use strict';
if(!(17459n**8n<10n*13365n**8n))throw Error('threshold 8');
if(!(1739n**27n<28n*1540n**27n))throw Error('threshold 27');
const M=(a,b)=>a.map(r=>b[0].map((_,j)=>r.reduce((s,t,i)=>s+t*b[i][j],0n)));
const det=m=>m[0][0]*m[1][1]-m[0][1]*m[1][0];
const A=[[-8n,3n],[6n,-1n]],E=M(A,A);
const x=[[E,100n],[[[-4n,15n],[2n,-5n]],10n],[[[-26n,5n],[10n,-3n]],28n],[[[-8n,35n],[4n,-21n]],28n]];
let n=0;
function visit(M0,d,h){
 if(!h){if((det(M0)<0n?-det(M0):det(M0))!==d)throw Error('divisor determinant');n++;return;}
 for(let [m,s] of x)visit(M(M0,m),d*s,h-1);
}
visit([[1n,0n],[0n,1n]],1n,6);
return n;
})());