// Standalone Node.js, no dependencies. Exact Gaussian-integer tensor contraction.
"use strict";

function perms(n){let out=[],a=[];function dfs(m){if(!m){out.push([...a]);return}for(let i=0;i<n;++i)if((m>>i)&1){a.push(i);dfs(m^(1<<i));a.pop()}}dfs((1<<n)-1);return out}
const P=perms(3), comp=P.map(a=>P.map(b=>P.findIndex(c=>c.every((x,i)=>x===a[b[i]])))), inv=P.map((a,i)=>comp[i].indexOf(0));
const V=[]; for(let i=0;i<5;i++)for(let j=i+1;j<5;j++)V.push([i,j]);const E=[];for(let i=0;i<10;i++)for(let j=i+1;j<10;j++)if(!V[i].some(x=>V[j].includes(x)))E.push([i,j]);
const tv=[0],T=[],C=[];for(let t=0;t<tv.length;t++){let i=tv[t];for(let e=0;e<E.length;e++)if(E[e].includes(i)){let j=E[e][0]+E[e][1]-i;if(!tv.includes(j)){T.push([i,j,e]);tv.push(j);}}}for(let e=0;e<E.length;e++)if(!T.some(a=>a[2]===e))C.push(e);
const A=perms(5).map(p=>{let m=V.map(([x,y])=>V.findIndex(a=>a.includes(p[x])&&a.includes(p[y])));return E.map(([u,v])=>[E.findIndex(a=>a.includes(m[u])&&a.includes(m[v])),m[u]>m[v]]);});
const decode=(z)=>{let l=Array(15).fill(0);for(let e of C){l[e]=z%6;z=Math.floor(z/6)}return l};
function isConnected(l){let orb=new Set([0]);for(let k=0;k<3;k++)for(let i of [...orb])for(let e of C)orb.add(P[l[e]][i]);return orb.size===3;}
function rewire(l,act,h){let L=Array(15),rho=Array(10);for(let e=0;e<15;e++){let [f,swap]=act[e];L[f]=swap?inv[l[e]]:l[e];}rho[0]=h;for(let [u,v,e] of T){let p=u<v?L[e]:inv[L[e]];rho[v]=comp[p][rho[u]];}let z=0;for(let j=C.length-1;j>=0;j--){let e=C[j],[u,v]=E[e];z=6*z+comp[inv[rho[v]]][comp[L[e]][rho[u]]];}return z;}
function reps(){let seen=new Set(), rr=[],ct=0;for(let z=0;z<6**6;z++){let l=decode(z);if(!isConnected(l))continue;ct++;if(seen.has(z))continue;rr.push(z);for(let a of A)for(let h=0;h<6;h++)seen.add(rewire(l,a,h));}if(ct!==seen.size)throw Error('partition failure');return [ct,rr];}
function H(z){let L=decode(z),ee=[];for(let e=0;e<15;e++){let [u,v]=E[e];for(let j=0;j<3;j++)ee.push([3*u+j,3*v+P[L[e]][j]]);}return ee}


function packed(edges,n,shift=31){const step=BigInt(shift),stepm=BigInt(edges.length+1),q=1n<<step,z=1n<<(step*stepm),mask=q-1n;
 let f=edges.map(([a,b])=>({v:[a,b], r:[1n,q,q,1n]}));
 for(let j=0;j<n;j++) f.push({v:[j],r:[1n,z]});
 let alive=new Set(Array.from({length:n},(_,i)=>i));
 while(alive.size){let best=99,num=-1;for(let a of alive){let v=new Set;for(let t of f)if(t.v.includes(a))for(let b of t.v)v.add(b);if(v.size<best){best=v.size;num=a;}}
 let g=f.filter(t=>t.v.includes(num)); f=f.filter(t=>!t.v.includes(num));let s=[...new Set(g.flatMap(t=>t.v))].filter(b=>b!==num).sort((a,b)=>a-b);
 let vs=[num,...s],sz=1<<vs.length,r=Array(sz).fill(1n);for(let t of g){let bits=t.v.map(k=>vs.indexOf(k));for(let m=0;m<sz;m++){let ix=0;for(let b=0;b<bits.length;b++)ix|=((m>>bits[b])&1)<<b;r[m]*=t.r[ix];}}
 f.push({v:s,r:Array.from({length:sz/2},(_,j)=>r[2*j]+r[2*j+1])});alive.delete(num);}
 if(f.length!==1)throw Error('factor');let x=f[0].r[0],h=Array.from({length:n+1},()=>Array(edges.length+1).fill(0));for(let row of h)for(let k=0;k<row.length;k++){row[k]=Number(x&mask);x>>=step;}if(x!==0n)throw Error('packed spill');if(h.flat().reduce((s,v)=>s+v,0)!==2**n||!h.every((row,i)=>row.every((v,k)=>v===h[n-i][k])))throw Error('spin total/symmetry');return h;}

function assert(x,s){if(!x)throw Error(s);}
const [connected,rr]=reps();assert(connected===46466 && rr.length===133,"orbit count");
const HB=packed(E,10),HH=rr.map(z=>packed(H(z),30));
// Independent checks: all base coefficients by simple exhaustive enumeration.
function bruteBase(){let g=Array.from({length:11},()=>Array(16).fill(0));
for(let mask=0;mask<1024;mask++){let plus=0,cut=0;for(let i=0;i<10;i++)plus+=(mask>>i)&1;for(let [u,v] of E)cut+=((mask>>u)^(mask>>v))&1;g[plus][cut]++;}return g;}
assert(JSON.stringify(HB)===JSON.stringify(bruteBase()),"base full histogram");
// Independent exact cover checksum at fugacity z=3 and cut weight q=2.
// KG(5,2) outside the four vertices containing coordinate 0 consists of
// three disjoint edges, which lift to nine dimers. Sum over 2^12 assignments
// to the left independent set, analytically summing each isolated dimer.
function independent(z){const ee=H(z),left=[],right=[],pos=Array(30).fill(-1);
for(let i=0;i<30;i++)(V[Math.floor(i/3)].includes(0)?left:right).push(i);
for(let i=0;i<left.length;i++)pos[left[i]]=i;
let inc=Array.from({length:30},()=>[]),ds=[];
for(let [u,v] of ee){if(pos[u]!==-1)inc[v].push(pos[u]);else if(pos[v]!==-1)inc[u].push(pos[v]);else ds.push([u,v]);}
assert(left.length===12&&ds.length===9&&right.every(u=>inc[u].length===2),"dimer factorization");
const table=Array.from({length:3},(_,i)=>Array.from({length:3},(_,j)=>{
let a=0n;for(let s=0;s<2;s++)for(let t=0;t<2;t++)a+=3n**BigInt(s+t)*2n**BigInt((s?2-i:i)+(t?2-j:j)+(s^t));return a;}));
const pow3=Array.from({length:13},(_,i)=>3n**BigInt(i));let sum=0n,c=Array(30).fill(0);
for(let x=0;x<4096;x++){let k=0;for(let y=x;y;y&=y-1)k++;let a=pow3[k];for(let u of right)c[u]=((x>>inc[u][0])&1)+((x>>inc[u][1])&1);for(let [u,v] of ds)a*=table[c[u]][c[v]];sum+=a;}return sum;}
function chk(h){return h.reduce((s,row,i)=>s+3n**BigInt(i)*row.reduce((b,x,k)=>b+(BigInt(x)<<BigInt(k)),0n),0n);}
for(let i=0;i<rr.length;i++)assert(independent(rr[i])===chk(HH[i]),"independent exact contraction: "+rr[i]);
function poly(h,q,b=1000){const D=h[0].length-1,n=(h.length-1)/2;
 const weights=Array.from({length:D+1},(_,i)=>BigInt(q)**BigInt(i)*BigInt(b)**BigInt(D-i));
 const c=h.slice(n).map(row=>Array.from(row).reduce((s,v,k)=>s+BigInt(v)*weights[k],0n));
 let out=Array(n+1).fill(0n);out[0]=c[0];let p=[2n],r=[0n,1n];
 for(let i=1;i<=n;i++){for(let j=0;j<r.length;j++)out[j]+=c[i]*r[j];
 let next=[0n,...r];for(let j=0;j<p.length;j++)next[j]-=p[j];p=r;r=next;}
 return out;
}
const choose=(n,k)=>{let r=1n;for(let j=1;j<=k;j++)r=r*BigInt(n-j+1)/BigInt(j);return r;};
const bino=Array.from({length:16},(_,n)=>Array.from({length:n+1},(_,k)=>choose(n,k)));
const YD=1000000n,pow=(x,n)=>Array.from({length:n+1},(_,i)=>x**BigInt(i)),bp=pow(YD,15);
function shifted(p,y,earlyNegative=false){let n=p.length-1,yp=pow(BigInt(y),n),res=[];for(let k=0;k<=n;k++){let s=0n;for(let i=k;i<=n;i++)s+=p[i]*bino[i][k]*yp[i-k]*bp[n-i];if(earlyNegative&&s<0n)return true;res.push(s);}return earlyNegative?false:res;}

const mesh=[[0,250,1902114],[250,300,1886550],[300,350,1869407],[350,400,1840047],[400,450,1793605],[450,500,1724795],[500,525,1628169],[525,550,1567723],[550,575,1498292],[575,600,1419213],[600,625,1329835],[625,650,1229514],[650,675,1117618],[675,687,993523],[687,699,929444],[699,711,862345],[711,723,792159],[723,735,718820],[735,747,642262],[747,759,562419],[759,771,479226],[771,783,392618],[783,795,302530],[795,807,208898],[807,817,111657],[817,825,27821],[825,831,-41108],[831,840,-93903],[840,845,-174878],[845,850,-220797]];
let last=0,count=0;
for(const [a,b,y] of mesh){assert(a===last && a<b,"nonadjacent endpoints");assert(shifted(poly(HB,a),y).every(x=>x>0n),"base split "+a);for(let i=0;i<HH.length;i++){assert(shifted(poly(HH[i],b),y,true),"cover split "+rr[i]+" at "+b);count++;}last=b;}
assert(last===850&&count===3990,"coverage");assert(shifted(poly(HB,850),0).every(x=>x>0n),"weak tail");
console.log("PASS Petersen: 46656 normalized assignments; 46466 connected; 133 orbit representatives; 30 adjacent boxes, 3990 exact strict cover comparisons; base t>pi/4 at q=17/20. Independent dimer contraction passes for all 133.");
// Boxes enlarged to handle nonuniform inherited couplings with global q-spread <= 1/100.
const wide=[[0,1300,1902114],[1200,2500,1901111],[2400,3700,1888894],[3600,4300,1832290],[4200,4900,1769069],[4800,5200,1670507],[5100,5500,1605026],[5400,5800,1527185],[5700,5950,1435832],[5850,6100,1384734],[6000,6250,1329835],[6150,6400,1270996],[6300,6550,1208081],[6450,6700,1140953],[6600,6775,1069479],[6675,6850,1032069],[6750,6925,993523],[6825,7000,953824],[6900,7075,912955],[6975,7150,870900],[7050,7222,827642],[7122,7289,784968],[7189,7352,744236],[7252,7411,705027],[7311,7466,667501],[7366,7518,631808],[7418,7567,597425],[7467,7613,564456],[7513,7656,532997],[7556,7696,503141],[7596,7734,474977],[7634,7769,447870],[7669,7802,422597],[7702,7833,398499],[7733,7862,375623],[7762,7889,354011],[7789,7914,333705],[7814,7938,314745],[7838,7960,296399],[7860,7981,279457],[7881,8001,263173],[7901,8019,247563],[7919,8036,233429],[7936,8052,220006],[7952,8067,207307],[7967,8081,195343],[7981,8094,184126],[7994,8107,173665],[8007,8119,163162],[8019,8130,153430],[8030,8140,144476],[8040,8150,136309],[8050,8159,128117],[8059,8168,120723],[8068,8176,113308],[8076,8192,106700],[8092,8206,93434],[8106,8218,81772],[8118,8228,71737],[8128,8237,63346],[8137,8245,55771],[8145,8252,49022],[8152,8258,43102],[8158,8263,38018],[8163,8273,33774],[8173,8280,25267],[8180,8286,19296],[8186,8290,14169],[8190,8297,10745],[8197,8304,4744]];
let breakpoint=0,nwide=0;
for(let [a,b,y] of wide){assert(a===breakpoint&&b>a+100,'cover band');assert(shifted(poly(HB,a,10000),y).every(x=>x>0n),'wide base');for(let i=0;i<HH.length;i++){assert(shifted(poly(HH[i],b,10000),y,true),'wide cover '+rr[i]+' at '+b);nwide++;}breakpoint=b-100;}
assert(breakpoint===8204&&nwide===9310,'wide coverage');assert(shifted(poly(HB,8204,10000),0).every(x=>x>0n),'wide weak tail');
console.log('PASS strengthened: 70 overlapping boxes, 9310 strict endpoint comparisons; inherited cut weights of spread <= 1/100 across entire temperature line.');
