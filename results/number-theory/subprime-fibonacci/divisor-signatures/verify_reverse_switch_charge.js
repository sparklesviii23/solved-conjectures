function gcd(a,b){while(b){[a,b]=[b,a%b]}return a<0n?-a:a;}
function F(a,b=1){a=BigInt(a);b=BigInt(b);let g=gcd(a,b);return[a/g,b/g];}
const mul=(a,b)=>F(a[0]*b[0],a[1]*b[1]), add=(a,b)=>F(a[0]*b[1]+b[0]*a[1],a[1]*b[1]), div=(a,b)=>F(a[0]*b[1],a[1]*b[0]), cmp=(a,b)=>a[0]*b[1]-b[0]*a[1];
const mat=(a,b,c,d,e)=>[[F(a,e),F(b,e)],[F(c,e),F(d,e)]];
const E=mat(19,27,54,82,100),P=mat(2,3,6,9,11);
const G={B:{w:F(17,20),c:F(5,2),r:[F(4,15),F(2,5)]},D:{w:F(1),c:F(7,4),r:[F(4,21),F(8,35)]}};
const H=(s,x,y)=>mul(G[s].w,add(x,mul(G[s].c,y)));
const rows=[];let checks=0;
for(const a of ['B','D'])for(const b of ['B','D']){
 const val=[],direct=[];
 for(const r of G[a].r){
  const denominator=H(a,F(1),r);
  const x=div(H(b,F(1),r),denominator);
  if(cmp(x,a==='D'&&b==='B'?F(47,50):F(1))<0n)throw Error('direct');
  direct.push(x);checks++;
  for(const T of [E,P]){
   const z=div(H(b,add(T[0][0],mul(T[0][1],r)),add(T[1][0],mul(T[1][1],r))),denominator);
   if(cmp(z,F(267,250))<0n)throw Error('E');
   val.push(z);checks++;
  }
 }
 const min=a=>a.reduce((x,y)=>cmp(x,y)<0n?x:y).join('/');
 rows.push([a,b,min(val),min(direct)]);
}
if(cmp(mul(F(267,250),F(47,50)),F(1))<=0n)throw Error('margin');
console.log({checks,rows});
