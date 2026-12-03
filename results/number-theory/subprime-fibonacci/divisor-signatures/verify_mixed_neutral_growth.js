const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b)[a,b]=[b,a%b];return a||1n;};
function R(a,b=1){a=BigInt(a);b=BigInt(b);let g=gcd(a,b);return[a/g,b/g];}
const add=(a,b)=>R(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),mul=(a,b)=>R(a[0]*b[0],a[1]*b[1]),cmp=(a,b)=>a[0]*b[1]-b[0]*a[1], div=(a,b)=>R(a[0]*b[1],a[1]*b[0]);
const mat=(a,b,c,d,e)=>[[R(a,e),R(b,e)],[R(c,e),R(d,e)]];
const prod=(A,B)=>A.map(r=>B[0].map((_,j)=>add(mul(r[0],B[0][j]),mul(r[1],B[1][j]))));
const A=mat(1,3,6,8,10),P=mat(2,3,6,9,11),B=mat(5,15,2,4,10),D=mat(21,35,4,8,28);
const weights={B:R(27,25),D:R(1)};
const bones={B:[B,prod(B,B)],D:[D,prod(D,D)]};
const rr={B:[R(4,15),R(2,5)],D:[R(4,21),R(8,35)]};
let count=0; const table=[];
for(const [inlab,slope] of Object.entries(rr)) for(const word of ['B','D','BD','DB']){
 let min=null,max=null;
 const finish=word.at(-1),q=div(weights[finish],weights[inlab]); 
 for(const E of [prod(A,A),P])for(const x of slope){
  let mats=[E];
  for(const s of word)mats=mats.flatMap(M=>bones[s].map(Y=>prod(Y,M)));
  for(const mat of mats){const f=mul(q,add(mat[0][0],mul(mat[0][1],x)));if(min===null||cmp(f,min)<0n)min=f;if(max===null||cmp(f,max)>0n)max=f;count++;}
 }
 if(cmp(min,word==='DB'?R(93,100):R(21,20))<0n)throw Error('growth floor');
 table.push([inlab,word,min.join('/'),max.join('/')]);
}
if(21n**3n*93n**2n<=20n**3n*100n**2n)throw Error('average');
console.log({count,table});
