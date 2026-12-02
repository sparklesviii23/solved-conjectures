'use strict';
const mod=x=>(x%3+3)%3, points=[];
for(let i=0;i<27;i++){
 const a=[Math.floor(i/9),Math.floor(i/3)%3,i%3];
 if(a.find(x=>x)===1)points.push(a);
}
const index=new Map(points.map((x,i)=>[x.join(','),i]));
const perms=[];
for(let i=0;i<19683;i++){
 let n=i;const a=[];for(let j=0;j<9;j++){a.push(n%3);n=(n-n%3)/3;}
 const d=a[0]*(a[4]*a[8]-a[5]*a[7])-a[1]*(a[3]*a[8]-a[5]*a[6])+a[2]*(a[3]*a[7]-a[4]*a[6]);
 if(!mod(d))continue;
 perms.push(points.map(v=>{let u=[0,1,2].map(j=>mod(a[j*3]*v[0]+a[j*3+1]*v[1]+a[j*3+2]*v[2]));
 if(u.find(x=>x)===2)u=u.map(x=>mod(2*x));return index.get(u.join(','));}));
}
const counts={};
for(let a=0;a<13;a++)for(let b=a+1;b<13;b++)for(let c=b+1;c<13;c++)for(let d=c+1;d<13;d++){
 const Q=[a,b,c,d],bits=Q.reduce((s,j)=>s|1<<j,0);let st=0;
 for(const pm of perms){let m=0;for(const j of Q)m|=1<<pm[j];if(m===bits)st++;}
 counts[st]=(counts[st]??0)+1;
}
if(perms.length!==11232||counts[24]!==468||counts[48]!==234||counts[864]!==13) throw Error('projective counts');
for(const [x,y] of [[1,0],[0,1],[1,1],[1,2]]) if(!mod(x*x+y*y)) throw Error('invariant line');
console.log('11,232 matrices, 715 four-sets, and four line checks passed');
