console.log((()=>{
'use strict';
const mod=x=>(x+9)%3;
const lines=[[1,0],[0,1],[1,1],[1,2]];
const line=(x,y)=>!x?1:!y?0:x===y?2:3;
const mats=[];
for(let a=0;a<3;a++)for(let b=0;b<3;b++)for(let c=0;c<3;c++)for(let d=0;d<3;d++)if(mod(a*d-b*c)===1)mats.push([a,b,c,d]);
const pairs=new Set();
for(const [a,b,c,d] of mats)pairs.add([line(a,b),line(c,d)].join(':'));
if(pairs.size!==12)throw Error('ordered-pair transitivity');
let n=0;
for(let i=0;i<4;i++)for(let j=0;j<4;j++)if(i!==j){
 const a=lines[i],b=lines[j],seen=new Set();
 for(let x=0;x<3;x++)for(let y=0;y<3;y++)seen.add([mod(a[0]*x+a[1]*y),mod(b[0]*x+b[1]*y)].join(':'));
 if(seen.size!==9)throw Error('independent-line translation');
 n++;
}
return n;
})());