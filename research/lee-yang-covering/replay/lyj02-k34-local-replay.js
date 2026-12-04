// Node 18+; no packages. Exact integer arithmetic, with no numerical root finder.
"use strict";
const assert = require("node:assert/strict");
const patterns = [[0,0,0],[0,0,1],[0,1,0],[0,1,1],[0,1,2]];
const A = 227n, B = 1000n;
const mul = ([a,b],[c,d]) => [a*c-b*d,a*d+b*c];
const add = ([a,b],[c,d]) => [a+c,b+d];
const pairSets = [[0,1],[0,2],[0,3],[1,2],[1,3],[2,3],[0,1,2,3]];
function check(rows,extend) {
  let total = [0n,0n], den=0n, moments=Array(7).fill(0n);
  for (let mask=0;mask<8;mask++) {
    const signs = [0,1,2].map(j=>(mask>>j&1)?1:-1);
    let complex=[1n,0n], fieldless=[], marked=[];
    for (const s of signs) complex=mul(complex,[B,BigInt(s)*A]);
    for (let type=0;type<4;type++) {
      const partition=rows[type], counts=[], diffs=[];
      for(let piece=0;piece<=Math.max(...partition);piece++){
        const adjacent=[0,1,2].filter(j=>partition[j]===piece);
        let comb=[0n,0n], d=0n, u=0n;
        for(const spin of [-1,1]){
          const aligned=adjacent.filter(j=>signs[j]===spin).length;
          const weight=4n**BigInt(aligned);
          d+=weight; u+=BigInt(spin)*weight;
          let contribution=mul([weight,0n],[B,BigInt(spin)*A]);
          // Sum each new pendant spin. Its 4:1 edge weights give 5B+3i spin A.
          if(extend && type===1) for(let j=adjacent.length;j<3;j++)
            contribution=mul(contribution,[5n*B,3n*BigInt(spin)*A]);
          comb=add(comb,contribution);
        }
        complex=mul(complex,comb); counts.push(d); diffs.push(u);
      }
      const D=counts.reduce((x,y)=>x*y,1n);
      fieldless.push(D);
      marked.push(diffs.reduce((v,d,k)=>v+d*(D/counts[k]),0n));
    }
    total=add(total,complex);
    den+=fieldless.reduce((x,y)=>x*y,1n);
    pairSets.forEach((cols,j)=>{
      moments[j]+=fieldless.reduce((v,d,i)=>v*(cols.includes(i)?marked[i]:d),1n);
    });
  }
  assert.equal(total[1],0n);
  const u=moments[0]*moments[5]+moments[1]*moments[4]+moments[2]*moments[3]-moments[6]*den;
  return {z:total[0],u,d:den**2n};
}
let lo=10n,ld=1n,ncase=0,allSplit;
for(let i=0;i<5;i++)for(let j=0;j<5;j++)for(let k=0;k<5;k++) {
  if(i+j+k===0)continue;
  const extend=i===4&&j===4&&k===4;
  const {z,u,d}=check([patterns[0],patterns[i],patterns[j],patterns[k]],extend);
  assert(z<0n); assert(u>2n*d);
  if(u*ld<lo*d){lo=u;ld=d;}
  if(extend)allSplit=z;
  ncase++;
}
assert.equal(ncase,124);
assert.equal(lo*973231575625n,ld*2395643648148n);
assert.equal(allSplit,-1418618251713873545707746802018363805180646856217346501731568272350000n);
let c=[1n,0n];for(let j=0;j<7;j++)c=mul(c,[B,A]);
assert.equal(c[0],9866572180037777000n);
console.log("PASS: 124 patch first-zero signs and 124 rooted-fourth comparisons.");
