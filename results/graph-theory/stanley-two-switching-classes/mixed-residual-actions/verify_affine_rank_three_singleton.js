const out=(()=>{
'use strict';
const q=13, low=(1<<q)-1, all=(1<<27)-1, R=(1<<14);
const cl=new Uint16Array(14),cr=new Uint16Array(15),popL=new Uint8Array(1<<q),popR=new Uint8Array(R),rkL=new Uint16Array(1<<q),rkR=new Uint16Array(R);
for(let m=0;m<=low;m++){if(m)popL[m]=popL[m&(m-1)]+1;rkL[m]=cl[popL[m]]++;}
for(let m=0;m<R;m++){if(m)popR[m]=popR[m&(m-1)]+1;rkR[m]=cr[popR[m]]++;}
const offset=new Int32Array(14);
for(let i=1;i<=13;i++)offset[i]=offset[i-1]+cl[i-1]*cr[14-i];
function index(m){const a=m&low,b=m>>>13,k=popL[a];return offset[k]+rkL[a]*cr[13-k]+rkR[b];}
const vec=v=>[v%3,Math.floor(v/3)%3,Math.floor(v/9)];
const mod=x=>(x+6)%3;
const enc=([a,b,c])=>mod(a)+3*mod(b)+9*mod(c);
const sumWalk=Array.from({length:27},(_,a)=>Array.from({length:27},(_,b)=>{let x=vec(a),y=vec(b);return enc(x.map((v,i)=>v+y[i]));}));
const neg=Array.from({length:27},(_,x)=>enc(vec(x).map(a=>-a)));
const sumL=new Uint8Array(1<<q),sumR=new Uint8Array(R);
for(let m=1;m<=low;m++){let b=m&-m;sumL[m]=sumWalk[sumL[m-b]][31-Math.clz32(b)];}
for(let m=1;m<R;m++){let b=m&-m;sumR[m]=sumWalk[sumR[m-b]][q+31-Math.clz32(b)];}
function tbl(g){
 const im=Array.from({length:27},(_,j)=>1<<enc(g(vec(j))));
 const t=[new Int32Array(1<<q),new Int32Array(R)];
 for(let b=0;b<2;b++)for(let m=1;m<t[b].length;m++){
  const bit=m&-m,i=31-Math.clz32(bit);t[b][m]=t[b][m-bit]|im[b*q+i];
 }
 return t;
}
const translate=Array.from({length:27},(_,u)=>tbl(v=>v.map((a,i)=>a+vec(u)[i])));
function normalize(m){const a=m&low,b=m>>>13,t=translate[neg[sumWalk[sumL[a]][sumR[b]]]];return t[0][a]|t[1][b];}
const tr=(i,j)=>tbl(v=>v.map((a,k)=>a+(k===i?v[j]:0)));
const signs=(...a)=>tbl(v=>v.map((x,i)=>a.includes(i)?-x:x));
const cyc=tbl(([a,b,c])=>[b,c,a]), neg1=signs(0);
const e12=tr(0,1),e21=tr(1,0),e13=tr(0,2),e23=tr(1,2),e32=tr(2,1);
const S=[e12,cyc], pLine=[e23,e32,e12,e13,signs(0,1)],pPlane=[e12,e21,e13,e23,signs(0,2)];
const centers=new Int32Array(742900);
let nc=0,nm=0;
for(let a=low;a<=all;){
 if(sumWalk[sumL[a&low]][sumR[a>>>13]]===0){if(nc>=centers.length)throw Error('centroid count excess');centers[nc++]=a;}
 nm++;
 const b=a&-a,c=a+b;a=(((c^a)>>>2)/b|0)|c;
}
if(nm!==20058300||nc!==742900)throw Error('centroid count '+[nm,nc]);
const ids=new Uint16Array(nm);
function run(gens){
 ids.fill(0);
 const queue=new Int32Array(11232), reps=[0],lens=[0],chosen=[];
 let orbs=0,maxSize=0;
 for(let a of centers){
  let ia=index(a);
  if(ids[ia])continue;
  let id=++orbs;
  if(id>=65536)throw Error('orbit count overflow');
  let head=0,end=1;queue[0]=a;ids[ia]=id;
  while(head<end){
   let u=queue[head++];
   for(let t of gens){
    let v=t[0][u&low]|t[1][u>>>13],i=index(v);
    if(!ids[i]){if(end>=queue.length)throw Error('orbit length overflow');ids[i]=id;queue[end++]=v;}
    else if(ids[i]!==id)throw Error('IDs disagree');
   }
  }
  reps[id]=a;lens[id]=end;maxSize=Math.max(maxSize,end);
  if(end*27>=4096)chosen.push(id);
 }
 let fails=[],tested=0;
 for(let i=0;i<chosen.length;i++){
  const aID=chosen[i],a=reps[aID];
  const panels=[];
  for(let on=a;on;on&=on-1){
   const b=a^(on&-on),c=new Map();
   for(let off=all^b;off;off&=off-1){
    const t=ids[index(normalize(b|(off&-off)))];
    if(!t)throw Error('missing normalized representative');
    c.set(t,(c.get(t)||0)+1);
   }
   panels.push(c);
  }
  for(let j=i+1;j<chosen.length;j++){
   tested++;
   const bID=chosen[j];
   if(panels.every(c=>(c.get(aID)||0)*lens[bID]===(c.get(bID)||0)*lens[aID])){
      // Equality on all lower sets of the first orbit implies global equality
      // by equivariance and total normalized mass.
      fails.push([a,reps[bID],lens[aID],lens[bID]]);
   }
  }
 }
 return [orbs,maxSize,chosen.length,tested,fails];
}
const rE=[];
for(let a=0;a<3;a++)for(let b=0;b<3;b++)for(let c=0;c<3;c++)for(let d=0;d<3;d++)if(mod(a*d-b*c))for(let t of [1,2])rE.push([a,b,c,d,t]);
const key=v=>v.join('');
const ridx=new Map(rE.map((x,i)=>[key(x),i]));
const e=ridx.get('10011');
const mul=rE.map(([a,b,c,d,t])=>rE.map(([u,v,w,z,s])=>ridx.get(key([mod(a*u+b*w),mod(a*v+b*z),mod(c*u+d*w),mod(c*v+d*z),mod(t*s)]))));
const inv=mul.map(row=>row.indexOf(e));
function subgroup(gens){
 let a=[e],seen=new Set(a);
 for(let i=0;i<a.length;i++)for(let x of gens){let u=mul[a[i]][x];if(!seen.has(u)){seen.add(u);a.push(u);}}
 return a.sort((x,y)=>x-y);
}
const groups=[[e]], seen=new Set([String(e)]), cert=[[]];
for(let i=0;i<groups.length;i++){
 for(let j=0;j<rE.length;j++)if(!groups[i].includes(j)){
  const g=[...cert[i],j], a=subgroup(g),code=String(a);
  if(!seen.has(code)){seen.add(code);groups.push(a);cert.push(g);}
 }
}
const conjugate=new Set(), reps=[];
for(let i=0;i<groups.length;i++){
 let h=groups[i],order=h.length,k=String(h);
 if(order<17||conjugate.has(k))continue;
 for(let j=0;j<rE.length;j++)conjugate.add(String(h.map(x=>mul[mul[j][x]][inv[j]]).sort((a,b)=>a-b)));
 reps.push([order,cert[i]]);
}
const bySize={};for(const [o] of reps)bySize[o]=(bySize[o]||0)+1;
if(rE.length!==96||e==null||inv.includes(-1))throw Error('diagonal group setup');
const expected=[176,127];const output=[[5616,run(S)],[11232,run([...S,neg1])]];
for(const [o,g] of reps){
 const line=run([e12,e13,...g.map(i=>{const [a,b,c,d,t]=rE[i];return tbl(([x,y,z])=>[t*x,a*y+b*z,c*y+d*z]);})]);
 const plane=run([e13,e23,...g.map(i=>{const [a,b,c,d,t]=rE[i];return tbl(([x,y,z])=>[a*x+b*y,c*x+d*y,t*z]);})]);
 output.push([o,g,line,plane]);
}
return {groups:groups.length,bySize,output};
})();
const expected={"groups":193,"bySize":{"24":2,"32":1,"48":3,"96":1},"output":[[5616,[176,5616,173,14878,[]]],[11232,[127,11232,126,7875,[]]],[48,[0,2],[2067,432,1940,1880830,[]],[2067,432,1936,1873080,[]]],[96,[0,3],[1125,864,1073,575128,[]],[1125,864,1071,572985,[]]],[48,[1,3],[1883,432,1798,1615503,[]],[1883,432,1803,1624503,[]]],[24,[6,8],[3565,216,3361,5646480,[]],[3565,216,3366,5663295,[]]],[48,[6,9],[1865,432,1785,1592220,[]],[1865,432,1789,1599366,[]]],[24,[0,1,8],[4053,216,2972,4414906,[]],[4053,216,2972,4414906,[]]],[32,[0,1,42],[2938,288,2299,2641551,[]],[2938,288,2297,2636956,[]]]]};
if(JSON.stringify(out)!==JSON.stringify(expected))throw Error("Unexpected orbit counts or a matching incidence pair");
console.log(JSON.stringify(out));
