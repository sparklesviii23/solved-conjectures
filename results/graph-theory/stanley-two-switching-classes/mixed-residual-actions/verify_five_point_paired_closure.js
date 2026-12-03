const pairs=[[0,0],[0,1],[0,2],[1,1],[1,2],[2,2]], idx=(a,b)=>a*3+b;
function orbitPattern(a,b,sign){const v=Array(9).fill(0);v[idx(a,b)]=1;if(a!==b)v[idx(b,a)]=sign;return v;}
function down(v,r,s){const out=Array(9).fill(0);
 for(let a=0;a<3;a++)for(let b=0;b<3;b++){
  if(a&&Math.min(a-1,b)===r&&Math.max(a-1,b)===s)out[idx(a-1,b)]+=a*v[idx(a,b)];
  if(b&&Math.min(a,b-1)===r&&Math.max(a,b-1)===s)out[idx(a,b-1)]+=b*v[idx(a,b)];
 }
 return out;
}
const edges={};
for(const [a,b] of pairs)for(const [r,s] of pairs){
 let coeff=[];
 for(const sign of [1,-1]){
  if(a===b&&sign<0){coeff.push(0);continue;}
  let w=down(orbitPattern(a,b,sign),r,s), c=w[idx(r,s)];
  if(r===s&&sign<0){if(w.some(Boolean))throw Error('wrong parity');c=0;}
  if(w.some((z,i)=>z!==c*orbitPattern(r,s,sign)[i]))throw Error('not scalar');
  coeff.push(c);
 }
 if(coeff.some(Boolean))edges[`${a}${b}→${r}${s}`]=coeff;
}
const want={'01→00':[2,0],'02→01':[2,2],'11→01':[1,0],'12→02':[1,1],'12→11':[4,0],'22→12':[2,0]};
if(JSON.stringify(edges)!==JSON.stringify(want))throw Error(JSON.stringify(edges));
if(303264n*2n**36n>=2n**66n)throw Error('graph-order bound');
let seen=0;for(let a=0;a<=4;a++)for(let b=0;b<=9;b++){if(6*a+3*b===13)throw Error('count');seen++;}
console.log({edges,seen,graphBound:String(303264n*2n**36n)});
