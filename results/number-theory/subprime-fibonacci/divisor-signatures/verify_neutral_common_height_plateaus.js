
function F(a,b=1){a=BigInt(a);b=BigInt(b);let x=a<0n?-a:a,y=b;while(y)[x,y]=[y,x%y];return [a/x,b/x];}
const add=(a,b)=>F(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),m=(a,b)=>F(a[0]*b[0],a[1]*b[1]),div=(a,b)=>F(a[0]*b[1],a[1]*b[0]),cmp=(a,b)=>a[0]*b[1]-b[0]*a[1];
const mat=(a,b,c,d,e)=>[[F(a,e),F(b,e)],[F(c,e),F(d,e)]];
const P=mat(2,3,6,9,11), E=mat(19,27,54,82,100);
const pos={B:[F(4,15),F(2,5)],C:[F(10,3),F(26,5)],D:[F(4,21),F(8,35)]}, H=(s,x,y)=>s==="D"?add(x,m(F(7,4),y)):m(F(17,20),add(x,m(F(5,2),y)));
const rows=[]; 
for(const X of ['B','C','D'])for(const Y of ['U','D']){
 const val=[],direct=[];
 for (const r of pos[X]){
 const den=H(X,F(1),r);
 direct.push(div(H(Y,F(1),r),den));
 for (const A of [E,P]){
 const x=add(A[0][0],m(A[0][1],r)),y=add(A[1][0],m(A[1][1],r));
 val.push(div(H(Y,x,y),den));
 }}
 const min=a=>a.reduce((x,y)=>cmp(x,y)<0n?x:y).join('/');
 rows.push([X+Y,min(val),min(direct)]);
}

if(563n**4n*10n<1000n**4n||435n**4n*28n<1000n**4n||563n+435n>=1000n)throw Error('weight');
if(267n**8n*47n**4n*25000n<=250n**8n*50n**4n*31773n)throw Error('margin');
console.log({rows,weightSum:998});

