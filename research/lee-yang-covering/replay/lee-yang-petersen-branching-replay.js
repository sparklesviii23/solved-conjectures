const E=[];for(let i=0;i<5;i++) E.push([i,(i+1)%5],[5+i,5+(i+2)%5],[i,5+i]);const N=Array.from({length:11},()=>Array(16).fill(0n));for(let s=0;s<1024;s++){let k=0,j=0;for(let i=0;i<10;i++)k+=s>>i&1;for(let [u,v] of E)j+=1-((s>>u^s>>v)&1);N[k][j]++}
const T=[[1],[0,1],[-1,0,2],[0,-3,0,4],[1,0,-8,0,8],[0,5,0,-20,0,16]];
function poly(b){b=BigInt(b);let p=Array(6).fill(0n);for(let h=0;h<=5;h++){let c=N[5+h].reduce((z,n,j)=>z+n*b**BigInt(j)*1000n**BigInt(15-j),0n)*(h?2n:1n);T[h].forEach((v,k)=>p[k]+=c*BigInt(v));}return p}
const bin=(k,j)=>{let b=1;for(let i=1;i<=j;i++)b=b*(k-i+1)/i;return BigInt(b)};
function base(b,r){let p=poly(b),A=100000000n-BigInt(r)**2n,B=100000000n+BigInt(r)**2n;return p.every((_,j)=>p.reduce((s,v,k)=>k<j?s:s+v*bin(k,j)*A**BigInt(k-j)*B**BigInt(5-k),0n)>0n)}
const mult=([x,y],[u,v])=>[x*u-y*v,x*v+y*u];
function tree(a,r,d){a=BigInt(a);let z=[10000n,BigInt(r)],u=z;for(let j=1;j<=d;j++){let w=[(a+1000n)*u[0],(a-1000n)*u[1]];u=mult(z,mult(w,w));if(j===d)return mult(u,w)[0]<0n;}}
const mesh=[[1210,1219,9999],[1219,1229,9723],[1229,1240,9435],[1240,1251,9164],[1251,1263,8888],[1263,1276,8609],[1276,1290,8329],[1290,1305,8050],[1305,1321,7773],[1321,1339,7485],[1339,1359,7190],[1359,1381,6892],[1381,1405,6594],[1405,1432,6289],[1432,1462,5982],[1462,1496,5668],[1496,1535,5346],[1535,1580,5018],[1580,1633,4678],[1633,1697,4325],[1697,1777,3953],[1777,1881,3559],[1881,2027,3131],[2027,2258,2657],[2258,2760,2104]];
function full(d){let p=[-1]; for(let i=0,l=[0];i<d;i++){let q=[];for(let u of l)for(let j=0;j<(u===0?3:2);j++){q.push(p.length);p.push(u)}l=q}return p}
function arbitraryTree(p,S,a,r){let z=[10000n,BigInt(r)];a=BigInt(a);let U=p.map(()=>z);for(let i=p.length-1;i>0;i--)if(S.has(i)){let [x,y]=U[i];U[p[i]]=mult(U[p[i]],[(a+1000n)*x,(a-1000n)*y])}return U[0][0]<0n;}
function prune(d,a,r){let p=full(d),S=new Set(p.keys());if(!arbitraryTree(p,S,a,r))return null;for(let i=p.length-1;i>0;i--){if([...S].some(k=>p[k]===i))continue;S.delete(i);if(!arbitraryTree(p,S,a,r))S.add(i)}let A=[...S].sort((a,b)=>a-b), idx=new Map(A.map((u,i)=>[u,i]));return A.map(u=>u===0?-1:idx.get(p[u]));}

if(!mesh.every(([a,b,r],i)=>base(b,r)&&tree(a,r,6)&&(i===0||mesh[i-1][1]===a)))throw Error("mesh");
if(!base(1210,10000)||!tree(2760,1500,6))throw Error("tails");
const p=prune(5,2000,3200);
if(p.length!==67||!p.every((v,i)=>i===0?v===-1:v>=0&&v<i)||!arbitraryTree(p,new Set(p.keys()),2000,3200)||!base(2000,3200))throw Error("pruned tree");
console.log("25 interval certificates, two tail sign checks, and 67-vertex witness passed");
