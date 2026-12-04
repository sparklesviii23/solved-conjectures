// Standalone node, no dependencies. Enumerate then quotient by dihedral symmetry.
function enumerate(){
let seen=new Set(),counts=[0,0,0],variants=[];
const go=(a)=>{
let i=a.indexOf("?");if(i<0){counts[a.filter(x=>x==="p").length]++;let sh=(p,k)=>{let r=[];for(let j=0;j<10;j++){let v=a[(10+10+k+p*j)%10];r.push(typeof v==="number"? String((20+p*(v-k))%10):v)}return r.join("")};
let key=[];for(let k=0;k<10;k++){key.push(sh(-1,k),sh(1,k))}key.sort();if(!seen.has(key[0])){seen.add(key[0]);variants.push(a.slice())}return}
a[i]="a";go(a);if(a.filter(x=>x==="p").length<2){a[i]="p";go(a)};for(let j=i+1;j<10;j++)if(a[j]==="?"&&[2,3].includes((j-i)%5)){a[i]=j;a[j]=i;go(a);a[j]="?"}a[i]="?";
};go(Array(10).fill("?"));return{counts,variants}}
const add=(a,b)=>[a[0]+b[0],a[1]+b[1]],mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[1]*b[0]+a[0]*b[1]],sc=(a,m)=>[a[0]*m,a[1]*m];let w=[[2500n,-427n],[2500n,427n]],f=(x,y)=>x===y?4n:1n,idx=[0,1],p=idx.map(x=>idx.reduce((c,y)=>add(c,sc(w[y],f(x,y))),[0n,0n])), arm=idx.map(x=>idx.reduce((c,y)=>add(c,sc(mul(w[y],p[y]),f(x,y))),[0n,0n])), pair=idx.map(x=>idx.map(y=>idx.flatMap(a=>idx.map(b=>sc(mul(w[a],w[b]),f(x,a)*f(y,b)*f(a,b)))).reduce(add,[0n,0n])));
function evaluate(a){let sign=[0n,0n],n=a.length, mask=2**n-1,e=[];for(let i=0;i<n;i++)if(typeof a[i]==="number"&&i<a[i])e.push([i,a[i]]);for(let z=0;z<1<<n;z++){let k=[1n,0n];for(let i=0;i<n;i++){let s=z>>i&1,sp=z>>((i+1)%n)&1; k=sc(mul(k,w[s]),f(s,sp));if(a[i]==="p")k=mul(k,p[s]);if(a[i]==="a")k=mul(k,arm[s]);}for(let [x,y] of e)k=mul(k,pair[(z>>x)&1][(z>>y)&1]);sign=add(sign,k)}if(sign[1]!==0n)throw Error('imag');return sign[0]}

function base(U,V){let zz=[[U,-V],[U,V]],E=[];for(let i=0;i<5;i++) E.push([i,(i+1)%5],[5+i,5+(i+2)%5],[i,i+5]);let T=[0n,0n];for(let z=0;z<1024;z++){let k=[1n,0n];for(let i=0;i<10;i++)k=mul(k,zz[(z>>i)&1]);let equal=E.filter(([x,y])=>((z>>x^z>>y)&1)===0).length;T=add(T,sc(k,4n**BigInt(equal)))}return T}
function bigring(){// The transfer matrix after eliminating each leaf is [[4z,conj(z)],[z,4conj(z)]], z=(6+i)(30+3i)=177+48i.
let re=177n,im=48n,tr=8n*re,det=15n*(re*re+im*im),A=2n,B=tr;for(let i=2;i<=20;i++)[A,B]=[B,tr*B-det*A];return [B, tr*tr-4n*det]}
let {counts,variants}=enumerate();if(String(counts)!=='763,2750,4735'||variants.length!==473)throw Error('enumeration');if(variants.some(a=>evaluate(a)>=0n))throw Error('d=2');for(let j=0;j<=7;j++){let a=Array(15).fill('p');if(j===0)a[0]='a';else {a[0]=j;a[j]=0}if(evaluate(a)>=0n)throw Error('d=3')};if(base(2500n,427n)[0]<=0n||bigring()[0]>=0n)throw Error('benchmark');console.log(counts,variants.length,'checked all signs at k=4');
