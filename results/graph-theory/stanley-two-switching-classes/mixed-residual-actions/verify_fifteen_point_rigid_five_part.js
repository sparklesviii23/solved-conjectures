"use strict";
(function () {
const a=303264n,b=23328n,T=1n<<201n;
const tests=[a*1307674368000n**3n<T,b*6000n**9n<T,b*4320n**9n<T,b*36000n**9n<T,b*750n**9n<T,2n*b*6n**9n<1759218604441600n];
let counts={};
for(let mask=0;mask<512;mask++) {
 let D=[0,0,0,0,0,0],seen=new Set(),sizes=[];
 for(let i=0;i<3;i++)for(let j=0;j<3;j++)if(mask>>(3*i+j)&1){D[i]++;D[j+3]++;}
 if(D.some(x=>x===0))continue;
 for(let i=0;i<6;i++)if(!seen.has(i)) {let q=[i];seen.add(i);for(let z=0;z<q.length;z++){let k=q[z];for(let j=0;j<3;j++){let v=k<3?j+3:j, idx=k<3?3*k+j:3*j+k-3;
 if((mask>>idx&1)&&!seen.has(v)){q.push(v);seen.add(v);}}}let l=q.filter(x=>x<3).length;sizes.push([l,q.length-l]);}
 if(sizes.every(x=>x[0]===sizes[0][0]&&x[1]===sizes[0][1])){if(sizes.length!==1&&sizes.length!==3)throw Error('part support');counts[sizes.length]=(counts[sizes.length]??0)+1;}
}
if(tests.some(x=>!x))throw Error('margin');console.log({margins:tests.length,counts});
})();
