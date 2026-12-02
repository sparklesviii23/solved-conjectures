"use strict";
const result=(()=>{
const rows=[[1,1,1,2,2],[2,2,1,5,10],[3,-1,-1,0,1],[4,-1,-2,3,3],[5,8,-1,-23,-13],[6,1,-1,0,1],[7,-3,-7,-31,31],[8,5,-4,5,25],[9,2,-1,-7,-3],[10,-8,-1,23,-13],[11,2,1,-61,-157],[12,-2,-1,0,-1],[13,-4,-3,59,-115],[14,3,-7,-31,-31],[15,6,-1,113,29],[17,-4,-3,-41,101],[18,-2,-1,7,-3],[19,1,1,23,27],[22,-2,1,-61,157],[24,-1,-4,35,53],[25,1,2,-67,-19],[26,4,-3,-59,-115],[29,1,-2,-23,7],[30,-6,-1,-113,29],[33,6,-1,17,-29],[34,4,-3,-41,-101],[37,5,-4,-257,-71],[38,-1,1,23,-27],[41,-1,-6,47,163],[42,2,3,-607,-281],[45,3,-4,-2053,-107],[48,-4,-3,-41,-13],[50,-1,2,-67,19],[51,-4,-3,-97,61],[55,2,-3,349,-587],[56,-1,1,119,-109],[58,-1,-2,-23,-7],[66,-6,-1,17,29],[74,-5,-4,-257,71],[77,1,2,29,37],[82,1,-6,-47,163],[90,-3,-4,-2053,107],[92,1,-6,-341,-83],[102,4,-3,97,61],[103,3,-4,-89,-179],[104,1,-2,-19,-53],[110,-2,-3,349,587],[119,2,1,103,77],[136,1,1,19,15],[154,-1,2,-29,37],[206,-3,-4,-89,179],[238,-2,1,103,-77]];
function C(n){const z=Math.abs(n);for(let p=2;p*p<=z;p++)if(z%p===0)return n/p;return n;}
function step(a,b,x,y){return [y,C(a*y+b*x)];}
function exact(a,b,x,y){const seen=new Map();for(let i=0;;i++){const k=x+','+y;if(seen.has(k))return [seen.get(k),i-seen.get(k),x,y];seen.set(k,i);[x,y]=step(a,b,x,y);}}
let covered=new Set(),twists=0;
for(const [n,a,b,x,y] of rows){
 const r=exact(a,b,x,y);
 if(r[0]!==0||r[1]!==n)throw Error('wrong witness '+[n,a,b,x,y,r]);
 covered.add(n);
 if(n%2&& (x||y)){const s=exact(-a,b,x,-y);if(s[0]!==0||s[1]!==2*n)throw Error('twist');twists++;}
}
for(let n=1;n<=15;n++)if(!covered.has(n))throw Error('coverage');
let tested=0;
for(let a of [1,-1])for(let x=-100;x<=100;x++)for(let y=-100;y<=100;y++){
 const [pre,n,rx,ry]=exact(a,-1,x,y);
 if(n!==((x||y)?(a===1?6:3):1))throw Error('hexagon period '+[a,x,y,pre,n]);
 let u=rx,v=ry;for(let i=0;i<n;i++){const raw=a*v-u;
  if(C(raw)!==raw)throw Error('division in periodic part');
  [u,v]=step(a,-1,u,v);
 }
 tested++;
}
if(C(2*4+2)!==5||exact(2,1,5,10)[0]!==0||exact(2,1,5,10)[1]!==2)throw Error('source correction');
return [covered.size,twists,tested];
})();
console.log("PASS [period witnesses, odd twists, two-family signed replays]:",result);
