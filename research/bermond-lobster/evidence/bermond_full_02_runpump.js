// Mixed end-pumping certificate. Node.js, no dependencies. Uses gen/makeTable from 04_nonnegative.js, ultimate source lane 05.
"use strict";
function gen(H=4,nmax=3) {
 let P={};for(let n=1;n<=nmax;n++){
 function go(a){if(a.length===n){
  let j=(a.at(-2)||0)<=a.at(-1),i=(a.at(-3)||0)<=a.at(-2),g=(a.at(-3)||0)<=a.at(-1);
  let b=a.map(v=>v<H?v:H+(v-H)%2);
  let x=b.join('')+(n===1?'':n===2?+j:''+(+i)+(+j)+(+g));
  if(P[x])return;
  let order=a.map((_,i)=>i).filter(i=>a[i]>=H).sort((i,j)=>a[i]-a[j]||i-j);
  let last=-1,pre=-1;
  for(let i of order){while(b[i]<last||b[i]===last&&pre>i)b[i]+=2;last=b[i];pre=i}
  let D=order.map((_,t)=>a.map((v,i)=>order.indexOf(i)>=t?2:0));
  P[x]=[b,D];return
 }
 for(let i=0;i<=H+2*n-1;i++)go(a.concat(i));
 }go([]);
}
return P
}

function makeTable(T,P,J=2,maxperiod=2,H=4,W=4){
let K={};let L=H+6+6*(J+maxperiod-1)+1;
let code=v=>v.reduce((z,x)=>z*L+x,0);
for(let [s,[b,D]]of Object.entries(P)){
 let goals=[];let n=b.length;
 function go(v,i,t){if(i===D.length){if(v.some(z=>z<0||z>=L))throw Error("carry");goals.push([v,code(v),t]);return}
 for(let k=0;k<J+maxperiod;++k)go(v.map((x,j)=>x+k*D[i][j]),i+1,t|(k>=J?1<<i:0))}
 go(b,0,0);
 K[s]={n,goals:goals.reverse(),periods:D.map(d=>code(d.map(x=>x*maxperiod))),table:Array(4*(W+1)).fill(0)};
}
let use={},pass=0;
for(let [key,C] of Object.entries(T)){
 let [n,l,r,p,q]=key.split('').map(Number);let marks=C.map(c=>{
 let A=Object.keys(c.P).map(k=>k.split(',').map(Number)).map(d=>[code(d),...d.reverse(),0,0]);if(L>32)throw Error('big bound');
 let M=new Uint8Array(32768);M[0]=1;
 function I(v){if(v<0)return false;if(M[v])return M[v]===1;
  let a=v%L,b=Math.floor(v/L)%L,c=Math.floor(v/(L*L));
  for(let i=0;i<A.length;i++){let d=A[i];if(d[1]<=a&&d[2]<=b&&d[3]<=c&&I(v-d[0])){M[v]=1;return true}}M[v]=2;return false;
 }
 return [c.b,code(c.b),I]});
 for(let [s,d] of Object.entries(K)){
  if(n!==d.n)continue;
  let active=[];
  for(let i=0;i<C.length;i++){
    let [base,e,I]=marks[i];let ma=0;for(let j=0;j<d.periods.length;j++)if(I(d.periods[j]))ma|=1<<j;active.push([i,base,e,I,ma])
  }
  let u=new Set,ok=true;
  for(let [v,h,t] of d.goals){
   let found=false;for(let [i,b,e,I,ma]of active){if((ma&t)!==t||!I(h-e)||v.some((x,j)=>x<b[j]))continue;
    u.add(i);found=true;break
   }
   if(!found){ok=false;break}
  }
  if(ok){
   d.table[(2*l+r)*(W+1)+p]|=1<<q;
   pass++;
   if(!use[key])use[key]=new Set;
   for(let i of u)use[key].add(i);
  }
 }
}
return [Object.fromEntries(Object.entries(K).map(([s,d])=>[s,d.table])),Object.fromEntries(Object.entries(use).map(([k,s])=>[k,[...s]])),pass]
}


// Mixed caterpillar frame, orthogonal cuts and end defects. Side 0=A is the long axis.
function inc(w,side,base) {
 let e=[[],[]],sp=[],h=[],K=-1;
 const add=i=>e[i].push([])-1, link=(a,b)=>{e[0][a].push(b);e[1][b].push(a)}
 for(let j=0;j<w.length;j++){
   const s=(j+side)%2,u=add(s);if(j)s?link(sp.at(-1),u):link(u,sp.at(-1));sp.push(u)
   if(w[j]==='H'){
     const t=add(1-s);
     if(!s){link(u,t);h.push(t)}
     else{if(K!==-1)throw Error('not mixed');K=t;link(t,u);for(let l=0;l<base;l++)link(t,add(1))}
   }
 }
 if(K<0)throw Error('not mixed')
 return [e,sp,h,K,(side+w.length-1)%2]
}
function failure(w,s){throw Error(w+':'+JSON.stringify(s))}
function mixedAudit(opt,row) {
 const {w,side,base,ld=0,rd=0}=opt,[p,q,b,{s,path,y,P}]=row;
 let [e,sp,h,K,last]=inc(w,side,base),L=e[0],N=e[1].length-1,M=path.length-1,k=path.indexOf(K+1);
 const ok=x=>{if(!x)failure(w,[opt,row])},cut=(n,l,r)=>Array.from({length:n+1},(_,i)=>i-(i<l)+(i>n-r)),
       U=cut(M,ld&&side?ld:0,rd&&last?rd:0),V=cut(N,ld&&!side?ld:0,rd&&!last?rd:0);
 const eq=(a,t)=>a.slice().sort((i,j)=>i-j).join(',')===t.join(',');
 ok(eq(s,V)&&eq(path.filter(x=>x>0).map(x=>x-1),cut(L.length-1,0,0)))
 const count=a=>{ok(a.every(x=>Number.isInteger(x)&&(x>0||x<0&&x>=-h.length)));return h.map((_,i)=>a.filter(x=>x===-i-1).length)}
 ok(count(path).join(',')===b.join(',')&&Number.isInteger(y)&&y>=(!side?ld:0)&&y<=N+1-(!last?rd:0))
 if(p!==4)ok(side?s[sp[0]]===p&&p<y:U[path.indexOf(sp[0]+1)]===p)
 if(q!==4)ok(last?s[sp.at(-1)]===N-q&&N-q>=y:U[path.indexOf(sp.at(-1)+1)]===M-q)
 const S=[],vector=t=>(t>0?L[t-1]:[h[-1-t]]).map(j=>s[j])
 let firstHigh=path.length,lastLow=-1;
 for(let i=0;i<=M;i++)for(let z of vector(path[i])){
    ok((z<y)===(z+U[i]<y+U[k]));S.push(z+U[i])
    if(z<y)lastLow=i;else firstHigh=Math.min(firstHigh,i)
 }
 ok(eq(S,cut(M+N,ld,rd)))
 for(let [key,[j,a]] of Object.entries(P)){
   ok(Number.isInteger(j)&&a.length&&a.every(z=>z<0)&&count(a).join(',')===key)
   ok(j>=(side?ld:0)&&j<=M+1-(last?rd:0))
   if(p!==4&&!side)ok(j>path.indexOf(sp[0]+1))
   if(q!==4&&!last)ok(j<=path.indexOf(sp.at(-1)+1))
   ok(j<=k?j<=firstHigh:j>lastLow)
   for(let t of a)ok((j<=k)===(vector(t)[0]<y))
   // Compare the two finite score sets when a single complete loop is inserted.
   // This is equivalent to returning the running mask, including where ranks are missing.
   let W=[]
   for(let i=0;i<=M;i++)for(let z of vector(path[i]))W.push(z+U[i]+(i>=j?a.length:0))
   a.forEach((x,i)=>W.push(j+i+vector(x)[0]))
   ok(eq(W,cut(M+N+a.length,ld,rd)))
 }
}
function mixedGen(opt){
 const {w,side,base,ld=0,rd=0,P:Pin,Q:Qin,depth=6,cap=9}=opt;
 let [e,sp,h,K,last]=inc(w,side,base),D=h.length,N=e[1].length-1,L=e[0].length;
 if(N>cap||rd>1)return []
 const la=side?ld:0,ra=last?rd:0,lb=side?0:ld,rb=last?0:rd,
    bit=r=>1<<r,xp=sp[0],xq=sp.at(-1),nb=N+(lb?1:0),init=ld?bit(ld):0,goal=bit(nb)-1+(rd?bit(nb-1):0);
 const count=a=>h.map((_,i)=>a.filter(v=>v===-1-i).length),out=[],seenRows=new Set();
 function test(B,path,loops){
   let k=path.indexOf(1+K),L=path.length,A=i=>i-(i<la)+(i>=L-ra),
       p=side?B[xp]:A(path.indexOf(1+xp)),q=last?N-B[xq]:L-1-A(path.indexOf(1+xq));
   let H=t=>t<0?[B[h[-t-1]]]:e[0][t-1].map(z=>B[z]),b=count(path)
   for(let y=lb;y<=N+1-rb;y++){
    let low=-1,high=L,valid=true;
    search: for(let i=0;i<L;i++)for(let z of H(path[i])){
      if((z<y)!==(A(i)+z<y+A(k))){valid=false;break search}
      if(z<y)low=i;else high=Math.min(i,high)
    }
    if(!valid)continue;
    for(let i of (p>=0&&p<=3&&(!side||p<y)?[p,4]:[4]))for(let j of(q>=0&&q<=3&&(!last||B[xq]>=y)?[q,4]:[4])){
       if(Pin!=null&&i!==Pin||Qin!=null&&j!==Qin)continue
       let P={}
       for(let [l,a]of loops){
         if(i!==4&&!side&&l<=p||j!==4&&!last&&l>path.indexOf(xq+1))continue
         if(l<=k?l>high||a.some(v=>H(v)[0]>=y):l<=low||a.some(v=>H(v)[0]<y))continue;
         P[count(a).join(',')]=[l,a]
       }
       let key=[i,j,b.join(','),Object.keys(P).sort().join(';')].join(':')
       if(!seenRows.has(key)){
         let row=[i,j,b,{s:B.slice(),path:path.slice(),y,P}]
         mixedAudit(opt,row);seenRows.add(key);out.push(row)
       }
    }
   }
 }
 function permutation(B,R){
   if(R){
     for(let v=R;v;v&=v-1){
       let m=v&-v,i=31-Math.clz32(m),z=i-(i<lb)+(i>N-rb)
       if(e[0][K].slice(2).includes(B.length)&&B.at(-1)>z)continue
       if(Pin!=null&&Pin!==4&&side&&xp===B.length&&z!==Pin||Qin!=null&&Qin!==4&&last&&xq===B.length&&z!==N-Qin)continue
       B.push(z);permutation(B,R^m);B.pop()
     }
     return
   }
   let t=B.map(z=>bit(z+(lb?1:0))),H=h.map(i=>t[i]),F=e[0].map(a=>a.reduce((s,i)=>s|t[i],0)),
       memo=new Map(),path=[],loops=[]
   function cycles(m){
     if(memo.has(m))return memo.get(m)
     let M={},seen=new Set([m]),U=[]
     function go(x){
       if(U.length>=depth)return
       for(let i=0;i<D;i++){
          if(x&H[i]||!((x|H[i])&1))continue;
          let v=(x|H[i])>>1;U.push(-1-i);
          if(v===m)M[count(U).join(',')]=U.slice()
          else if(!seen.has(v)){seen.add(v);go(v);seen.delete(v)}
          U.pop()
       }
     }
     go(m);let a=Object.values(M);memo.set(m,a);return a
   }
   function walk(m,U,seen,d){
     let z=path.length,l=loops.length;
     if(!side&&Pin!=null&&Pin!==4&&U&bit(xp)&&z>Pin)return;
     if(!last&&Qin!=null&&Qin!==4&&!(U&bit(xq))&&path.length-1-path.indexOf(xq+1)>Qin)return;
     if(z>=la)for(let a of cycles(m))loops.push([z,a])
     if(!U&&!ra&&m===goal){test(B,path,loops);loops.length=l;return}
     function end(x,f){
        let a=f<<1;if(m&a||!(m&1)||(m|a)>>1!==goal)return;
        path.push(x);test(B,path,loops);path.pop()
     }
     let shift=z+1===la?2:1
     for(let v=U;v;v&=v-1){
       let a=v&-v,i=31-Math.clz32(a),f=F[i]
       if(!side&&i===xp&&Pin!=null&&Pin!==4&&Pin!==z)continue;
       if(ra&&U===a)end(i+1,f)
       if(m&f||!((m|f)&1))continue;
       let n=(m|f)>>shift;path.push(i+1);walk(n,U^a,new Set([n]),0);path.pop()
     }
     if(d<depth)for(let i=0;i<D;i++){
       let f=H[i];if(ra&&!U)end(-1-i,f)
       if(m&f||!((m|f)&1))continue;
       let n=(m|f)>>shift
       if(seen.has(n)&&!(z<la||!side&&(U&bit(xp))&&path.length<3||!last&&!(U&bit(xq))&&path.length-1-path.indexOf(xq+1)<3))continue
       let S=new Set(seen);S.add(n);path.push(-1-i);walk(n,U,S,d+1);path.pop()
     }
     loops.length=l
   }
   walk(init,bit(L)-1,new Set([init]),0)
 }
 permutation([],bit(N+1)-1);return out
}
function sheet(w,side,ld=0,rd=0,P=null,Q=null,max=3,cap=9,depth=6,min=3){
 let n=w.split("H").length-2,K=Object.fromEntries(Object.entries(gen()).filter(([k,[b]])=>b.length===n&&Math.min(...b)>=min)),T={}
 for(let p=0;p<=4;p++)for(let q=0;q<=4;q++)T[''+n+0+0+p+q]=[]
 let ct=0;
 for(let base=0;base<=max;base++){
    let A=mixedGen({w,side,base,ld,rd,P,Q,cap,depth})
    for(let [p,q,b,c] of A)T[''+n+0+0+p+q].push({b,...c});ct+=A.length
 }
 let [R]=makeTable(T,K)
 return Object.fromEntries(Object.keys(K).map(k=>[k,R[k].slice(0,5)]))
}

// Guarantee a list of transitions at all binary-decomposed width profiles.
const minH=3;
function certify(w,side,ld,rd,p,q,max=3,cap=9,depth=6) {
  let T=sheet(w,side,ld,rd,p,q,max,cap,depth,minH),bad=Object.keys(T).filter(k=>!(T[k][p]>>q&1))
  if(bad.length)throw Error('missing: '+[w,ld,rd,p,q,bad])
  console.log(w,ld,rd,p,q,Object.keys(T).length)
}
for(let t of [0,1]){
 certify('EHHE',0,t,0,2,2)
 certify('EHHHE',1,t,0,2,3)
 certify('EHHEHE',0,t,0,2,1)
 certify('EHEHHHE',1,t,0,2,1)
 certify('EHEHHHE',1,t,0,2,2)
 certify('EHHEHEHE',0,t,0,2,1,2,8)
 certify('EHHEHEHE',0,t,0,2,3,2,8)
}
certify('EHHHEHE',1,1,0,2,2)
certify('EHEHHHE',1,1,1,2,2)
