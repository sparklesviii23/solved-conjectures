"use strict";
(function () {
const mod=(a,p)=>(a%p+p)%p;
const N={B:[10,0,8,-1],C:[28,0,-2,1],E:[100,36,0,1]};
const mul=(a,b,p)=>[a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3]].map(x=>mod(x,p));
const eNext=[2,1,3,0],eVal=[6,2,5,4],bNext=[0,3,1,2],bVal=[3,0,1,4],eeVal=[1,4,3,0];
let tests=0;
function audit(w){
 const b=w.filter(x=>x==='B').length,sgn=(-1)**b;
 if(w.some(x=>x==='B'||x==='E')){
  let pos=w.findIndex(x=>x==='B'||x==='E'),u=w.slice(pos).concat(w.slice(0,pos)),slots=[];
  for(const x of u){if(x==='C')slots[slots.length-1][1]++;else slots.push([x,0]);}
  let l=1;for(let i=0;i<slots.length;i++){const [x,r]=slots[i],y=slots[(i+1)%slots.length][0];if(x==='E')l=l*(y==='B'?bVal:eeVal)[r%4]%5;}
  let M=[1,0,0,1];for(let x of w)M=mul(N[x],M,5);
  if(mod(M[0]+M[3],5)!==mod(sgn*l,5))throw Error('mod5 trace');
  tests++;
 }
 if(w.includes('C')){
  let pos=w.indexOf('C'),u=w.slice(pos).concat(w.slice(0,pos)),state=0,v=1;
  for(let x of u){if(x==='C')state=0;else if(x==='B')state=bNext[state];else {v=v*eVal[state]%7;state=eNext[state];}}
  let M=[1,0,0,1];for(let x of w)M=mul(N[x],M,7);
  if(mod(M[0]+M[3],7)!==mod(sgn*v,7))throw Error('mod7 trace');
  tests++;
 }
}
function go(w){if(w.length)audit(w);if(w.length===8)return;for(let c of ['B','C','E'])go([...w,c]);}go([]);
console.log({tests});
})();
