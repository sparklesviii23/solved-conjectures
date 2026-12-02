const out=(()=>{
'use strict';
const q=13, low=(1<<q)-1, all=(1<<26)-1;
const cnt=new Uint16Array(14), pop=new Uint8Array(1<<q), sub=new Uint16Array(1<<q);
for(let m=0;m<=low;m++){
 if(m)pop[m]=pop[m&(m-1)]+1;
 sub[m]=cnt[pop[m]]++;
}
const offset=new Int32Array(14);
for(let i=1;i<=13;i++)offset[i]=offset[i-1]+cnt[i-1]*cnt[14-i];
function index(m){
 const a=m&low,b=m>>>13,k=pop[a];
 return offset[k]+sub[a]*cnt[13-k]+sub[b];
}
const vec=v=>[v%3,Math.floor(v/3)%3,Math.floor(v/9)];
const mod=x=>(x+6)%3;
const enc=([a,b,c])=>mod(a)+3*mod(b)+9*mod(c);
const gens=[
 ([a,b,c])=>[a+b,b,c],
 ([a,b,c])=>[b,c,a],
 ([a,b,c])=>[-a,b,c]
];
const table=gens.map(g=>{
 const im=Array.from({length:26},(_,j)=>1<<(enc(g(vec(j+1)))-1));
 const t=[new Int32Array(1<<q),new Int32Array(1<<q)];
 for(let b=0;b<2;b++)for(let m=1;m<=low;m++){
  const bit=m&-m,i=31-Math.clz32(bit);t[b][m]=t[b][m-bit]|im[b*q+i];
 }
 return t;
});
function run(which){
 const id=new Uint16Array(10400600), queue=new Int32Array(11232), reps=[0], size=[0];
 let n=0,allMasks=0,maxSize=0;
 for(let a=low;a<=all;){
  const ia=index(a);
  if(!id[ia]){
   n++;if(n>=65536)throw Error('Orbit id overflow');
   let head=0,end=1;queue[0]=a;id[ia]=n;
   while(head<end){
    let u=queue[head++];
    for(let i=0;i<which;i++){
     let v=table[i][0][u&low]|table[i][1][u>>>13],j=index(v);
     if(!id[j]){if(end>=queue.length)throw Error('Orbit overflow');id[j]=n;queue[end++]=v;}
     else if(id[j]!==n)throw Error('Conflicting orbit id');
    }
   }
   reps[n]=a;size[n]=end;maxSize=Math.max(end,maxSize);
  }
  allMasks++;
  const b=a&-a,c=a+b;a=(((c^a)>>>2)/b|0)|c;
 }
 if(allMasks!==10400600)throw Error('Bad mask count');
 let large=0,same=0,tested=0;
 for(let i=1;i<=n;i++){
  if(size[i]<4096)continue;
  large++;
  let a=reps[i],c=id[index(all^a)];
  if(c===i){same++;continue;}
  if(i>c)continue;
  if(size[c]!==size[i])throw Error('Complement orbit size');
  tested++;
  let witness=false;
  for(let on=a;on;on&=on-1){
   const b=a^(on&-on);
   let pos=0,neg=0;
   for(let off=all^b;off;off&=off-1){
    const t=id[index(b|(off&-off))];pos+=+(t===i);neg+=+(t===c);
   }
   if(pos!==neg){witness=true;break;}
  }
  if(!witness)throw Error('Matching down counts: '+which+' '+a+' '+size[i]);
 }
 return {generators:which,orbitCount:n,maxSize,large,selfComplementary:same,pairsChecked:tested};
}
return [run(2),run(3)];
})();
const expected=[{"generators":2,"orbitCount":1944,"maxSize":5616,"large":1796,"selfComplementary":0,"pairsChecked":898},{"generators":3,"orbitCount":1136,"maxSize":11232,"large":1046,"selfComplementary":6,"pairsChecked":520}];
if(JSON.stringify(out)!==JSON.stringify(expected))throw Error("Unexpected orbit counts");
console.log(out);
