
function F(n){let a=1n;for(let i=2;i<=n;i++)a*=BigInt(i);return a;}
const ord=[864n*72n**9n,11232n*720n**3n,11232n*6n**9n*2n**27n];
if(ord.some(v=>v>=2n**80n))throw Error('order');
const up=2n*11232n*2n**27n,low=F(13)*F(7);
if(4n**27n<=up||low<=up)throw Error('compressed supports');
const al=[];for(let a=0;a<=27;a++)for(let b=0;b<=27;b++)if(13*a+7*b===27)al.push([a,b]);
if(JSON.stringify(al)!=='[[1,2]]')throw Error('profile counts');
console.log({orders:ord.map(String),up:String(up),lower:String(low),al});

