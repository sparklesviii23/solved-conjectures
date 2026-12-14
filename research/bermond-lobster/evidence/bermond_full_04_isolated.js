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
     function cyc(m,vis,w){if(w.length>max)return;for(let i=0;i<n;++i){if(H[i]<0)continue;let h=1<<H[i];if((m&h)||!((m|h)&1))continue;let a=(m|h)>>1;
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
      if(H[i]<0)continue;let h=1<<H[i];if((m&h)||!((m|h)&1))continue;let a=(m|h)>>1;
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
function makeD4(L=[0],R=[0,1],pvec=[0,1,2,3],qvec=[0,1,2,3],depth=5,keep=true){
let P=gen4(),U={},K={},cnt=0,all=0;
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
 let W=cones(4,l,r,p,q,depth),Z=(l*2+r)*5+p,used=[];
 all+=W.length;
 for(let w of W){if(!valid(w,l,r,p,q))throw Error("bad");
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

function rows(word,P=3,seed=0,K=8,allowFree=true) {
 // returns one witness per exact internal p,q, free endpoints as last index
 let nodes=[],nbr=[],sites=[],axi=[[],[]],head=[],leaf=[],m=word.length;
 function add(i,t=-1){
   let v=nodes.length;nodes.push(i);nbr.push([]);axi[i].push(v)
   if(t>=0){nbr[t].push(v);nbr[v].push(t)}
   return v
 }
 for(let i=0;i<m;i++){
   let s=add(i&1,i?sites.at(-1):-1);sites.push(s)
   if(word[i]==='H'){
     let h=add(1-i%2,s);let b=(seed>>head.length)&1;head.push(h);leaf.push(b?add(i%2,h):-1)
   }
 }
 let c=axi[0].length<=axi[1].length?0:1,X=axi[c],Y=axi[1-c],x=X.length,y=Y.length;
 if(x>K)return []
 let lab=Array(nodes.length).fill(-1),M=Array(Y.length).fill(0),used=new Set(),ans=[]
 let p0=sites[0],q0=sites.at(-1),T=sites.map(v=>axi[nodes[v]].length-1),omax=axi[nodes[q0]].length-1
 let U=(1<<x)-1,V=(1<<y)-1,full=(1<<Math.max(0,x-1))-1
 let cv=rank=>rank>P?P+1:rank;
 function check(){for(let p of [cv(lab[p0]),P+1])for(let q of [cv(omax-lab[q0]),P+1])tryrow(p,q)}
 function tryrow(p,q){
   if(used.has((p<<5)+q)||!allowFree&&(p>P||q>P))return
   let cuts=[],C=[]
   for(let i of head){
      let g=nodes[i],a=1-g,H=lab[i],t=axi[a].length,arr=[]
      for(let I=0;I<=t;I++){
         if(nodes[p0]===a&&p<=P&&I<=lab[p0]||nodes[q0]===a&&q<=P&&I>lab[q0])continue
         let pass=true
         for(let j=0;j<t&&pass;j++){
            let v=axi[a][j],b=lab[v]
            for(let w of nbr[v]){
              if((b<I)!==(b+lab[w]<I+H)){pass=false;break}
            }
         }
         if(pass)arr.push(I)
      }
      if(!arr.length)return
      C.push([a,H,arr])
   }
   function choose(i){
     if(i===C.length)return true;
     let [a,h,L]=C[i]
     loop:for(let r of L){
       for(let j=0;j<i;j++){
         let [b,g]=C[j],s=cuts[j]
         if(a===b){
           if(r===s||r+h===s+g||(r<s)!==(r+h<s+g))continue loop;
         }else if((h<s)===(g<r)||(h<s)!==(r+h<s+g))continue loop;
       }
       cuts[i]=r
       if(choose(i+1))return true
     }
     return false
   }
   if(!choose(0))return
   used.add((p<<5)+q)
   ans.push([p,q,sites.map(v=>lab[v]),head.map(v=>lab[v]),leaf.map(v=>v>=0?lab[v]:-1),cuts])
 }
 function bigger(i,R,m){
   if(!R){if(m===full)check();return}
   for(let z=R;z;z&=z-1){
     let j=31-Math.clz32(z&-z),u=M[j]
     if(u&m||!((u|m)&1))continue;
     lab[Y[j]]=i;bigger(i+1,R^(z&-z),(m|u)>>1);
   }
 }
 function smaller(i,R){
    if(!R){
      for(let [j,v] of Y.entries()){
        let k=0;
        for(let w of nbr[v])k|=1<<lab[w]
        M[j]=k
      }
      bigger(0,V,0);return
    }
    for(let z=R;z;z&=z-1){
      let j=31-Math.clz32(z&-z)
      lab[X[j]]=i;smaller(i+1,R^(z&-z));
    }
 }
 if(!x){if(m===1){lab[0]=0;check()}}
 else smaller(0,U)
 return ans;
}
function iterwords(L,P=3,K=7,seedcase=0,limit=0){
 let T={},count=0,out=0
 function calc(w){
   if(w){
     let n=w.split('H').length-1
     if(n>=2&&n<=3){
      let S=[],has=new Set()
      for(let mask=0;mask<(1<<n);mask++){
        if(!mask&&seedcase===1||mask&&seedcase===0)continue
        let A=rows(w,P,mask,K)
        for(let z of A){
          let k=z[0]*16+z[1];
          if(!has.has(k)){has.add(k);S.push(z);count++}
        }
      }
      if(S.length){T[w]=S;out++}
     }
   }
   if(w.length<L){
    calc(w+'E')
    if(!w.endsWith("H"))calc(w+"H")
   }
 }
 calc("")
 return [T,count,out]
}
function auditCuts(T){
 let n=0
 function check(c){if(!c)throw Error('cut witness')}
 for(const [w,rows] of Object.entries(T))for(const [p,q,s,h,l,I] of rows){
    n++; let b=[[],[]],e=[],J=[],t=0;
    for(let i=0;i<w.length;i++){
       let x=i%2;
       b[x].push(s[i]);
       if(i)e.push(x?[s[i-1],s[i]]:[s[i],s[i-1]]);
       if(w[i]==="H"){
          b[1-x].push(h[t]);e.push(x?[h[t],s[i]]:[s[i],h[t]]);
          if(l[t]!==-1){b[x].push(l[t]);e.push(x?[h[t],l[t]]:[l[t],h[t]])}
          J.push([x,h[t],I[t]]);t++;
       }
    }
    check(s.length===w.length&&h.length===t&&l.length===t&&I.length===t)
    const exact=a=>a.sort((x,y)=>x-y).every((v,j)=>j===v)
    check(exact(b[0])&&exact(b[1])&&exact(e.map(([x,y])=>x+y)))
    let last=(w.length-1)%2;
    check(p===4||p===s[0]);check(q===4||q===b[last].length-1-s.at(-1))
    for(let i=0;i<t;i++){
      let [x,a,j]=J[i];
      check(Number.isInteger(j)&&j>=0&&j<=b[x].length)
      if(x===0&&p!==4)check(j>p);
      if(x===last&&q!==4)check(j<=s.at(-1));
      for(let f of e)check((f[x]<j)===(f[0]+f[1]<a+j));
      for(let k=0;k<i;k++){
         let [y,c,h]=J[k];
         check(a+j!==c+h)
         let before=a+j<c+h;
         if(x===y)check(j!==h&&before===(j<h));
         else check(before===(a<h)&&before===(c>=j));
      }
    }
 }
 return n
}
function verifyBridge(){
 const s='321cb4ca5',P=[[3,'abb'],[6,'a'],[9,'c']]
 const f={1:[1],2:[1,0],3:[0,5,4],4:[4,2,3],5:[3,7,6],a:[5],b:[2],c:[7]}
 function step(m,r){
    let t=f[r].reduce((u,i)=>u|1<<i,0)
    if(m&t||!((m|t)&1))throw Error('bridge mask')
    return (m|t)>>1
 }
 let M=[0]
 for(let i=0;i<s.length;i++){
   for(let h of f[s[i]])if((h<2)!==(i+h<4))throw Error('bridge lift')
   M.push(step(M.at(-1),s[i]))
 }
 if(M.at(-1)!==127)throw Error('bridge end')
 for(let [i,g] of P)if([...g].reduce(step,M[i])!==M[i]||i<3||[...g].some(t=>f[t][0]<2))throw Error('bridge loops')
}
function pathStarts(){
 for(let n=1;n<=9;n++){
   let seen=0,goal=(1<<Math.min(4,n))-1
   function walk(l,used,delta){
      if(used===(1<<n)-1){seen|=1<<l;return}
      for(let j=0;j<n&&seen!==goal;j++){
         let t=l===-1?0:1<<Math.abs(l-j)
         if((used>>j&1)||delta&t)continue
         walk(j,used|1<<j,delta|t)
      }
   }
   walk(-1,0,0)
   if((seen&goal)!==goal)throw Error('path starter')
 }
}

function build(R,D,D4,V,V4,lim=9){
 const num=x=>x==='E'?6:x>10?4+x%2:x;
 const sm=x=>x==='E'?0:x;
 function key(v){
   let t=v.map(num).join('')
   for(let i=1;i<v.length;i++)for(let j=0;j+i<v.length;j++)t+=+(sm(v[j])<=sm(v[j+i]))
   return t
 }
 function validsets(w){
   let W=w.map(x=>x==='E'?'E':'H').join(''), T=R[W]?R[W].slice():[0,0,0,0,0];
   if(W==='HEEHEHEHE'){
      if(["455000","555000"].includes(key([w[3],w[5],w[7]])))T[1]|=2
   }
   if(w.includes('*'))return T
   for(let l=0;l<=1;l++)if(!l||w[0]==='E')for(let r=0;r<=1;r++)if(!r||w.at(-1)==='E'){
      let n=(w.length+1-l-r)/2
      if(n<1||n>4||!Number.isInteger(n)||n===4&&l&&r)continue
      let v=[],bad=false
      for(let j=0;j<n;j++){
        if(j&&w[l+2*j-1]!=='E'){bad=true;break}
        v.push(w[l+j*2])
      }
      if(bad)continue
      let c=v.indexOf("E"),B;
      if(n===4&&c>=0)B=V4?.[c]?.[key(v.filter((x,i)=>i!==c))]
      else if(n===4)B=D4?.[key(v)]
      else B=(c>=0?V:D)?.[key(v)]
      if(!B)continue
      for(let p=0;p<5;p++)T[p]|=B[(2*l+r)*5+p]
   }
   return T
 }
 function starter(w){
    let q=validsets(w).reduce((a,b)=>a|b,0)
    let W=w.map(x=>x==='E'?'E':'H').join('')
    if(W==='H')q|=(1<<Math.min(4,w[0]+2))-1;
    if(!W.includes("H"))q|=(1<<Math.min(4,W.length))-1
    if(W==='HE')q|=6
    if(W==='EEH')q|=10
    if(W==='EEHE')q|=w[2]>1?12:4
    if(W==='EEHEE')q|=14
    if(W==='EEEEH')q|=4
    if(W==='EEHEH'&&w[4]===1||W==='EEHEHE')q|=2
    return q
 }
 function trim(w){
    if(w.length>=lim){
       w=w.slice(1);
    }
    let first=Math.max(0,w.length-7);

    let t=w.map((x,i)=>i<first&&x!=='E'?'*':x)
    let a=t.filter(x=>x>10).sort((x,y)=>x-y)
    t=t.map(x=>x>10?20+2*a.indexOf(x)+x%2:x)
    return t
 }
 function append(w){
     if(w.length&&w.at(-1)!=='E')return [[w.concat("E"),"E"]]
     let out=[["E"],[1],[2],[3]].map(([x])=>[w.concat(x),''+x])
     let a=w.filter(x=>x>10).length
     for(let i=0;i<=a;i++)for(let j=0;j<2;j++){
       let z=20+2*i;out.push([w.map(x=>x>=z?x+2:x).concat(z+j),''+(j+4)+'.'+i])
     }
     return out
 }
 function walk(){
   let M=new Map(),queue=[],miss=[],loops=0,seen=0,trace=false
   const keyW=(w,a)=>w.join(',')+':'+a
   function state(w,a){
      let key=keyW(w,a),m=M.get(key)
      if(!m){m={w,a,edges:null,dom:[]};M.set(key,m)}
      return m
   }
   function rep(w,a){
     let W=w.map(c=>c==='E'?'E':'H').join(''),x=w.map((_,i)=>{
       let y=validsets(w.slice(i)),b=[0];
       for(let h=1;h<16;h++)b[h]=b[h&(h-1)]|y[31-Math.clz32(h&-h)]
       return b
     });
     let s=a?starter(w):0;
     return [x,s]
   }
   function trans(m){
     let {w,a}=m;m.edges=[]
     for(let [t,k] of append(w)){
       
       let [x,s]=rep(t,a),y=null,b=0,g=0,v=a;
       if(k!=='E'){
          if(t.length>=lim){g=1;v=false;t=t.slice(1)}
          t=t.concat('E');[y,b]=rep(t,v)
       }
       let dst=state(trim(t),v&&t.length<lim)
       m.edges.push([k,x,s,y,b,g,dst])
     }
   }
   function put(m,u,z){
     let v=0,w=0,t=m.dom;
     for(let i=0;i<u.length;i++)if(i<8)v|=u[i]<<(4*i);else w=u[i];
     for(let i=0;i<t.length;i+=2)if((v&t[i])===t[i]&&(w&t[i+1])===t[i+1])return;
     let j=0
     for(let i=0;i<t.length;i+=2)if((v&t[i])!==v||(w&t[i+1])!==w){t[j++]=t[i];t[j++]=t[i+1]}
     t.length=j;t.push(v,w);
     queue.push([m,u,z,v,w])
   }
   put(state([],true),[15],"")
   let i=0
   for(;i<queue.length&&!miss.length;i++){
     let [m,u,z,r,h]=queue[i];queue[i]=null;
     let t=m.dom,p=false;
     for(let i=0;i<t.length;i+=2)if(t[i]===r&&t[i+1]===h){p=true;break}
     if(!p)continue;
     if(!m.edges)trans(m)
     seen++;
     for(let [k,x,s,y,b,g,dst] of m.edges){
       loops++;let q=s;
       for(let j=0;j<u.length;j++)q|=x[j][u[j]];
       let v=u.slice(g);
       if(!q)miss.push([z+','+k,m.w,u]);
       v.push(q&15);
       if(y){
          let q=b;
          for(let j=0;j<v.length;j++)q|=y[j][v[j]];
          if(!q)miss.push([z+','+k+',E',m.w,u]);
          v.push(q&15)
       }
       if(v.length>lim)v=v.slice(1)
       put(dst,v,trace?z+','+k+(y?',E':''):'')
     }
   }
   return [queue.length,i,M.size,seen,loops,miss.slice(0,10)]
 }
 return {walk}
}
const [T,nT,wT]=iterwords(9,3,6,2);
if(auditCuts(T)!==nT)throw Error('bad cut table')
const [T0,n0,bad]=makeT(), [D,U,N]=makeTable(T0,gen()); if(bad)throw Error("rejected fixed-axis mask");
const [V,vn,vt]=makeV(),[V4,wn,wt]=makeV4([0],[0,1]),[V4l,ln,lt]=makeV4([1],[0]);
for(let i in V4)for(let k in V4[i])V4[i][k]=V4[i][k].map((x,j)=>x|V4l[i][k][j])
const [D4,_,kt,kn]=makeD4([0],[0,1],[0,1,2,3],[0,1,2,3],5,false)
verifyBridge();pathStarts()
const R={};for(let [w,L] of Object.entries(T)){
    let z=R[w]=Array(5).fill(0)
    for(let [p,q] of L)z[p]|=1<<q;
}
console.log('cuts',nT,wT,'tiny',n0,bad,N,'vacancies',vn,vt,wn,wt,ln,lt,'four',kn,kt)
const answer=build(R,D,D4,V,V4).walk()
console.log('closure',JSON.stringify(answer))
if(answer[0]!==answer[1]||answer[5].length)throw Error('closure failed')
