"use strict";
(function () {
function F(n){let a=1n;for(let i=2;i<=n;i++)a*=BigInt(i);return a;}
const t=[
11232n*2n**9n*8n**27n<2n**107n,
3n*5n**13n>2n*11232n*2n**9n,
5n**27n>2n*11232n*2n**9n,
3n**54n>2n*11232n*2n**63n,
11232n*8n**27n<2n**107n,
11232n*2n**90n<2n**107n,
3n**54n>2n*11232n*4n**27n,
11232n*24n**9n*2n**27n<2n**107n,
11232n*8n**9n*4n**27n<2n**107n,
3n**54n>2n*11232n*8n**9n];
// Distinct 2+2+2+2 refinements of two 4+4 partitions cannot refine both.
const X=[0,1,2,3,4,5,6,7],P=x=>x>>2,Q=x=>(x>>1)&1;
let witnesses=0;
function match(left,edges){if(!left.length){
 if(edges.every(([a,b])=>P(a)===P(b)&&Q(a)===Q(b))){witnesses++;if(edges.some(([a,b])=>(a^b)!==1))throw Error('meet');}
 return;}for(let i=1;i<left.length;i++)match(left.filter((_,k)=>k!==0&&k!==i),[...edges,[left[0],left[i]]]);}
match(X,[]);
if(t.includes(false)||witnesses!==1)throw Error('checks');console.log({margins:t.length,witnesses});
})();
