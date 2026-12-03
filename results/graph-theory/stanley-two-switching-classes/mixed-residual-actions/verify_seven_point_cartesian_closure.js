
function minSupport(q,m,d){let dp=Array(d+1).fill(null);dp[0]=1n;
 for(let j=0;j<q;j++){let v=Array(d+1).fill(null);
  for(let a=0;a<=d;a++)if(dp[a]!==null)for(let k=0;k<=m&&a+k<=d;k++){
   let x=dp[a]*BigInt(m+1-k);
   if(v[a+k]===null||x<v[a+k])v[a+k]=x;
  }dp=v;
 }return dp[d];}
let local=0;
for(let k=0;k<8;k++){let sum=0n;for(let i=0;i<3;i++)sum+=[1n,-2n,1n][i]*BigInt(i)**BigInt(k);
 if(k<2&&sum!==0n||k===2&&sum!==2n)throw Error('interpolation weight');local++;}
let count=0;
for(let q=1;q<=10;q++)for(let m=1;m<=6;m++)for(let d=0;d<=q*m;d++){
 let t=Math.floor(d/m),r=d%m;
 let want=t===q?1n:BigInt(m+1-r)*BigInt(m+1)**BigInt(q-t-1);
 if(minSupport(q,m,d)!==want)throw Error('formula');count++;
}
const low=minSupport(81,2,81), high=2n*11232n*6n**9n;
if(low!==2n*3n**40n||low<=high||11232n*6n**9n*2n**27n>=2n**80n)throw Error('group/support');
console.log({local,count,lower:String(low),upper:String(high)});

