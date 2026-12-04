function enumerate(){
let seen=new Set(),counts=[0,0,0],variants=[];
const go=(a)=>{
let i=a.indexOf("?");if(i<0){counts[a.filter(x=>x==="p").length]++;let sh=(p,k)=>{let r=[];for(let j=0;j<10;j++){let v=a[(10+10+k+p*j)%10];r.push(typeof v==="number"? String((20+p*(v-k))%10):v)}return r.join("")};
let key=[];for(let k=0;k<10;k++){key.push(sh(-1,k),sh(1,k))}key.sort();if(!seen.has(key[0])){seen.add(key[0]);variants.push(a.slice())}return}
a[i]="a";go(a);if(a.filter(x=>x==="p").length<2){a[i]="p";go(a)};for(let j=i+1;j<10;j++)if(a[j]==="?"&&[2,3].includes((j-i)%5)){a[i]=j;a[j]=i;go(a);a[j]="?"}a[i]="?";
};go(Array(10).fill("?"));return{counts,variants}}
function check(params,U,V,variants){const A=params[0],B=params[1],AU=params[2];const add=(a,b)=>[a[0]+b[0],a[1]+b[1]],mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[1]*b[0]+a[0]*b[1]],sc=(a,m)=>[a[0]*m,a[1]*m];let w=[[U,-V],[U,V]],f=(x,y)=>x===y?A:B,idx=[0,1],p=idx.map(x=>idx.reduce((c,y)=>add(c,sc(w[y],f(x,y))),[0n,0n])), arm=idx.map(x=>idx.reduce((c,y)=>add(c,sc(mul(w[y],p[y]),f(x,y))),[0n,0n])), pair=idx.map(x=>idx.map(y=>idx.flatMap(a=>idx.map(b=>sc(mul(w[a],w[b]),f(x,a)*f(y,b)*f(a,b)))).reduce(add,[0n,0n])));
function evaluate(a){let sign=[0n,0n],n=a.length, mask=2**n-1,e=[];for(let i=0;i<n;i++)if(typeof a[i]==="number"&&i<a[i])e.push([i,a[i]]);for(let z=0;z<1<<n;z++){let k=[1n,0n];for(let i=0;i<n;i++){let s=z>>i&1,sp=z>>((i+1)%n)&1; k=sc(mul(k,w[s]),f(s,sp));if(a[i]==="p")k=mul(k,p[s]);if(a[i]==="a")k=mul(k,arm[s]);}for(let [x,y] of e)k=mul(k,pair[(z>>x)&1][(z>>y)&1]);sign=add(sign,k)}if(sign[1]!==0n)throw Error('imag');return sign[0]}

function baseUpper(){let E=[];for(let i=0;i<5;i++) E.push([i,(i+1)%5],[5+i,5+(i+2)%5],[i,i+5]);let T=[0n,0n];for(let z=0;z<1024;z++){let k=[1n,0n];for(let i=0;i<10;i++)k=mul(k,w[(z>>i)&1]);let eq=E.filter(([x,y])=>((z>>x^z>>y)&1)===0).length;T=add(T,sc(k,AU**BigInt(eq)*B**BigInt(E.length-eq)))}return T[0]}
function ringLower(){let [re,im]=mul([U,V],[U*(A+B),V*(A-B)]),tr=2n*A*re,det=(A*A-B*B)*(re*re+im*im),o=2n,b=tr;for(let i=2;i<=20;i++)[o,b]=[b,tr*b-det*o];return b}let neg2=variants.every(a=>evaluate(a)<0n);let signs=Array.from({length:8},(_,j)=>{let a=Array(15).fill(j===0?'a':'p');if(j){a[0]=j;a[j]=0};return evaluate(a)<0n});return [neg2,signs.every(x=>x),ringLower()<0n,baseUpper()>0n]}
const patterns=enumerate().variants;
for(const [lo,den,hi,u,v] of [[79,20,81,1000,169],[81,20,90,1000,166],[45,10,49,1000,157]]){const ret=check([lo,den,hi].map(BigInt),BigInt(u),BigInt(v),patterns);if(!ret.every(Boolean))throw Error('sign');console.log([lo,den,hi,u,v],ret)}
// For the last row base positivity at ratio hi/den is not needed: t_P >= pi/20 > atan(.157) uniformly, so the cover result extends to infinity.
