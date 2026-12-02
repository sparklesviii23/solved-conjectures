console.log((()=>{
'use strict';
const z=x=>(x+9)%3;
let perm=[];
for(let a=0;a<3;a++)for(let b=0;b<3;b++)for(let c=0;c<3;c++)for(let d=0;d<3;d++)if(z(a*d-b*c))for(let u=0;u<3;u++)for(let v=0;v<3;v++)perm.push(Array.from({length:9},(_,i)=>z(a*(i%3)+b*(i/3|0)+u)+3*z(c*(i%3)+d*(i/3|0)+v)));
let max=0,stats={};
for(let m=0;m<512;m++)if(m.toString(2).replaceAll('0','').length===4){let s=perm.filter(p=>p.reduce((x,k,i)=>x|((m>>i&1)<<k),0)===m).length;max=Math.max(max,s);stats[s]=(stats[s]||0)+1;}
if(perm.length!==432||max!==8||stats[6]!==72||stats[8]!==54)throw Error('plane stabilizers');
return stats;
})());