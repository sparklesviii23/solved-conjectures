// Standalone certificate. Run with current Node.js; no dependencies.
// Origin of cones/valid and makeTable helpers: lane 05's even-spacing proof.
// Search is only for proposed witnesses. Each retained positive row is checked.
"use strict";

function cones(n,left,right,p,q,max=8,omit=-1,V=0){
 let d=V.toString(2).split("1").length-1,N=2*n-2+left+right-d,M=(1<<N)-1, sp=Array.from({length:n},(_,i)=>i),F=Array.from({length:N+1},(_,i)=>i).filter(i=>!((left&&i===p)||(right&&i===N-q)));
 if((left&&right&&p===N-q)||(left&&p>N)||(right&&q>N)||N<0)return [];
 let index={},ans=[];
 const countvec=w=>{let v=Array(n).fill(0);for(let z of w)if(z<0)v[-1-z]++;return v;};
 let tcount=0;
 function per(A,s){
   if(A.length){for(let i=0;i<A.length;i++)per(A.slice(0,i).concat(A.slice(i+1)),s.concat(A[i]));return}
   let a=0,H=sp.map(i=>V>>i&1?-1:s[a++]),Y=s.slice(a), S=H.map((h,i)=>(h<0?0:1<<h)|(i?1<<Y[i-1]:left?1<<p:0)|(i+1<n?1<<Y[i]:right?1<<(N-q):0));
   let reach={},cycs={};
   function loops(x){
     if(cycs[x])return cycs[x];let D={};
     function cyc(m,vis,w){if(w.length>max)return;for(let i=0;i<n;++i){if(H[i]<0||n===5&&i%2===1)continue;let h=1<<H[i];if((m&h)||!((m|h)&1))continue;let a=(m|h)>>1;
       let ww=w.concat(-1-i);if(a===x)D[countvec(ww).join(',')]=ww;else if(!vis.has(a)){vis.add(a);cyc(a,vis,ww);vis.delete(a)}}}
     cyc(x,new Set([x]),[]);return cycs[x]=D;
   }
   function walk(m,U,path,seen,periods,depth){
    if(depth>max||omit>=0&&path.includes(-1-omit))return;
    const mask1=(1<<n)-1;
    let P={...periods};
    if((left || p===4 || !(U&1)) && (right || q===4 || U&(1<<(n-1))) ){
      for(let [key,w] of Object.entries(loops(m)))if(!(key in P))P[key]=[path.length,w];
    }
    if(!U&&m===M && (right||q===4||path.length-1-path.indexOf(n)===q)){
      let b=countvec(path), keys=Object.keys(P).sort(),key=b.join(',')+':'+keys.join(';');
      if(!index[key]) {index[key]=1; ans.push({s:H.concat(Y),path:[...path],b:b,P:P})}
      return;
    }
    if(!left&&p!==4&& U&1 && path.length>p)return;
    if(!right&&q!==4&& !(U&(1<<(n-1))) && path.length-1-path.indexOf(n)>q)return;
    for(let i=0;i<n;i++)if(U&(1<<i)){
      if(!left&&p!==4&&i===0&&path.length!==p)continue;
      if(!right&&q!==4&&i===n-1&&q===0&&U!==(1<<i))continue;
      let a=S[i];if((m&a)||!((m|a)&1))continue;
      let k=(m|a)>>1;
      path.push(1+i);walk(k,U^(1<<i),path,new Set([k]),P,0);path.pop();
    }
    for(let i=0;i<n;i++){
      if(H[i]<0||n===5&&i%2===1)continue;let h=1<<H[i];if((m&h)||!((m|h)&1))continue;let a=(m|h)>>1;
      if(seen.has(a)&&!((!left&&p!==4&& U&1)||(!right&&q!==4&&!(U&(1<<(n-1))))))continue;
      path.push(-1-i);seen.add(a);
      walk(a,U,path,new Set(seen),P,depth+1);
      seen.delete(a);path.pop()
    }
   }
   walk(0,(1<<n)-1,[],new Set([0]),{},0);
 }
 per(F,[]);return ans
}
function valid(w,l,r,p,q,V=0){
 let {s,path,P,b}=w,n=b.length,N=2*n-2+l+r-(V.toString(2).split('1').length-1);if(s.some((x,i)=>(x===-1)!==!!(V>>i&1)))return false;if((l&&p>N)||(r&&q>N))return false;
 if(s.length!==2*n-1||s.filter(x=>x>=0).concat(l?[p]:[],r?[N-q]:[]).slice().sort((x,y)=>x-y).some((x,i)=>x!==i))return false;
 let X=path.filter(i=>i>0).sort((x,y)=>x-y);
 if(X.length!==n||X.some((i,j)=>i!==j+1)||b.some((k,i)=>path.filter(z=>z===-i-1).length!==k))return false;
 if(!l&&p!==4&&path.indexOf(1)!==p||!r&&q!==4&&path.length-1-path.indexOf(n)!==q)return false;
 let table=s.slice(0,n).map((h,i)=>(h<0?0:1<<h)|(i?1<<s[n+i-1]:l?1<<p:0)|(i+1<n?1<<s[n+i]:r?1<<(N-q):0));
 let step=(m,j)=>{if(!j||Math.abs(j)>n||m<0||j<0&&s[-j-1]===-1)return -1;let mask=j>0?table[j-1]:1<<s[-j-1];return (m&mask)||!((m|mask)&1)?-1:(m|mask)>>1};
 let M=[0];for(let j of path)M.push(step(M.at(-1),j));if(M.at(-1)!==(1<<N)-1)return false;
 for(let [k,[i,u]] of Object.entries(P)){
  if(!l&&p!==4&&i<=p||!r&&q!==4&&i>path.indexOf(n)||u.some(j=>j>0)||u.reduce(step,M[i])!==M[i])return false;
  if(u.length===0||k!==b.map((_,j)=>u.filter(z=>z===-j-1).length).join(','))return false;
 }
 return true
}


function makeT(nMax=3,H=4,W=4){
let G={};
const f=cones;
let ts=0,bad=0;
for(let n=1;n<=nMax;n++)for(let l=0;l<=1;l++)for(let r=0;r<=1;r++)for(let p=0;p<=W;p++)for(let q=0;q<=W;q++){
 let key=[n,l,r,p,q].join(''),N=2*n-2+l+r;if((l&&p>N)||(r&&q>N))continue;
 let a=f(n,l,r,p,q,8);G[key]=a.filter(w=>valid(w,l,r,p,q));ts+=G[key].length;bad+=a.length-G[key].length;
}
return [G,ts,bad]
}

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

function gen4(H=4) {
 let P={};let n=4;
 function go(a){if(a.length===n){
  let [z,i,j,k]=a,b=a.map(v=>v<H?v:H+(v-H)%2);
  let x=b.join('')+[z<=i,i<=j,j<=k,z<=j,i<=k,z<=k].map(Number).join('');
  if(P[x])return;
  let order=a.map((_,i)=>i).filter(i=>a[i]>=H).sort((i,j)=>a[i]-a[j]||i-j);
  let last=-1,pre=-1;
  for(let i of order){while(b[i]<last||b[i]===last&&pre>i)b[i]+=2;last=b[i];pre=i}
  let D=order.map((_,t)=>a.map((v,i)=>order.indexOf(i)>=t?2:0));
  P[x]=[b,D];return
 }
 for(let i=0;i<=H+2*n-1;i++)go(a.concat(i));
 }go([]);
return P
}
function makeD4(L=[0],R=[0,1],pvec=[0,1,2,3],qvec=[0,1,2,3],depth=5,keep=true,def=false){
let P=Object.fromEntries(Object.entries(gen4()).filter(([k])=>/^[345]{4}/.test(k))),U={},K={},cnt=0,all=0;
let code=v=>v.reduce((z,x)=>16*z+x,0),A=Object.entries(P).map(([s,[b,D]])=>{
 let v=Array(20).fill(0);K[s]=v;return [b,code(b),D.map(code),v,s]
});
 function marks(w){
   let H=Object.keys(w.P).map(k=>k.split(',').map(Number)).map(d=>[code(d),...d]),M=new Uint8Array(65536);M[0]=1;
   function I(v){if(v<0)return false;if(M[v])return M[v]===1;
     for(let i=0;i<H.length;i++)if(H[i][1]<=v>>12&&H[i][2]<=((v>>8)&15)&&H[i][3]<=((v>>4)&15)&&H[i][4]<=(v&15)&&I(v-H[i][0])){M[v]=1;return true;}
     M[v]=2;return false;
   }
   return [code(w.b),I]
 }
 for(let l of L)for(let r of R)for(let p of pvec)for(let q of qvec){
 let W=def?mixedGen({w:'EHEHEHEH',side:1,base:0,ld:1,rd:0,P:2,Q:2,cap:9,depth:4}).map(([p,q,b,{P}])=>({b,P})):cones(4,l,r,p,q,depth),Z=(l*2+r)*5+p,used=[];
 all+=W.length;
 for(let w of W){if(!def&&!valid(w,l,r,p,q))throw Error("bad");
  if(w.b.some(x=>x>11))continue;
  let [e,I]=marks(w),b=w.b,ok=false;
  for(let [a,m,D,y,s] of A){if(y[Z]>>q&1||b[0]>a[0]||b[1]>a[1]||b[2]>a[2]||b[3]>a[3]||D.length&&!I(D.at(-1))||!D.every(I)||!I(m-e))continue;
  y[Z]|=1<<q;cnt++;ok=true;
  }
  if(ok&&keep)used.push(w)
 }
 U[''+l+r+p+q]=used;
 }
 return [K,U,cnt,all];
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
 
 return [e,sp,h,K,(side+w.length-1)%2]
}
function failure(w,s){throw Error(w+':'+JSON.stringify(s))}
function mixedAudit(opt,row) {
 const {w,side,base,ld=0,rd=0}=opt,[p,q,b,{s,path,y,P}]=row;
 let [e,sp,h,K,last]=inc(w,side,base),L=e[0],N=e[1].length-1,M=path.length-1,k=K<0?path.length:path.indexOf(K+1);
 const ok=x=>{if(!x)failure(w,[opt,row])},cut=(n,l,r)=>Array.from({length:n+1},(_,i)=>i-(i<l)+(i>n-r)),
       U=cut(M,ld&&side?ld:0,rd&&last?rd:0),V=cut(N,ld&&!side?ld:0,rd&&!last?rd:0);
 const eq=(a,t)=>a.slice().sort((i,j)=>i-j).join(',')===t.join(',');
 ok(eq(s,V)&&eq(path.filter(x=>x>0).map(x=>x-1),cut(L.length-1,0,0)))
 const count=a=>{ok(a.every(x=>Number.isInteger(x)&&(x>0||x<0&&x>=-h.length)));return h.map((_,i)=>a.filter(x=>x===-i-1).length)}
 ok(count(path).join(',')===b.join(',')&&Number.isInteger(y)&&y>=(!side?ld:0)&&y<=N+1-(!last?rd:0))
 if(p!==4)ok(side?s[sp[0]]===p&&(K<0||p<y):U[path.indexOf(sp[0]+1)]===p)
 if(q!==4)ok(last?s[sp.at(-1)]===N-q&&(K<0||N-q>=y):U[path.indexOf(sp.at(-1)+1)]===M-q)
 const S=[],vector=t=>(t>0?L[t-1]:[h[-1-t]]).map(j=>s[j])
 let firstHigh=path.length,lastLow=-1;
 for(let i=0;i<=M;i++)for(let z of vector(path[i])){
    ok(K<0||(z<y)===(z+U[i]<y+U[k]));S.push(z+U[i])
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
   let k=K<0?path.length:path.indexOf(1+K),L=path.length,A=i=>i-(i<la)+(i>=L-ra),
       p=side?B[xp]:A(path.indexOf(1+xp)),q=last?N-B[xq]:L-1-A(path.indexOf(1+xq));
   let H=t=>t<0?[B[h[-t-1]]]:e[0][t-1].map(z=>B[z]),b=count(path)
   for(let y=K<0?N+1:lb;y<=N+1-rb;y++){
    let low=-1,high=L,valid=true;
    search: for(let i=0;i<L;i++)for(let z of H(path[i])){
      if((z<y)!==(A(i)+z<y+A(k))){valid=false;break search}
      if(z<y)low=i;else high=Math.min(i,high)
    }
    if(!valid)continue;
    for(let i of (p>=0&&p<=3&&(!side||p<y)?[p,4]:[4]))for(let j of(q>=0&&q<=3&&(!last||K<0||B[xq]>=y)?[q,4]:[4])){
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
       if((e[0][K]||[]).slice(2).includes(B.length)&&B.at(-1)>z)continue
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
 let n=w.split("H").length-(inc(w,side,0)[3]<0?1:2),K=Object.fromEntries(Object.entries(gen()).filter(([k,[b]])=>b.length===n&&Math.min(...b)>=min)),T={}
 for(let p=0;p<=4;p++)for(let q=0;q<=4;q++)T[''+n+0+0+p+q]=[]
 let ct=0;
 for(let base=0;base<=max;base++){
    let A=mixedGen({w,side,base,ld,rd,P,Q,cap,depth})
    for(let [p,q,b,c] of A)T[''+n+0+0+p+q].push({b,...c});ct+=A.length
 }
 let [R]=makeTable(T,K); console.log('sheet',w,ld,ct,Object.keys(K).length)
 return Object.fromEntries(Object.keys(K).map(k=>[k,R[k].slice(0,5)]))
}

// All tables used by the transition verifier are regenerated.
function check(b,msg) {if(!b) throw Error(msg)}
const [T,num,bad]=makeT(), valid13=Object.fromEntries(Object.entries(gen()).filter(([i,[b]])=>Math.min(...b)>=3));
check(!bad&&Object.keys(valid13).length===95,'1..3');
const d=makeTable(T,valid13)[0]
const [d4,,,nD]=makeD4([0],[0,1],[0,1,2,3],[0,1,2,3],5,false)
const [d4R,,ndR,nDR]=makeD4([1],[0],[2],[2],4,false,true)
const D4R=Object.fromEntries(Object.entries(d4R).map(([k,v])=>[k,[v[12]]]))
console.log('raw banks',num,nD,nDR,'defective',ndR,'of',Object.keys(D4R).length)
let D0=sheet('HEHHH',0,0,0,null,null,3,7,7),
    D1=sheet('EHEHHH',1,0,0,null,null,3,8,7),
    d2=sheet('EHEHHH',1,1,0,2,null,3,8,7),
    EHHH=sheet('EHHH',1),EHHHdef=sheet('EHHH',1,1,0,2,null,3,8,6),
    EHEHEHH=sheet('EHEHEHH',1,0,0,null,null,3,8),
    HEHEHH=sheet('HEHEHH',0,0,0,null,null,3,8),
    EHHEHEH=sheet('EHHEHEH',0,0,0,1,null,2,8),
    EHHEHEHE=sheet('EHHEHEHE',0,0,0,1,null,2,8),
    hs0=sheet('HEHHHE',0,0,0,null,null,3,8),
    hsR=sheet('EHHHEH',1,1,0,2,null,3,8)
function all(tab,p,q,subset=()=>true){
  let k=Object.keys(tab).filter(subset);check(k.length&&k.every(u=>tab[u][p]>>q&1),'all '+p+q+' '+k.filter(u=>!(tab[u][p]>>q&1)).slice(0,10))
}
function allOne(n,u,v,p,q,subset=()=>true){all(d,5*(2*u+v)+p,q,k=>k.length===n*(n+1)/2&&subset(k))}
let EHH=sheet('EHH',0),EHHdef=sheet('EHH',0,1,0,2),EHHE=sheet('EHHE',0),
 EHHHE=sheet('EHHHE',1,0,0,null,null,3,8),EHEHH=sheet('EHEHH',1,0,0,null,null,3,8),
 HEHH=sheet('HEHH',0,0,0,null,null,3,8),EHEHHE=sheet('EHEHHE',1,0,0,null,null,3,8)
// One run with its two optional bare neighbors.
for(let r of [EHHH,EHH]){all(r,1,4);all(r,2,4)}
for(let r of [EHHHdef,EHHdef])all(r,2,4)
all(EHHH,1,0);all(EHHH,1,2)
for(let r of [EHHE,EHHHE]){all(r,1,2);all(r,1,3)}
all(EHHE,1,1);all(EHHHE,1,0)
allOne(1,1,0,1,0);allOne(1,1,1,1,0);allOne(1,1,1,1,2)
// Two runs.
allOne(2,1,1,1,1);allOne(2,1,0,1,1,k=>k[1]==='3')
all(D1,1,1);all(D1,1,3)
all(EHEHH,0,1);all(EHEHH,1,2);all(EHEHH,2,1);all(HEHH,0,1)
all(EHEHHE,1,1);all(EHEHHE,2,1);all(EHEHHE,3,1)
// Three runs; the 04_outer finite rows are checked just below.
for(let [p,q] of [[1,1],[2,2],[3,1],[3,3]])all(EHEHEHH,p,q)
all(EHHEHEHE,1,1)
allOne(3,1,1,1,2)

// Five explicit 04_outer rows, translated to the common mixed-row verifier.
// p=1=q. K grows on the opposite axis, four bundles in order x,y,b,c.
const outerRows=[
  ['3460258',2,'XKxYZW',[[5,'cbb'],[3,'y'],[6,'c'],[0,'x']]],
  ['2580436',3,'XYKcbZcyW',[[0,'x'],[8,'c'],[5,'bcb'],[3,'y']]],
  ['2430685',3,'XYKWcbbbZ',[[9,'b'],[5,'y'],[0,'x'],[6,'ccb']]],
  ['3460285',2,'XKxYWbybZ',[[9,'b'],[7,'cbc'],[3,'y'],[0,'x']]],
  ['2560438',3,'XYKcZbW',[[3,'y'],[0,'x']]]
]
for(let [sig,y,w,H] of outerRows){
 let [r,s,t,u,v,f,g]=Array.from(sig,Number),B=[1,u,r,v,s,f,t,g,7]
 let word=z=>Array.from(z,c=>'XKYZW'.includes(c)?1+'XKYZW'.indexOf(c):-1-'xybc'.indexOf(c))
 let count=p=>[1,2,3,4].map(i=>p.filter(v=>v===-i).length),path=word(w)
 let P=Object.fromEntries(H.map(([j,a])=>[count(word(a)).join(','),[j,word(a)]]))
 mixedAudit({w:'EHHHEHEHE',side:1,base:0},[1,1,count(path),{s:B,path,y,P}])
}

console.log('local certificates checked')


function makeV(nmax=3,depth=7){
let P=gen(),R={},nvalid=0,tot=0;
for(let n=1;n<=nmax;n++)for(let V=1;V<1<<n;V++){
 let PV={},T={};for(let [s,[b,D]]of Object.entries(P)){
 if(b.length!==n||b.some((v,i)=>V>>i&1&&v!==0))continue;
 PV[s.split('').map((h,i)=>V>>i&1?'6':h).join('')]=[b,D];
 }
 for(let l=0;l<=1;l++)for(let r=0;r<=1;r++)for(let p=0;p<=4;p++)for(let q=0;q<=4;q++){
 let key=[n,l,r,p,q].join('');T[key]=cones(n,l,r,p,q,depth,-1,V);nvalid+=T[key].length;
 for(let w of T[key])if(!valid(w,l,r,p,q,V))throw Error("bad"+JSON.stringify(w))
 }
 let [A,U,N]=makeTable(T,PV);tot+=N;Object.assign(R,A)
}
if(nmax>0){R['6'][0]|=1;R['6'][4]|=1;}
return [R,nvalid,tot]
}
function makeV4(L=[0],R=[1],depth=6){
let P=gen(),R0={},nvalid=0,tot=0;
for(let n=4;n<=4;n++)for(let V=1;V<1<<n;V++){
 let PV={},T={},H=31-Math.clz32(V&-V),Y=(V>>1)&~((1<<H)-1);for(let [s,[b,D]]of Object.entries(P)){
 if(b.length!==n-1||b.some((v,i)=>Y>>i&1&&v!==0))continue;
 PV[s.split('').map((h,i)=>Y>>i&1?'6':h).join('')]=[b,D];
 }
 for(let l of L)for(let r of R)for(let p=0;p<=3;p++)for(let q=0;q<=4;q++){
 let key=[3,l,r,p,q].join(''),A=cones(n,l,r,p,q,depth,-1,V);nvalid+=A.length;
 T[key]=A.map((v,i)=>{if(v.b[H]!==0||!valid(v,l,r,p,q,V))throw Error("bad");return {i,b:v.b.filter((x,j)=>j!==H),P:Object.fromEntries(Object.entries(v.P).filter(([d])=>d.split(',')[H]==='0').map(([k,v])=>[k.split(',').filter((x,j)=>j!==H).join(','),v]))}});
 }
 let [A,U,N]=makeTable(T,PV);tot+=N;if(!R0[H])R0[H]={};Object.assign(R0[H],A)
}
return [R0,nvalid,tot]
}

const [v3]=makeV(),[v4]=makeV4([0],[0,1]),[v4l]=makeV4([1],[0]);
for(let i in v4)for(let k in v4[i])v4[i][k]=v4[i][k].map((x,j)=>x|v4l[i][k][j]);
for(const D of [v3,...Object.values(v4)])for(let k in D){
  let n=k.length===6?3:k.length===3?2:1;if(/[012]/.test(k.slice(0,n)))delete D[k]
}
function pairTable(j){
 let a=[]
 for(let l=0;l<2;l++)for(let r=0;r<2;r++){
  let w='E'.repeat(l)+'H'+'E'.repeat(j)+'HH'+'E'.repeat(r), R=sheet(w,l,0,0,null,null,2,8,5,3)
  check(Object.keys(R).length===13,'pair')
  a.push(Object.values(R).reduce((a,b)=>a.map((x,i)=>x&b[i])))
 }
 return a
}
const pair4=pairTable(4),pair5=pairTable(5)
all(sheet("HEHEEEEHH",0,0,0,0,1,1,7,5,3),0,1)
all(sheet("HEHEEEEEHH",0,0,0,0,1,0,7,5,3),0,1)
function verifyOdd(j){
  let n=(j+3)/2,V=(1<<(n-1))-2,T={},w=cones(n,0,0,1,1,7,-1,V)
  for(let c of w)check(valid(c,0,0,1,1,V),'odd')
  const drop=a=>[a[0],a[n-1]]
  T['20011']=w.map(c=>({b:drop(c.b),P:Object.fromEntries(Object.keys(c.P).map(k=>[drop(k.split(',')).join(','),1]))}))
  let [Q]=makeTable(T,Object.fromEntries(Object.entries(valid13).filter(([k,[b]])=>b.length===2)))
  let F=Object.keys(Q).filter(k=>!(Q[k][1]&2));
  check(Object.keys(Q).length===13&&!F.length,'odd');console.log('odd',j,w.length)
}
verifyOdd(7)
for(let j of [6]){let r=sheet("H"+'E'.repeat(j)+'H',0,0,0,1,1,3,8,5,3);all(r,1,1)}
function verifyBare(bb){
 function checkRow(t,p){
   const A=t.filter((_,i)=>!(i%2)),B=t.filter((_,i)=>i%2),S=t.slice(1).map((x,i)=>x+t[i]);
   return t[0]===p&&t.at(-1)===Math.floor((t.length-1)/2)-p&&[A,B,S].every(v=>v.sort((a,b)=>a-b).every((x,i)=>x===i))
 }
 const hold=[]
 for(let n=1;n<=16;n++){
   let arr=[]
   for(let p=0;p<=3;p++)if(bb[n]>>p&1){
     for(let d=1;d<n;d++)if(hold[d][p]&&hold[n-d][p]){
       let P=hold[d][p],Q=hold[n-d][p];arr[p]=P.concat(Q.map((x,i)=>x+((i%2?d+1:d)>>1)));break
     }
     if(!arr[p]) {
       let path=[p]
       function go(A,B,S){
         let j=path.length;
         if(j===n)return path.at(-1)===Math.floor((n-1)/2)-p
         for(let z=0;z<Math.ceil((n-j%2)/2);z++){
           let u=1<<z,v=1<<(path.at(-1)+z);if(u&B||v&S)continue
           path.push(z)
           if(go(B|u,A,S|v))return true
           path.pop()
         }
         return false
       }
       check(go(1<<p,0,0),'bare path '+n+' '+p);arr[p]=path
     }
     check(checkRow(arr[p],p),'invalid bare '+n+' '+p)
   }
   hold[n]=arr
 }
 for(let n=10;n<=14;n++)check((bb[n]&7)===7,'bare induction')
}

// odd run O, even run V, singleton S. Each mask has bits 0-3 and free 4.
const U=(v,i)=>!!(v>>i&1),empty=()=>[0,0,0,0,0],
      meet=(a,b)=>a.map((v,j)=>v&b[j]),
      join=(a,b)=>a.map((v,j)=>v|b[j]),leq=(a,b)=>a.every((v,j)=>(v&b[j])===v),
      dual=a=>a.map((_,i)=>a.reduce((w,x,j)=>w+((x>>i&1)<<j),0)),
      cat=x=>typeof x==='number'?'S':x,dig=x=>x>=20?4+x%2:x,
      lang=v=>{let s=v.map(x=>typeof x==='string'?'?':dig(x)).join('');for(let k=1;k<v.length;k++)for(let i=0;i+k<v.length;i++)s+=typeof v[i]==='number'&&typeof v[i+k]==='number'?+(v[i]<=v[i+k]):'?';return s},
      match=(k,S)=>k.length===S.length&&[...S].every((c,i)=>c==='?'||k[i]===c),
      set=(a,i,j)=>a[i]|=1<<j,
      one=(a,p,m)=>U(m,p)?a[p]:0,act=(a,m)=>m===32?a[4]|a[0]|a[1]|a[2]|a[3]:one(a,0,m)|one(a,1,m)|one(a,2,m)|one(a,3,m)
function prove(){
const nMax=4;
const reverseKeys=k=>K.filter(r=>r[0]===k[2]&&r[1]===k[1]&&r[2]===k[0]&&[[3,4,0,1],[4,3,1,2],[5,5,0,2]].every(([i,j,a,b])=>k[i]===r[j]?k[i]==='1'&&k[a]===k[b]:true));const K=Object.keys(D0), pools=[0,1,2,3,4].map(i=>Object.keys(i===4?d4:d).filter(k=>k.length===i*(i+1)/2));
let M=new Map, A=[], cache=new Map, band=new Map, dm=new Map
const add=(Q,m,u,v)=>{let s=Q[2*u+v];for(let p=0;p<5;p++)s[p]|=m[p]},
    blank=()=>[empty(),empty(),empty(),empty()],
    rev=(M)=>[dual(M[0]),dual(M[2]),dual(M[1]),dual(M[3])],
    single=(k,l=0,r=0)=>{let D=k.length===10?d4:d;return D[k].slice(5*(2*l+r),5*(2*l+r+1))},
    xmask=(U,x)=>U.map(v=>v&x)
function everySingle(W,t){
 let n=t.length, z=t.map(cat).join(''),S=lang(t)
 if(z.includes('V')||z.slice(1,-1).includes('O'))return
 let klist=pools[n].filter(k=>match(k,S));if(!klist.length)throw Error(S)
 for(let u=0;u<=+(n!==4);u++)for(let v=0;v<=1;v++){
   let h=klist.map(k=>single(k,u,v)).reduce(meet)
   for(let i=0;i<5;i++)if(z[0]==='O'&&!(u?i===1:i>0&&i<4))h[i]=0;
   if(z.at(-1)==='O')h=xmask(h,v?2:14)
   add(W,h,u,v)
 }
}
function pairFixed(t){
 let p=t[0],q=t[1],a=cat(p),b=cat(q),C=blank();
 let [x,y,z,h]=C
 if(a!=='V'||b!=='V') set(h,1,1)
 if((a==='O'||a==='S')&&(b==='O'||q===3))set(z,1,1)
 if((a==='O'||a==='S')&&b==='O')set(z,1,3)
 if(a!=='V'&&b==='V')set(z,1,2)
 if(a==='S'&&b==='V'){set(z,2,1);set(z,0,1);set(x,0,1);set(h,2,1);set(h,3,1);}



 set(z,1,4);set(z,2,4)
 
 return C
}
function triFixed(t){
 let z=t.map(cat).join(''),A=blank(),[x,y,k,h]=A

 if(z==='SSV'||z==='VSS'){
   let D=z==='SSV'?[HEHEHH,EHEHEHH]:[EHHEHEH,EHHEHEHE],s=lang(t)
   let keys=K.filter(k=>match(k,s));
   for(let i=0;i<2;i++){
     let m=keys.map(k=>D[i][k]).reduce(meet)
     if(z==='SSV')add(A,xmask(m,14),i,0)
     else {let n=empty();n[1]=m[1];add(A,n,1,i)}
   }
   if(z==='SSV'){set(k,1,1);set(k,2,2);set(k,3,1);set(k,3,3)}
   set(h,1,1)
 }
 if(z[1]==='S'&&!z.includes('V')){
   if(z==='OSS'||z==='SSO')set(h,1,1)
   if(z[2]==='S')set(h,1,2)
   if(z[0]==='S')set(h,2,1)
 }

 return A
}
const isZ=v=>typeof v==='string'&&v.startsWith('Z'),bb=[15,1,1,3,3,5,7,15,15,11,15,15,15,7,15,7,7];
verifyBare(bb)
function findGap(T){
 let S=lang(T)+'_'+T.map(cat).join('');if(cache.has(S))return cache.get(S)
 let A=blank(),B=T.filter(x=>!isZ(x)),n=B.length
 for(let l=0;l<2;l++)for(let r=0;r<2;r++){
   if(T.some(x=>x==='Z14')){
     if(!n){set(A[2*l+r],0,0);set(A[2*l+r],1,1);set(A[2*l+r],2,2)}
     continue
   }
   let v=[...(l?['E']:[]),...T.flatMap((a,i)=>[...(i?['E']:[]),...(isZ(a)?Array(+a.slice(1)).fill('E'):[a])]),...(r?['E']:[])]
   let W=v.map(a=>a==='E'?'E':'H').join(''),R0=empty()
   if(!n){for(let j=0;j<4;j++)if(bb[W.length]>>j&1)set(R0,j,j);add(A,R0,l,r);continue}
   let L=W.indexOf('H'),Y=W.length-1-W.lastIndexOf('H')
   if(B.includes('V')||B.slice(1,-1).includes('O'))continue
   for(let u=0;u<=+(W[0]==='E');u++)for(let w=0;w<=+(W.at(-1)==='E');w++){
     let count=(W.length+1-u-w)/2
     if(!Number.isInteger(count)||count<1||count>4||count===4&&u&&w)continue
     let g=Array.from({length:count},(_,i)=>v[u+2*i])
     if(g.filter(x=>x!=='E').length!==n||count===n)continue
     let a=g.indexOf('E'),D=count===4?v4[a]:v3
     if(count===4)g.splice(a,1)
     let z=g.map(x=>x==='E'?6:typeof x==='string'?'?':dig(x)).join('')
     for(let k=1;k<g.length;k++)for(let j=0;j+k<g.length;j++)z+=g[j]==='E'?'1':g[j+k]==='E'?'0':g[j]==='O'||g[j+k]==='O'?'?':+(g[j]<=g[j+k])
     let keys=Object.keys(D).filter(k=>match(k,z))
     if(!keys.length)continue
     let E=keys.map(k=>D[k].slice(5*(2*u+w),5*(2*u+w+1))).reduce(meet)
     R0=join(R0,E)
   }
   if(/^HE{6,7}H$/.test(W))set(R0,1,1)
   for(let i=0;i<=4;i++)for(let j=0;j<=4;j++)if((R0[i]>>j)&1){
     let a=L===0?(i>0&&i<4):L===1&&i===1,b=Y===0?(j>0&&j<4):Y===1&&j===1
     if(n===1&&B[0]==='O'){if(!a&&!b)continue}
     else if(B[0]==='O'&&!a||B.at(-1)==='O'&&!b)continue
     set(A[2*l+r],i,j)
   }
 }
 cache.set(S,A);return A
}
let fullC=new Map();
const comb=(m,n,U0)=>{for(let i=0;i<5;i++)for(let j=1;j<=3;j++)if((m[i]>>j)&1)U0[i]|=n[j]},
 glue=(m,n,U0)=>{for(let i=0;i<5;i++)for(let j=0;j<=3;j++)if((m[i]>>j)&1)U0[i]|=n[j]}
function allS(t){
 let i=t.indexOf('*');if(i<0)return raw(t);
 let C=null;
 function inc(T){let R=allS(T);C=C?C.map((m,i)=>meet(m,R[i])):R}
 let a=t.slice();a[i]=3;inc(a)
 for(let j=0;j<=t.filter(x=>x>=20).length;j++)for(let p of [0,1]) {
   a=t.map(x=>x>=20+2*j?x+2:x);a[i]=20+2*j+p;inc(a)
 }
 return C
}
function fixed(t){
 let rr=t.filter(x=>x>=20).sort((a,b)=>a-b); t=t.map(x=>x>=20?20+2*rr.indexOf(x)+x%2:x);
 let w=t.map(cat).join('_'),k=lang(t)+'>'+w;if(fullC.has(k))return fullC.get(k)
 let C=allS(t).map(m=>m.slice());fullC.set(k,C)
 for(let k=0;k<2;k++){let D=k?[...t].reverse():t
    function give(l,r,i,j){set(C[k?2*r+l:2*l+r],k?j:i,k?i:j)}
    let w=D.map(cat).join('')
if(['SZ2V','OZ2V','SZ3V','OZ3V'].includes(w)){
    let tbl=w[2]==='2'?pair4:pair5
    for(let h=0;h<4;h++)for(let i=0;i<5;i++)if(w[0]==='S'||(h>=2?i===1:i>=1&&i<=3))for(let j=1;j<=(h%2?1:3);j++)if(tbl[h][i]>>j&1)give(h>>1,h%2,i,j)
}
if(['SSZ3V','SSZ2V'].includes(w))give(0,0,0,1)

 }
 let n=t.length
 
 if(cat(t[0])==="S"&&t[1]==='Z6'&&cat(t[2])==="S"&&t.length===3)set(C[3],1,2); if(t[0]==='V'&&t[1]==='Z4'&&t.length===3&&['O','S'].includes(cat(t[2]))){
   set(C[1],1,1);
 }
 if(t[0]==='V'&&cat(t[1])==='S'&&t[2]==='Z5'&&cat(t[3])==='S') {
   set(C[1],1,2)
 }
 for(let i=0;i<n;i++){
   let X=t[i],a=t.slice(0,i),b=t.slice(i+1)
   function sub(Y,Z,grow){
     let M=fixed(a.concat(Y)),N=fixed([Z,...b]);for(let l=0;l<2;l++)for(let r=0;r<2;r++)(grow?comb:glue)(M[2*l],N[r],C[2*l+r])
   }
   if(X==='V')sub('*','*',true)
   if(X==='O'){sub('V','*',false);sub('*','V',false)}
   if(isZ(X)&&n>1&&(!a.length||!b.length)){
    let d=+X.slice(1)+1,abs=d===15,I=(!a.length ? b :a)
    for(let l=0;l<2;l++)for(let r=0;r<2;r++){
      let e=d+(a.length?r:l)
      for(let j=0;j<=(abs?4:e-1);j++){
        let m=e-j,c=abs?(m>=10?7:3):bb[m]
        for(let q=(j?1:0);q>=0;q--){
           let t=j-q,tok='Z'+(t-1);if(t>=d)continue
           let P=fixed(t?(a.length?I.concat(tok):[tok,...I]):I)
           if(a.length){let Z=P[2*l+q];for(let i=0;i<5;i++)C[2*l+r][i]|=Z[i]&c}
           else{let Z=P[2*q+r];for(let i=0;i<4;i++)if(c>>i&1)C[2*l+r][i]|=Z[i]}
        }
      }
    }
   }
 }
 return C
}
function raw(t) {if(t.some(isZ))return findGap(t)
 let S=lang(t)+'_'+t.map(cat).join('');if(cache.has(S))return cache.get(S)
 let n=t.length,C=blank(),[x,y,z,h]=C,i=cat(t[0])
 everySingle(C,t)
 if(n===1) {
   if(i!=='V'){set(z,1,0);set(h,1,0)}
   if(i==='O'){set(z,1,2);set(h,2,1)}
   if(i==='V'){for(let p=1;p<=3;p++)set(x,p,p);set(h,1,1)}
   set(h,1,2);set(z,1,4)
   if(i!=='S'){set(z,2,4);set(h,1,3)}
   if(i==='S')set(x,0,4)
   for(let p=1;p<=3;p++)set(x,p,4)
   C=C.map((m,j)=>join(m,rev(C)[j]))
 }
 if(n===2||n===3) {
   // The reversed fallback uses only rules with no strict-vs-weak comparison ambiguity:
   // retain the reversed order for actual unequal labels, and intersect where a tie could alter the row.
   let R=n===2?pairFixed(t):triFixed(t),u=Array.from(t).reverse(),T=n===2?pairFixed(u):triFixed(u)
   if(n===3&&u.map(cat).join('')==='SSV'&&u[0]>u[1]&&dig(u[0])===dig(u[1]))T=T.map((x,i)=>meet(x,triFixed([u[1],u[0],u[2]])[i]))
   if(n===3&&u.map(cat).join('')==='VSS'&&u[1]>u[2]&&dig(u[1])===dig(u[2]))T=T.map((x,i)=>meet(x,triFixed([u[0],u[2],u[1]])[i]))
   T=rev(T);C=C.map((m,j)=>join(m,join(R[j],T[j])))
 }
 cache.set(S,C);return C
}
function oc(k,targetO){
 // Directed coordinates k=a,b,c, a last in left, b=first and c=third of right.
 let A=blank(),[x,y,z,h]=A;
 let keys=reverseKeys(k);if(!keys.length)throw Error(k)
 let Y2=keys.map(m=>hsR[m][2]).reduce((a,b)=>a&b)
 for(let i=0;i<5;i++){
   if((targetO?14:31)>>i&1)x[i]|=D0[k][i]&14
   if(!targetO||i===1)z[i]|=D1[k][i]&14
   if(targetO&&i===2)z[i]|=d2[k][i]&14
   if(!targetO||i>0&&i<4)y[i]|=hs0[k][i]&(2|((Y2>>i&1)<<2))
 }
 return A
}
function matrixSubsumes(x,y){return x.every((v,i)=>leq(v,y[i]))}
function couple(f,g){
 let key=cat(f)+cat(g)+':'+dig(f)+':'+dig(g);if(band.has(key))return band.get(key)
 let L=[],oo=f==='O'&&g==='O',o=f==='O',z=o?g:f
 if(!oo&&!(o&&cat(g)==='S'||g==='O'&&cat(f)==='S'))return [[blank(),'',empty(),'']]
 function push(C,k,F,t) {
    if(L.some(([a,_,h,s])=>s===t&&leq(h,F)&&matrixSubsumes(a,C)))return
    L=L.filter(([a,_,h,s])=>s!==t||!leq(F,h)||!matrixSubsumes(C,a));L.push([C,k,F,t])
 }
 for(let k of K){
   if(!oo&&+k[0]!==dig(z))continue
   let C=oc(k,oo)
   if(oo){
      for(let r of K){
        if(k[0]!==r[1]||k[1]!==r[0]||k[3]==='0'&&r[3]==='0'||k[0]!==k[1]&&k[3]===r[3])continue;
        let A=rev(oc(r,true)),Q=C.map((v,j)=>join(v,A[j])),F=xmask(EHHH[k.slice(1,3)+k[4]],14)
        F[4]=+(k[1]==='3'||k[2]==='3')
        push(Q,k+'/'+r,F,'')
      }
   }else{
      let marker=k[1]+k[3],sx=k.slice(0,2)+k[3],C2=fixed([z,'O']).map((v,i)=>join(v,C[i]));
      let t=marker
      for(let l=0;l<2;l++)for(let w=0;w<2;w++){
        let x=single(sx,l,w);add(C2,xmask(x,w?2:14),l,w)
      }
      let F=empty();if(!o&&k[1]==='3'){F[4]=1}
      push(o?rev(C2):C2,k,F,t)
   }
 }
 band.set(key,L);return L
}
function triple(t,aux,tag){
 let j=t.slice(-3),z=j.map(cat).join('');if(z!=='OSS'&&z!=='SSO')return [[blank(),'']]
 let s=lang(j).split(''),name=aux
 if(z==='OSS'){
   s[0]=aux[0];if(aux[1]==='0')s[3]='1'
 }else{s[2]=tag[0];s[4]=tag[1]}
 let a=s.join('')+z;if(dm.has(a))return dm.get(a)
 let B=K.filter(k=>match(k,s.join(''))).map(k=>{
  let H=blank();
  for(let u=0;u<2;u++)for(let v=0;v<2;v++){
    let t=single(k,u,v)
    if(z==='OSS'){
      for(let p=0;p<=4;p++)if(u?p!==1:p===0||p===4)t[p]=0

    }else t=xmask(t,v?2:14)
    add(H,t,u,v)
  }
  return [H,k]
 })
 if(!B.length)throw Error(a);dm.set(a,B);return B;
}
function norm(t) {
 let L=t.slice(-3),s=L.filter(x=>x>=20).sort((a,b)=>a-b)
 return L.map(x=>x>=20?20+2*s.indexOf(x)+x%2:x)
}
function extend(t) {
 
 let z=['V','O',3];if(t.length&&!isZ(t.at(-1)))z.push(...["Z2","Z3","Z4","Z5","Z6","Z7","Z8","Z9","Z10","Z11","Z12","Z13","Z14"])
 let out=z.map(x=>t.concat(x))
 for(let j=0;j<=t.filter(x=>x>=20).length;j++)for(let p of [0,1])out.push(t.map(x=>x>=20+2*j?x+2:x).concat(20+2*j+p))
 return out;
}
function reverse4(k){if(cacheR[k])return cacheR[k];let rows=pools[4].filter(r=>r.slice(0,4)===k.slice(0,4).split('').reverse().join('')&&[[4,6,0,1],[5,5,1,2],[6,4,2,3],[7,8,0,2],[8,7,1,3],[9,9,0,3]].every(([i,j,a,b])=>k[i]!==r[j]||k[i]==='1'&&k[a]===k[b]));if(!rows.length)throw Error(k);return cacheR[k]=rows.every(r=>D4R[r][0]&4)?1:-1}
let cacheR={}
function four(t,prev,s) {
 let v=t.slice(-4),z=v.map(cat).join(''),r=lang(v).split(''),h=blank()
 if(!['OSSO','SSSO','OSSS'].includes(z))return h
 if(v[0]==='O'){r[0]=prev[0];r[4]=prev[3];r[7]=prev[5]}
 if(v[3]==='O'){r[3]=s[2];r[6]=s[4];r[8]=s[5]}
 let S=r.join(''),a=pools[4].filter(k=>match(k,S));if(!a.length)return null
 for(let u=0;u<=0;u++)for(let w=0;w<=1;w++){
     let b=a.map(k=>single(k,u,w)).reduce(meet)
     if(v[0]==='O'){b[0]=b[4]=0}
     if(v[3]==='O')b=xmask(b,w?2:14)
     add(h,b,u,w)
 }
 if((z==='OSSO'||z==='SSSO')&&a.every(k=>reverse4(k)>0))set(h[1],2,2);return h
}
let programs=new Map(), id=0;
function compile(t,extra) {
 let E=t.join()+':'+extra;if(programs.has(E))return programs.get(E)
 let N=t.length+1,R=[]
 function pack(v) {
   let i=Math.min(nMax,v.length),c=Array.from({length:i},(_,k)=>fixed(v.slice(-1-k)))
   return c
 }
 for(let w of extend(t)){
   let dest=norm(w),f=w.at(-2),g=w.at(-1),base=pack(w)
   for(let [C,k,F,tag]of couple(f,g))for(let [T,s]of triple(w,extra,tag)){
      let marker=f==='O'&&cat(g)==='S'?tag:dest.map(cat).join('')==='OSS'?s:'',r=four(w,extra,s);if(!r)continue;let key=dest.join()+':'+(marker),rows=base.map((x,j)=>j===0?x.map((m,i)=>i===2?join(m,xmask(F,14)):i===0&&F[4]?join(m,[0,4,2,0,0]):m):j===1?x.map((m,i)=>join(m,C[i])):j===2?x.map((m,i)=>join(m,T[i])):x.map((m,i)=>join(m,r[i])))
      let prog=[[],[]]
      for(let j=0;j<rows.length;j++)for(let y=0;y<=1;y++)for(let x=0;x<=1;x++) {
         let m=rows[j][2*x+y];if(!m.some(Boolean))continue;
         let I=Array.from({length:16},(_,k)=>act(m,k));I[32]=act(m,32);
         prog[y].push([2*j+x,I])
      }
      R.push([dest,key,prog,marker,k,s])
   }
 }
 programs.set(E,R);return R
}
function push(t,key,x,a,r,b,past) {
 if(x[0]===32)key+=':initial';
 let Z=M.get(key);
 if(Z){
   for(let i=0;i<Z.length;i++){let y=Z[i];if((y[0]&a)===y[0]&&(y[1]&r)===y[1])return}
   let j=0;
   for(let i=0;i<Z.length;i++){let y=Z[i];if((y[0]&a)===a&&(y[1]&r)===r){y[2]=false;continue}Z[j++]=y}
   Z.length=j
 }else{Z=[];M.set(key,Z)}
 let y=[a,r,true];Z.push(y);A.push([t,x,b,y,past])
}
push([],'', [32],0,0,'',null)
function trace(x){return x?trace(x[0]).concat([x.slice(1)]):[]}
let count=0;
for(let l=0;l<A.length;l++){
 let [w,X,extra,y,parent]=A[l];if(!y[2])continue
 
 
 for(let [t,key,P,b,k,s] of compile(w,extra)){
   count++;let v=0,u=0,N=X.length
   for(let j=0;j<P[0].length;j++){let [i,T]=P[0][j];if(i<N)v|=T[X[N-1-i]]}
   for(let j=0;j<P[1].length;j++){let [i,T]=P[1][j];if(i<N)u|=T[X[N-1-i]]}
   if(v&1)u|=1
   if(!v&&!isZ(t.at(-1)))return [l,A.length,count,trace(parent),w,t,k,s,v,u]
   v&=15;u&=15
   let x=(N>=7?X.slice(2):X.slice());x.push(v,u)
   if(x.length>7)throw Error()
   let a=((y[0]<<8)|(v<<4)|u)&0xffffff,h=x[0];check(a===x.slice(1).reduce((b,j)=>16*b+j,0),'packing')
   push(t,key,x,a,h,b,[parent,t.join('.'),k,s,x.join('.')])
 }
}
return ['OK',A.length,count,M.size,programs.size]
}
let result=prove()
console.dir(result,{depth:8})


check(result[0]==='OK','frontier')
