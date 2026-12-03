"use strict";
(function () {
const mod=(x,p)=>(x%p+p)%p;
function inv(a,p){for(let i=1;i<p;i++)if(mod(a*i,p)===1)return i;throw Error('inverse');}
const A={B:[10,0,8,-1],C:[28,0,-2,1],E:[100,36,0,1]},D={B:10,C:28,E:100};
const mul=(a,b)=>[a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3]];
const mods=[101,103,107,109], powers=[];
for(let p of mods){let g={};for(let k of ['B','C']){g[k]=[];let mat=A[k].map(a=>mod(a*inv(D[k],p),p));for(let r=0;r<=16;r++){g[k].push(mat);mat=mul(A.E,mat).map(a=>mod(a*inv(100,p),p));}}powers.push(g);}
const counts={},surv=[0,0,0,0],fixed=[];
function check(w,v,cost){counts[cost]=(counts[cost]??0)+1;
 for(let h=0;h<mods.length;h++){let p=mods[h],m=[1,0,0,1];for(let i=0;i<w.length;i++)m=mul(powers[h][w[i]][v[i]],m).map(x=>mod(x,p));
 if(mod((m[0]-1)*(m[3]-1)-m[1]*m[2],p)!==0)return;
 surv[h]++;}
 let M=[1n,0n,0n,1n],den=1n;
 for(let i=0;i<w.length;i++){M=mul(A[w[i]].map(BigInt),M);den*=BigInt(D[w[i]]);for(let r=0;r<v[i];r++){M=mul(A.E.map(BigInt),M);den*=100n;}}
 if((M[0]-den)*(M[3]-den)-M[1]*M[2]===0n)fixed.push([w.join(''),v,cost]);}
for(let b=1;b<=3;b++)for(let c=8;c<=10;c++){let cost=96+3*b+4*c;if(cost>137)continue;
 function tab(w,b1,c1){if(!b1&&!c1){let u=[];
  function sep(i,e,rb,rc){if(i===w.length){if(e===0&&rb&&rc>7*rb&&rc<41*rb)check(w,u,cost);return;}
   if(rc+w.slice(i).filter(c=>c==='C').length<=7*Math.max(1,rb))return;
   for(let j=0;j<=e;j++){u.push(j);sep(i+1,e-j,rb+Number(j>0&&w[i]==='B'),rc+Number(j>0&&w[i]==='C'));u.pop();}}
  sep(0,16,0,0);return;}
 if(b1)tab([...w,'B'],b1-1,c1);if(c1)tab([...w,'C'],b1,c1-1);}
 tab(['B'],b-1,c);
}
if(JSON.stringify(Object.values(counts))!=='[6435,115830,62920,868725]'||surv.join()!=='10565,75,1,0'||fixed.length)throw Error('enumeration');
console.log({counts,surv,fixed});
})();
