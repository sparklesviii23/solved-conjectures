console.log((()=>{
'use strict';
const assert=(x)=>{if(!x)throw Error('assertion');};
for(let b=1;b<=5;b++){
 const hist=new Map();
 for(let i=0;i<9**b;i++){
  let h=[0,0,0,0], n=i;
  for(let j=0;j<b;j++){let v=n%9;n=(n-v)/9;h[(v%3?1:0)+(v>=3?2:0)]++;}
  const k=h.join(',');hist.set(k,(hist.get(k)||0)+1);
 }
 const t=(b+1)*(b+2)*(b+3)/6;
 assert(hist.size===t);assert(hist.get([b,0,0,0].join(','))===1);
 assert([...hist.values()].filter(x=>x%2===1).length===1);
 assert(hist.get([0,0,0,b].join(','))===4**b);
 let fact=1n;for(let j=1;j<=b;j++)fact*=BigInt(j);
 assert(2n**BigInt(t-1)>4n**BigInt(b)*fact);
}
for(let t=2;t<=5;t++)for(let k=2;k<=7;k++){
 let map=new Map();
 function visit(h,left){
  if(h.length===t){
   if(left!==0)return;
   let key=h.flatMap((v,i)=>v?[h.map((w,j)=>w-(i===j)).join(',')]:[]).sort().join(';');
   assert(!map.has(key));map.set(key,h);return;
  }
  for(let j=0;j<=left;j++)visit([...h,j],left-j);
 }
 visit([],k);
}
return 'PASS: histograms b=1..5 and deletion grades through 5 blocks, rank 7';
})());
