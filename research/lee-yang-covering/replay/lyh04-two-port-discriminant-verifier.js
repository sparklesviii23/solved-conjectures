// Run with Node.js. Spin-flip symmetry and cos(4t)=2x²−1 give an exact polynomial of degree ≤4.
// coeff returns denominator-cleared Δ/4 at x=a/b; A*B*C*D here refer to spin variables.
function coeff(p,u,v,a,b) {
 const z=Array.from({length:4},()=>[0n,0n]);
 for(const A of [-1,1])for(const B of [-1,1])for(const C of [-1,1])for(const D of [-1,1]){
 let wt=BigInt(A===D?u:v)*BigInt(p)**BigInt(+(A===B)+(B===C)+(C===D)+(D===A));
 let m=A+B+C+D,zr=m===0?b*b:Math.abs(m)===2?a*b:2n*a*a-b*b,zi=Math.sign(m)===0?0n:BigInt(Math.sign(m))*(Math.abs(m)===2?b*b:2n*a*b);
 let j=+(B===1)*2+(C===1);z[j][0]+=wt*zr;z[j][1]+=wt*zi;
 }
 let [[x,y],[w,h]]=z;let den=b*b;
 return den*(BigInt(u)*x+BigInt(v)*w)**2n-BigInt(u*u-v*v)*(den*(x*x-w*w)+(den-a*a)*(y*y-h*h));
}
function poly(x){return 16384n*x**4n+8192n*x**3n-12288n*x*x-4192n*x+4n;}
for(const x of [-2n,-1n,0n,1n,2n])if(coeff(2,2,1,x,1n)!==poly(x))throw Error('interpolation mismatch');
for(const [a,b,v] of [[1n,1n,8100n],[1n,2n,-3116n],[0n,1n,4n],[-1n,8n,324n]])if(coeff(2,2,1,a,b)!==v*b**6n)throw Error('discriminant mismatch');
console.log('Passed five exact polynomial identities and four exact signs.');
