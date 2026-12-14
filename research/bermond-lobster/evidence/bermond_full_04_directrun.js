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
 for(let l of L)for(let r of R)for(let p=0;p<=(!l&&!r?4:3);p++)for(let q=0;q<=4;q++){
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
   if(word[i]!=='E'){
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
   for(let i of head){if(word[sites.indexOf(nbr[i][0])]==='D')continue;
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
     let n=w.replaceAll('D','H').split('H').length-1
     if(n>=2&&n<=3){
      let S=[],has=new Set()
      for(let mask=0;mask<(1<<n);mask++){
        if(!mask&&seedcase===1||mask&&seedcase===0)continue
        if(w.split('').filter(c=>c!=='E').some((c,j)=>c==='D'&&mask>>j&1))continue;let A=rows(w,P,mask,K)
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
    if(!w.length||w.endsWith("E")){calc(w+"H");calc(w+"D")}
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
       if(w[i]!=="E"){
          b[1-x].push(h[t]);e.push(x?[h[t],s[i]]:[s[i],h[t]]);
          if(l[t]!==-1){b[x].push(l[t]);e.push(x?[h[t],l[t]]:[l[t],h[t]])}
          if(w[i]==="D")check(l[t]===-1);else J.push([x,h[t],I[J.length]]);t++;
       }
    }
    check(s.length===w.length&&h.length===t&&l.length===t&&I.length===J.length)
    const exact=a=>a.sort((x,y)=>x-y).every((v,j)=>j===v)
    check(exact(b[0])&&exact(b[1])&&exact(e.map(([x,y])=>x+y)))
    let last=(w.length-1)%2;
    check(p===4||p===s[0]);check(q===4||q===b[last].length-1-s.at(-1))
    for(let i=0;i<J.length;i++){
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

function auditMixed(w,side,base,row,fixed=false){
 const [p,q,b,{s,path,y,P}]=row
 let A=[],L=[],B=[],H=[],sp=[],K=-1
 function add(side){return (side?B:L).push([])-1}
 function link(a,b){L[a].push(b)}
 for(let i=0;i<w.length;i++){
   let c=(side+i)%2,t=add(c)
   sp.push(t)
   if(i>0)c?link(sp[i-1],t):link(t,sp[i-1])
   if(w[i]==='H'||w[i]==='D'){
     let u=add(1-c);c?link(u,t):link(t,u)
     if(w[i]==='D')continue
     if(!c)H.push(u)
     else{
       if(K!==-1)throw Error("too many opposite heads")
       if(!fixed)K=u;for(let j=0;j<base;j++)link(u,add(1))
     }
   }
 }
 const last=(side+w.length-1)%2,N=s.length-1,exact=v=>v.slice().sort((i,j)=>i-j).every((a,k)=>a===k)
 function ok(b){if(!b)throw Error("invalid mixed row: "+w+JSON.stringify(row))}
 ok((K>=0||y===0&&(fixed||base===0))&&s.length===B.length&&exact(s)&&Number.isInteger(y)&&0<=y&&y<=B.length)
 let filter=x=>x.filter(v=>v>0).map(v=>v-1),k=path.indexOf(K+1)
 ok(filter(path).length===L.length&&exact(filter(path))&&b.length===H.length)
 function counts(x){ok(x.every(v=>v>0||v<0&&-v<=H.length));return H.map((_,i)=>x.filter(v=>v===-i-1).length)}
 ok(counts(path).join(',')===b.join(','))
 if(p!==4)ok(side?s[sp[0]]===p&&(K<0||p<y):path.indexOf(sp[0]+1)===p)
 if(q!==4)ok(last?s[sp.at(-1)]===N-q&&N-q>=y:path.indexOf(sp.at(-1)+1)===path.length-1-q)
 let used=[0],scores=[],firstHigh=path.length,lastLow=-1
 function take(M,c,i,j){
    let r=c>0?L[c-1]:[H[-1-c]]
    for(let t of r){
       let z=s[t]
       ok(!(M&1<<z));M|=1<<z
       if(i>=0){
          scores.push(z+i);ok((z<y)===(z+i<k+y))
          if(z<y)lastLow=i;else firstHigh=Math.min(firstHigh,i)
       }else ok((j<=k)===(z<y))
    }
    ok(M&1);return M>>1
 }
 path.forEach((c,i)=>used.push(take(used.at(-1),c,i)))
 ok(used.at(-1)===(1<<N)-1&&scores.length===path.length+N&&exact(scores))
 for(let [v,[j,t]] of Object.entries(P)){
    ok(Number.isInteger(j)&&j>=0&&j<=path.length&&t.length&&t.every(c=>c<0)&&counts(t).join(',')===v)
    if(p!==4&&!side)ok(j>p)
    if(q!==4&&!last)ok(j<=path.length-1-q)
    ok(j<=k?j<=firstHigh:j>lastLow)
    let m=used[j];for(let c of t)m=take(m,c,-1,j)
    ok(m===used[j])
 }
}
function mixed(w,op={}){
 // classify all single off-axis positive H
 let n=w.length, side=w.split('').reduce((v,u,i)=>u==='H'?v+(i%2?-1:1):v,0)<0?1:0;
 if(op.side!==undefined)side=op.side; let A=[],B=[],U=[],K=-1,h=[],v=[[],[]],hN=0,X,lim=op.cap||9,depth=op.depth||6;
 function edge(u,r){v[0][u].push(r);v[1][r].push(u)}
 let sp=[];
 function add(a){let i=v[a].length;v[a].push([]);return i}
 for(let i=0;i<n;i++){
   let a=(i+side)%2,site=add(a);sp.push(site)
   if(i)(a===0?edge(site,sp[i-1]):edge(sp[i-1],site))
   if(w[i]==='D')a?edge(add(0),site):edge(site,add(1));
   if(w[i]==='H'){
      if(!a){h.push(add(1));edge(site,h.at(-1))}
      else {if(K>=0)return [];let z=add(0);if(!op.fixed)K=z;edge(z,site);for(let j=0;j<(op.base||0);j++)edge(z,add(1))}
   }
 }
 let D=h.length,N=v[1].length-1,L=v[0].length,last=(side+n-1)%2
 if(D>(op.four?4:3)||N>lim)return []
 let Xp=sp[0],Xq=sp.at(-1),codes={},all=[]
 let tp=side===0,tq=last===0;
 let bit=r=>1<<r,goal=bit(N)-1
 let count=(a)=>{let b=Array(D).fill(0);for(let i of a)if(i<0)b[-1-i]++;return b}
 function check(y,path,Bm,loops){
   let k=path.indexOf(K+1),p=tp?path.indexOf(Xp+1):Bm[Xp],q=tq?path.length-1-path.indexOf(Xq+1):N-Bm[Xq]
   let tp0=tp||K<0||p<y,tq0=tq||Bm[Xq]>=y
   let T=c=>c<0?[Bm[h[-1-c]]]:v[0][c-1].map(i=>Bm[i])
   let low=0,high=path.length;
   for(let i=0;i<path.length;i++){
      for(let z of T(path[i])){
        if((z<y)!==(z+i<k+y))return
        if(z<y)low=i+1
        else if(high===path.length)high=i
      }
   }
   let b=count(path);if(op.internal&&!loops.length)return;
   for(let P of (p>3||!tp0?[4]:[p,4]))for(let Q of (q>3||!tq0?[4]:[q,4])){
     if(op.internal&&(P===4||Q===4))continue;
     if(op.P!==undefined&&op.P!==P||op.Q!==undefined&&op.Q!==Q)continue
     let M={}
     for(let [j,x] of loops){
       if(P<4&&tp&&j<=p||Q<4&&tq&&j>path.length-1-q)continue;
       if(j<=k?j>high||x.some(c=>T(c)[0]>=y):j<low||x.some(c=>T(c)[0]<y))continue
       M[count(x).join(',')]=[j,x]
     }
     let key=[P,Q,b.join(','),Object.keys(M).sort().join(';')].join(':')
     if(!codes[key]){codes[key]=1;all.push([P,Q,b,{s:[...Bm],path:[...path],y,P:M}])}
   }
 }
 function perm(Bm,rem){
   if(rem){
     for(let r=rem;r;r&=r-1){let bit=r&-r;Bm.push(31-Math.clz32(bit));perm(Bm,rem^bit);Bm.pop()}
     return
   }
   if(op.P!==undefined&&op.P!==4&&!tp&&Bm[Xp]!==op.P||op.Q!==undefined&&op.Q!==4&&!tq&&N-Bm[Xq]!==op.Q)return
   if(op.restrict&&!(Bm[0]===1&&Bm[1]===0||op.four&&Bm[0]===0&&Bm[1]===1))return;
   let heads=h.map(i=>bit(Bm[i])),S=v[0].map(y=>y.reduce((z,i)=>z|bit(Bm[i]),0)),memo={}
   function cycle(m){
     if(memo[m])return memo[m]
     let D={},seen=new Set([m]);
     function rec(u,path){
       if(path.length>depth)return
       for(let j=0;j<heads.length;j++){
         let f=heads[j];if(f&u||!((u|f)&1))continue
         let a=(u|f)>>1;path.push(-1-j)
         if(a===m)D[count(path).join(',')]=path.slice()
         else if(!seen.has(a)){seen.add(a);rec(a,path);seen.delete(a)}
         path.pop()
       }
     }
     rec(m,[]);return memo[m]=Object.values(D)
   }
   let path=[],loops=[]
   function step(m,U,seen,d){
     if(tp&&op.P!==undefined&&op.P<4&&(U&bit(Xp))&&path.length>op.P)return;
     let l=loops.length;
     for(let C of cycle(m))loops.push([path.length,C])
     if(!U&&m===goal){for(let y=0;y<=(K<0?0:N+1);y++)check(y,path,Bm,loops);if(!tq||path.length-1-path.indexOf(Xq+1)>=3){loops.length=l;return}}
     for(let r=U;r;r&=r-1){
       let t=r&-r,j=31-Math.clz32(t),f=S[j];
       if(f&m||!((m|f)&1))continue
       let a=(m|f)>>1;
       if(j===Xp&&tp&&op.P!==undefined&&op.P!==4&&path.length!==op.P)continue
       path.push(1+j);step(a,U^t,new Set([a]),0);path.pop();
     }
     if(d<depth)for(let i=0;i<D;i++){
       let f=heads[i];if(m&f||!((m|f)&1))continue
       let a=(m|f)>>1
       if(seen.has(a)&&!((tp&&(U&bit(Xp))&&path.length<3)||(tq&&!(U&bit(Xq))&&path.length-1-path.indexOf(Xq+1)<3)))continue;
       let V=new Set(seen);V.add(a);path.push(-1-i);step(a,U,V,d+1);path.pop()
     }
     loops.length=l
   }
   step(0,(1<<L)-1,new Set([0]),0)
 }
 perm([],(1<<(N+1))-1)
 return all
}
function mixRows(w,op={}){
  let t=mixed(w,op),n=[...w].filter((x,i)=>x==='H'&&i%2===op.side).length,T={};
  for(let p=0;p<=4;p++)for(let q=0;q<=4;q++) T[''+n+0+0+p+q]=[]
  for(let [p,q,b,c] of t)T[''+n+0+0+p+q].push({b,...c})
  for(let a of t)auditMixed(w,op.side,op.base,a,op.fixed);
  let P=Object.fromEntries(Object.entries(gen()).filter(([k,[b]])=>b.length===n))
  let [R,U,N]=makeTable(T,P)
  return [R,Object.fromEntries(Object.entries(U).map(([k,u])=>[k,u.map(i=>T[k][i])])),N,t.length]
}
function mixedTable(){
let R=[],counter=0,trials=0
function calc(w){
   let n=w.split('H').length-1
   let a=w.split('').filter((x,i)=>x==='H'&&i%2===0).length;
   if(n>=2&&n<=3)for(let side=0;side<=1;side++)if((side===0?n-a:a)===1){
       for(let base=0;base<=1;base++){
         let [D,U,r,t]=mixRows(w,{side,base})
         let E={};for(let [k,v] of Object.entries(D))E[k]=v.slice(0,5)
         R.push([w,side,base,E]);counter+=r;trials+=t
       }
   }
   if(w.length<8){
     calc(w+'E');if(!w.endsWith("H"))calc(w+'H')
   }
}
calc("");for(let base of [0,1]){
 let w="HEHEHEEHE", [D,U,r,t]=mixRows(w,{base,side:0,P:1,Q:1}), E={}
 for(let [k,v] of Object.entries(D))E[k]=v.slice(0,5)
 R.push([w,0,base,E]);counter+=r;trials+=t
}let M={};for(let row of R)(M[row[0]]??=[]).push(row);console.log('mixed',counter,trials);return M}

function specialMixed(){
  for(let r of [[2,1,[0,1],{"s":[3,0,4,1,2,6,5],"path":[2,-2,1,5,4,3],"y":5,"P":{"1,0":[3,[-1]]}}],[2,1,[3,1],{"s":[0,1,2,4,6,3,5],"path":[-1,-1,1,2,5,4,-1,-2,3],"y":3,"P":{"0,1":[9,[-2]]}}],[2,1,[2,1],{"s":[2,0,1,3,6,4,5],"path":[2,5,1,-1,4,-1,-2,3],"y":2,"P":{"3,1":[4,[-2,-1,-1,-1]],"2,2":[7,[-2,-1,-1,-2]],"0,1":[8,[-2]]}}]])auditMixed("HEDEHEEH",0,0,r)
  for(let r of [[1,1,[1,2,0],{"s":[1,0,5,4,7,2,3,6],"path":[3,2,1,-1,5,-2,-2,4],"y":2,"P":{"0,0,1":[3,[-3]],"0,1,1":[6,[-3,-2]],"0,1,0":[8,[-2]]}}],[1,1,[2,3,1],{"s":[1,0,5,4,7,3,2,6],"path":[3,2,1,-1,5,-2,-1,-3,-2,-2,4],"y":2,"P":{"1,0,2":[4,[-3,-3,-1]],"0,1,4":[4,[-3,-3,-2,-3,-3]],"2,3,2":[9,[-1,-2,-3,-2,-1,-3,-2]],"0,3,2":[10,[-2,-3,-3,-2,-2]],"1,0,0":[8,[-1]],"0,1,0":[11,[-2]]}}]])auditMixed("HEEHEHEHE",1,0,r)
}

function both(){
 let P=gen(), T={},R={},count=0,turns=0;
 for(let H=0;H<4;H++){
  let n=4,pv=Object.fromEntries(Object.entries(P).filter(([k,[b]])=>b.length===3));
  for(let l of [0,1])for(let p=l?0:1;p<=(l?4:3);p++)for(let q of [0,1,2]){
    let key="3"+l+(1-l)+p+q;let A=cones(4,l,1-l,p,q,l?6:5,H)
    count+=A.length
    let B=A.map(v=>{if(v.b[H]!==0||!valid(v,l,1-l,p,q))throw Error("bad");return {b:v.b.filter((x,j)=>j!==H),P:Object.fromEntries(Object.entries(v.P).filter(([d])=>d.split(',')[H]==='0').map(([k,v])=>[k.split(',').filter((x,j)=>j!==H).join(','),v]))}});
    T[key]=B
  }
  let [D,U,N]=makeTable(T,pv)
  let Z={};for(let [k,v]of Object.entries(D))Z[k]=v.slice(5,15)
  R[H]=Z;turns+=N;
 }
 return [R,count,turns]
}

function alternating(){
 let P=gen(),T={},pv=Object.fromEntries(Object.entries(P).filter(([k,[b]])=>b.length===3));
 for(let p of [1]){
 let A=cones(5,0,0,p,0,4,1).filter(v=>v.b[3]===0)
 let B=A.map(v=>{if(v.b[1]!==0||!valid(v,0,0,p,0))throw Error("bad");return {b:v.b.filter((x,j)=>!(j%2)),P:Object.fromEntries(Object.entries(v.P).filter(([d])=>d.split(',').filter((x,j)=>j%2).every(z=>z==="0")).map(([k,v])=>[k.split(',').filter((x,j)=>!(j%2)).join(','),v]))}});
 let [R,U,N]=makeTable({['300'+p+'0']:B},pv)
 let Z=Object.keys(pv).filter(k=>/^[12345][45][45]/.test(k))
 if(!Z.every(k=>R[k][p]&1))throw Error("alternation")
 console.log("alternating",A.length,N,Z.length)
 }
}


function verifyExtras(){
 // word, exit, seed widths a,b, insertion cut for b, seed labels
 let table=[
 ["EEHEEH",1,1,0,6,[4,5,8,0,7,2,6,1,3]],
 ["HEEH",2,0,0,3,[5,0,1,4,2,3]],
 ["EHEEH",2,0,0,5,[4,6,0,1,5,2,3]],
 ["EHEEH",3,0,0,4,[1,6,0,2,5,3,4]],
 ["HEH",2,1,0,3,[5,0,3,1,2,4]],
 ["HEH",3,1,0,4,[5,0,4,2,3,1]],
 ["EHEH",1,2,0,5,[4,7,0,5,6,3,1,2]],
 ["EHEH",2,2,0,3,[1,7,0,3,5,6,2,4]],
 ["EHEH",3,1,1,5,[4,7,0,5,1,3,2,6]],
 ["EHEHED",3,0,1,6,[6,9,0,1,8,2,7,4,3,5]],
 ["EHED",3,0,0,0,[2,5,0,1,3,4]],
 ["EDEHEE",2,1,0,0,[4,7,5,3,8,0,6,1,2]],
 ["EDEHEE",3,1,0,0,[2,7,6,1,8,0,4,5,3]]
 ]
 let ok=x=>{if(!x)throw Error("ordinary starter")}
 for(let [w,q,a,b,x,P] of table){
    let s=[],h=[],edges=[],n=0
    function add(i=-1){let v=P[n++];if(i>=0)edges.push([i,v]);return v}
    for(let c of w){
       s.push(add(s.at(-1)))
       if(c!=='E'){
         let v=add(s.at(-1));if(c==='D')continue
         h.push(v)
         for(let i=h.length===1?a:b;i>0;i--)add(v)
       }
    }
    let perm=(t,c)=>t.sort((x,y)=>x-y).every((z,i)=>z===i+c)
    ok(P.length===n&&perm(P.slice(),0)&&edges.length===n-1&&perm(edges.map(([u,v])=>Math.abs(u-v)),1))
    ok(q===s.at(-1)&&h[0]===0)
    if(h.length===2){
      ok(q<x&&x<=n)
      let k=h[1]<x?x-h[1]:h[1]+1-x
      for(let [u,v] of edges)ok(((u<x)!==(v<x))===(Math.abs(u-v)>=k))
    }else ok(h.length===1&&!x)
 }
}
verifyExtras();

function iterD(L,P=3,K=7,seedcase=0,limit=0){
 let T={},count=0,out=0
 function calc(w){
   if(w){
     let n=w.replaceAll('D','H').split('H').length-1
     if(w.includes("DD")&&!/HD|DH/.test(w)&&n<=6&&n+w.length<=13){
      let S=[],has=new Set()
      for(let mask=0;mask<(1<<n);mask++){
        if(!mask&&seedcase===1||mask&&seedcase===0)continue
        if(w.split('').filter(c=>c!=='E').some((c,j)=>c==='D'&&mask>>j&1))continue;let A=rows(w,P,mask,K)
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
    if(!w.endsWith("H"))calc(w+"H");calc(w+"D")
   }
 }
 calc("")
 return [T,count,out]
}

function seed(w,b,q,r,lim=40000){
 let A=[],E=[],X=[],H=[],n=0;
 function add(x=-1){let v=n++;A.push([]);if(x>=0){E.push([x,v]);A[x].push(v);A[v].push(x)}return v}
 let t=-1;
 for(let a of w){t=add(t);if(a==="E")continue;
    let h=add(t);if(a==="D")continue;
    let k=a==="H"?b[H.push(h)-1]:+a;
    for(let i=0;i<k;i++)add(h)
 }
 if(n>27)throw Error("too big");
 let Y=Array(n).fill(-1),V=Array(n).fill(-1),F=Array(n).fill(0),err=0;
 function can(v,x){
   if(V[x]>=0||Y[v]>=0)return false
   let mask=0
   for(let a of A[v])if(Y[a]>=0){
      let d=Math.abs(x-Y[a]);if(F[d]||mask&1<<d)return false;mask|=1<<d
   }
   return true
 }
 function put(v,x){V[x]=v;Y[v]=x;for(let a of A[v])if(Y[a]>=0)F[Math.abs(Y[a]-x)]=1}
 function rem(v,x){V[x]=-1;Y[v]=-1;for(let a of A[v])if(Y[a]>=0)F[Math.abs(Y[a]-x)]=0}
 function final(){
   let cc=[],I=H.map(h=>Y[h]);if(r>=0)I.splice(r,1)
   function walk(i){
      if(i===I.length)return cc.map(x=>x[0]);
      let h=I[i];outer:for(let x=q+1;x<=n;x++){
         let k=h<x?x-h:h+1-x;
         for(let j=0;j<i;j++){let [y,z]=cc[j],a=I[j];
           if(x===y||z===k||((h<y)!==(x<y))!==(z<k)||((a<x)!==(y<x))!==(k<z))continue outer;
         }
         for(let [j,l]of E)if(((Y[j]<x)!==(Y[l]<x))!==(Math.abs(Y[j]-Y[l])>=k))continue outer;
         cc.push([x,k]);let f=walk(i+1);if(f)return f;cc.pop()
      }
   }
   let a=walk(0)
   if(a)return [w,b,q,r,a,Y.slice()]
 }
 function rec(d){
   if(++err>lim)return;
   while(d>0&&F[d])d--;
   if(!d)return final()
   for(let x=0;x+d<n;x++){
      let y=x+d,v=V[x],u=V[y]
      if(v>=0&&u>=0)continue;
      if(v>=0||u>=0){
        let a=v>=0?v:u,k=v>=0?y:x;
        for(let b of A[a])if(can(b,k)){put(b,k);let t=rec(d-1);if(t)return t;rem(b,k)}
      }else{
        for(let edge of E)for(let j=0;j<2;j++){
            let a=edge[j],b=edge[1-j];if(!can(a,x))continue
            put(a,x);if(can(b,y)){put(b,y);let t=rec(d-1);if(t)return t;rem(b,y)}rem(a,x)
        }
      }
   }
 }
 if(r>=0)put(H[r],0);if(!can(t,q))return;put(t,q);return rec(n-1)
}
function auditMulti(row){
 let [w,b,q,r,c,P]=row,h=[],j=0,g=-1,E=[]
 const ok=x=>{if(!x)throw Error('multi '+JSON.stringify(row))}
 const full=(v,a)=>v.slice().sort((x,y)=>x-y).every((x,j)=>x===j+a)
 function add(p=-1){
    let y=P[j++];if(p>=0)E.push([p,y]);return y
 }
 for(let t of w){
   g=add(g)
   if(t==='E')continue;
   let v=add(g)
   if(t==='D')continue;
   let a=t==="H"?b[h.push(v)-1]:+t
   for(let i=0;i<a;i++)add(v)
 }
 ok(P.length===j&&E.length===j-1&&full(P,0)&&full(E.map(([x,y])=>Math.abs(x-y)),1)&&g===q)
 ok(h.length===b.length&&b.every(x=>Number.isInteger(x)&&x>=0))
 if(r!==-1){ok(h[r]===0);h.splice(r,1)}
 ok(c.length===h.length)
 let k=h.map((t,i)=>t<c[i]?c[i]-t:t-c[i]+1)
 ok(new Set(c).size===c.length&&new Set(k).size===k.length)
 for(let i=0;i<c.length;i++){
    let t=c[i];ok(Number.isInteger(t)&&q<t&&t<=j)
    for(let [a,b] of E)ok(((a<t)!==(b<t))===(Math.abs(a-b)>=k[i]))
    for(let l=0;l<c.length;l++)if(l!==i)ok(((h[l]<t)!==(c[l]<t))===(k[l]>k[i]))
 }
}
function makeMulti(dStart){
 let count=0
 function one(w,n){
   let m=w.split("H").length-1,L=dStart[w]??=[]
   function go(v){
     if(v.length<m){for(let a=0;a<=1;a++)go(v.concat(a));return}
     if(n+v.reduce((a,b)=>a+b,0)>16)return
     for(let q=0;q<=3&&q<n;q++)if(!L.some(([_,x,t])=>x===q&&t.every(x=>x<=1))){
       for(let r=q===0||m===0?-1:0;r<(q===0?0:m);r++){
          let z=seed(w,v,q,r,40000);if(!z)continue;
          auditMulti(z);count++;let [_,b,k,...rest]=z;L.push([w,k,b,...rest]);break
       }
     }
   }
   go([])
   if(!L.length)delete dStart[w]
 }
 function scan(w,n){if(/HD|DH/.test(w))return;
   if(n>14||w.length>8)return;
   if((w.startsWith("H")?(w.length<=7||w.split("H").length>=4):w.length<=6)&&w.length>=2)one(w,n)
   scan(w+"E",n+1);scan(w+"D",n+2);if(!w.endsWith("H"))scan(w+"H",n+2);
 }
 scan("",0)
 console.log("multi",count)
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
   let T=raw(w),R=[31,31,31,31,31],v=w.slice().reverse(),order=v.map((_,i)=>i).filter(i=>v[i]>10).sort((a,b)=>v[a]-v[b]);
   function go(i){
     if(i===order.length){
       let b=raw(v);for(let j=0;j<=4;j++)R[j]&=b[j];return
     }
     go(i+1)
     let x=order[i-1],y=order[i]
     if(i>0&&x>y&&v[x]%2===v[y]%2){
       let z=v[y];v[y]=v[x];go(i+1);v[y]=z
     }
   }
   go(0)
   for(let i=0;i<=4;i++)for(let j=0;j<=4;j++)if(R[j]&1<<i)T[i]|=1<<j
   return T
 }
 function raw(w){
   let W=w.map(x=>x==='E'?'E':'H').join(''), T=R[w.includes(0)?w.map(x=>x===0?'D':x==='E'?'E':'H').join(''):W]?.slice()||[0,0,0,0,0];
   if((W==='HEHEHEHE'||W==='EHEHEHEH')&&w.includes(0)){
      let l=+(W[0]==='E'),i=w.indexOf(0)>>1,h=key(w.filter((x,j)=>j%2===l&&j>>1!==i)),b=ST[i][h]
      for(let p=0;p<=4;p++)T[p]|=b[l*5+p]
   }
   if(W==='HEHEHEHEH'&&w[2]===0&&w[6]===0&&w[4]>=4&&w[8]>=4&&w[0]!==0)T[1]|=1;
   if(W==='HEHEHEEH'&&w[2]===0&&w[0]>=2&&(w[4]>=w[0]||w[4]===1))T[2]|=2;
   if(W==='HEEHEHEHE'){
      if((w[3]>=2&&w[5]>=3&&w[7]===1)||(w[3]===1&&w[5]>=2))T[1]|=2;
      if(["455000","555000"].includes(key([w[3],w[5],w[7]])))T[1]|=2
   }
   
   for(let [Y,side,base,H] of MXA[w.map(x=>x==='E'?'E':x===0?'D':'H').join('')]||[]){
     let a=w.filter((x,i)=>x!=='E'&&x!==0&&(i%2===side)),b=w.filter((x,i)=>x!=='E'&&x!==0&&(i%2!==side));
     if(base>1&&!b.every(x=>x>=base)||a.includes('*')||base&&b.includes('*')||base<0&&(b.length!==1||b[0]!==-base))continue;
     let S=H[key(a)]
     if(S)for(let i=0;i<5;i++)T[i]|=S[i]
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
      if(n===4&&c>=0){let h=key(v.filter((x,i)=>i!==c));B=V4?.[c]?.[h];}
      else if(n===4)B=D4?.[key(v)]
      else B=(c>=0?V:D)?.[key(v)]
      if(!B)continue
      for(let p=0;p<5;p++)T[p]|=B[(2*l+r)*5+p]
   }
   return T
 }
 function starter(w,plain=false){
    let q=plain?0:validsets(w).reduce((a,b)=>a|b,0)
    let W=w.map(x=>x==='E'?'E':'H').join('')
    if(W==='EHEHEE'&&w[1]===0&&w[3]>=1)q|=12;
    if(W==='H')q|=(1<<Math.min(4,w[0]+2))-1;
    if(!W.includes("H"))q|=(1<<Math.min(4,W.length))-1
    if(W==='EEHEEH'&&w[2]>=1)q|=2
    if(W==='HEEH')q|=4
    if(W==='EHEEH')q|=12
    if(W==='HE')q|=(w[0]===0?7:15)
    if(W==='HEH'&&w[0]>=1)q|=12;
    if(W==='EHEH'&&(w[1]>=1||w[3]===0))q|=8;
    if(W==='EHEH'&&w[1]>=2)q|=6;
    if(W==='EHEHEH'&&w[5]===0&&w[3]>=1)q|=8;
    if(W==='EH')q|=4;
    if(W==='EEH')q|=10
    if(W==='EEHE'&&w[2]>=1)q|=w[2]>1?12:4
    if(W==='EEHEE')q|=(w[2]>0?14:4)
    if(W==='EEEEH')q|=w[4]>=2?6:4
    if((W==='EEHEH'&&w[4]===1||W==='EEHEHE')&&w[2]>=1&&w[4]>=1)q|=2
    if(w[0]===0&&w.length<=7)q|=starter(["E","E"].concat(w.slice(1)),plain)
    let h=w.filter(x=>x!=='E'&&x!==0);
    for(let [t,z,b] of dStart[w.map(x=>x==='E'?'E':x===0?'D':'H').join('')]||[])if(h.every((x,i)=>b[i]<=1||x>=b[i]))q|=1<<z
    if(w[0]===1){
     if(w.length<=7)q|=starter(["E","E","E"].concat(w.slice(1)),plain)
     if(plain)return q
     if(w.length<=8)q|=validsets(["E","E"].concat(w.slice(1)))[0]
     let z=validsets(["E"].concat(w.slice(1)))
     q|=z[0]|z[1]
   }
   return q
 }
 const types=w=>w.map(x=>x==="E"?"E":x===0?"D":"H").join("")
 const prefixes=new Set(),begins=new Set();
 for(let t of [MXA,R,dStart])for(let k of Object.keys(t))for(let i=1;i<k.length;i++){
    if(t===dStart)begins.add(k.slice(0,i))
    else prefixes.add(k.slice(0,i))
 }
 function trim(w,a){
   if(w.length>=lim){w=w.slice(1);a=false}
   let k=types(w)
   if(!a||!begins.has(k))while(k.length>1&&/[HD]D|D[HD]/.test(k)&&!prefixes.has(k)){
     k=k.slice(1);w=w.slice(1);a=false
   }
   if(w.length===8&&w[0]>1)w[0]='*'
   let u=w.filter(x=>x>10).sort((a,b)=>a-b)
   return [w.map(x=>x>10?20+2*u.indexOf(x)+x%2:x),a]
 }
 function append(w){
     if(w.at(-1)===0)return [[w.concat("E"),"E","E"],[w.concat(0),"0","E"]];let out=[["E"],[0],[1],[2],[3]].map(([x])=>[w.concat(x),''+x])
     let a=w.filter(x=>x>10).length
     for(let i=0;i<=a;i++)for(let j=0;j<2;j++){
       let z=20+2*i;out.push([w.map(x=>x>=z?x+2:x).concat(z+j),''+(j+4)+'.'+i])
     }
     return out.map(([w,k])=>[w,k,"E"])
 }
 function finish(w){
   let r=w.slice().reverse(),q=0,h=r.filter(x=>x!==0&&x!=='E')
   for(let [_,z,b] of dStart[types(r)]||[])if(h.every((x,i)=>b[i]<=1||x>=b[i]))q|=1<<z
   if(r[0]===1&&r.length<=7)q|=finish(w.slice(0,-1).concat("E","E","E"))
   if(r[0]===0&&r.length<=7)q|=finish(w.slice(0,-1).concat("E","E"))
   return q|starter(r,true)
 }
 function walk(){
   let M=new Map(),A=[],miss=[],loops=0,seen=0,trace=true
   function state(w,a){
      let key=w.join(',')+':'+a,m=M.get(key)
      if(!m){m={w,a,idx:A.length,edges:null,dom:[],drop:[]};M.set(key,m);A.push(m)}
      return m
   }
   const memo=new Map(),blocks=new Map();
   function edge(w){
      let key=w.join(',')
      if(memo.has(key))return memo.get(key)
      let u=validsets(w),v=u[0]|u[1]<<5|u[2]<<10|u[3]<<15|finish(w)<<20|u[4]<<24
      let y=blocks.get(v)
      if(!y){
         y=[0];y.fin=v>>20&15;y.free=u[4];for(let i=1;i<16;i++)y.push(y[i&(i-1)]|u[31-Math.clz32(i&-i)])
         blocks.set(v,y)
      }
      memo.set(key,y);return y
   }
   function rep(w,a){
     let x=w.map((_,j)=>edge(w.slice(-1-j)))
     return [x,a?starter(w):0,a?x.at(-1).free:0]
   }
   function trans(m){
     let {w,a}=m;m.edges=[]
     for(let [t,k,f] of append(w)){
       let [x,s,s2]=rep(t,a),y=null,b=0,b2=0,v=a
       if(k!=='E'&&k!=='0'){
          if(t.length>=lim){v=false;t=t.slice(1)}
          t=t.concat(f);[y,b,b2]=rep(t,v)
       }
       let dst=state(...trim(t,v))
       m.edges.push({x,s,s2,y,b,b2,dst,k,f})
     }
   }
   function clip(m,i){
       if(m.drop[i]!==undefined)return m.drop[i]
       if(!m.edges)trans(m)
       let S=0
       for(let {x,y,dst}of m.edges){
         let j=i+(y?2:1)
         if(j<=dst.w.length)S|=clip(dst,j)
         for(let a=1;a<16;a*=2)if(x[i][a]&(y?31:15)||y&&x[i].fin&a||y&&y[i+1]&&y[i+1][a]&15)S|=a;
         if(S===15)break;
       }
       return m.drop[i]=S
   }
   let head=0,end=0,cells=[],next=[],at=256,T=new Int32Array(256).fill(-1),pc=new Uint8Array(65536)
   for(let i=1;i<65536;i++)pc[i]=pc[i>>1]+(i&1)
   const weight=x=>pc[x&65535]*2+pc[x>>>16]+pc[x&255]
   function put(m,v,w,r,s,t,j){
     if(m.c===undefined){
        let c=15
        for(let i=1;i<=7&&i<=m.w.length;i++)c|=clip(m,i)<<(4*i)
        m.c=c;m.d=m.w.length>=8?clip(m,8):0
     }
     v&=m.c;w&=m.d;r&=m.c;s&=m.d;w|=s<<4
     let d=m.dom
     for(let i=d.length-3;i>=0;i-=3)if((v&d[i])===d[i]&&(w&d[i+1])===d[i+1]&&(r&d[i+2])===d[i+2])return
     let k=0
     for(let i=0;i<d.length;i+=3)if((v&d[i])!==v||(w&d[i+1])!==w||(r&d[i+2])!==r){d[k++]=d[i];d[k++]=d[i+1];d[k++]=d[i+2]}
     d.length=k;d.push(v,w,r)
     if(m.idx>=1<<18||j>=64)throw Error("too many states")
     let c=end>>16,b=(end&65535)*4
     if(!cells[c])cells[c]=new Int32Array(4<<16)
     let p=cells[c];p[b]=v;p[b+1]=m.idx<<14|w<<6|j
     p[b+3]=r;if(trace)p[b+2]=t;let h=weight(v)+weight(r)+pc[w];if(!next[c])next[c]=new Int32Array(65536);next[c][end&65535]=T[h];T[h]=end;at=Math.min(at,h)
     end++
   }
   function answer(row,v,w,z){
      let n=row.length
      if(n===9)z|=row[8][w]
      for(let i=0;i<8&&i<n;i++){z|=row[i][v&15];v>>>=4}
      return z
   }
   function dual(row,r,s){
      for(let j=0;j<row.length;j++)if((j===8?s:r>>>(4*j))&row[j].fin)return true
      return false
   }
   function history(i){
      let a=[]
      while(i>0){
         let p=cells[i>>16],b=4*(i&65535),j=p[b+1]&63;
         i=p[b+2]
         let t=cells[i>>16],m=A[t[4*(i&65535)+1]>>>14],z=m.edges[j]
         if(z.y)a.push(z.f)
         a.push(z.k)
      }
      return ','+a.reverse().join(',')
   }
   put(state([],true),15,0,15,0,0,0)
   for(;head<end&&miss.length<1&&head<500000000;head++){
     while(T[at]===-1)at++;let iter=T[at];T[at]=next[iter>>16][iter&65535];let q=cells[iter>>16],b=(iter&65535)*4,v=q[b],y=q[b+1],w=y>>6&15,w2=y>>10&15,v2=q[b+3],m=A[y>>>14];
     
     let t=m.dom,p=false
     for(let i=0;i<t.length;i+=3)if(t[i]===v&&t[i+1]===(w|w2<<4)&&t[i+2]===v2){p=true;break}
     if(head%1000000===999999)console.log('progress',head,end,seen,process.memoryUsage().rss);if(!p)continue
     if(!m.edges)trans(m)
     seen++
     for(let i=0;i<m.edges.length;i++){
       loops++;let z=m.edges[i],u=answer(z.x,v,w,z.s)
       if(!u&&!dual(z.x,v2,w2))miss.push([(trace?history(iter)+',':'')+z.k,m.w,v,w,v2,w2])
       let x=(v<<4)|(u&15),l=v>>>28,x2=(v2<<4)|(answer(z.x,v2,w2,z.s2)&15),l2=v2>>>28
       if(z.y){
          let a=answer(z.y,x,l,z.b);if(!a&&!dual(z.y,x2,l2))miss.push([history(iter)+","+z.k+",E",m.w,v,w,v2,w2])
          l=x>>>28;x=(x<<4)|(a&15);let t2=answer(z.y,x2,l2,z.b2);l2=x2>>>28;x2=(x2<<4)|(t2&15)
       }
       put(z.dst,x,l,x2,l2,iter,i)
     }
   }
   return [end,head,M.size,seen,loops,miss]
 }
 return {walk,validsets,starter}
}


// Begin tables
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
const [ST,strongN,strongP]=both();console.log('zero axis',strongN,strongP);
alternating();specialMixed();const MXA=mixedTable();

const [Td,nd,wd]=iterD(8,3,6,2)
if(auditCuts(Td)!==nd)throw Error("bad D")
for(let [w,L] of Object.entries(Td)){
 let z=R[w]=Array(5).fill(0)
 for(let [p,q] of L)z[p]|=1<<q
}
console.log("D cuts",nd,wd)
let dStart={}
let aM=0,bM=0,cM=0;
function enrich(w,op){
 let [r,t,z,n]=mixRows(w,op);if(!n)return;
 let f=Object.fromEntries(Object.entries(r).map(([k,v])=>[k,v.slice(0,5)]));
 (MXA[w]??=[]).push([w,op.side,op.fixed?-op.base:op.base,f]);aM++;bM+=n;cM+=z;
}
function fillD(w){if(/HD|DH/.test(w))return;
 let k=w.length+w.replaceAll("E","").length;
 if(w.length>7||k>11)return
 if(/[HD]D|D[HD]/.test(w)&&w.includes("H")){
    for(let side of [0,1]){
      let n=[...w].filter((x,i)=>x==="H"&&i%2===side).length,t=w.split("H").length-1-n
      if(n<1||n>3||t>1)continue
      for(let base=0;base<=t;base++)enrich(w,{side,base,depth:5,cap:5})
    }
 }
 fillD(w+'E');fillD(w+'D');if(!w.endsWith('H'))fillD(w+'H')
}
fillD("");console.log("D mixed",aM,bM,cM)
for(let [w,op] of [["DDEHEHEH",{"side":1,"base":0,"depth":5,"P":1,"restrict":true}],["DDEHEHE",{"side":1,"base":0,"depth":5,"P":1,"restrict":true}],["DDEHEH",{"side":1,"base":0,"depth":5,"P":1,"restrict":true}],["DEHEHEH",{"side":0,"base":0,"depth":5,"P":1,"restrict":true}],["DEHEHEH",{"side":0,"base":0,"depth":5,"P":2,"internal":true}],["DEHEHEH",{"side":0,"base":0,"depth":5,"P":3,"internal":true}],["DDEEHE",{"side":0,"base":0,"P":3,"depth":5,"cap":6,"internal":true}],["DDEEHED",{"side":0,"base":0,"P":3,"depth":5,"cap":6,"internal":true}],["DEHEHE",{"side":0,"base":0,"P":2,"depth":6,"cap":7,"internal":true}],["DEHEHE",{"side":0,"base":0,"P":3,"depth":6,"cap":7,"internal":true}],["DEHEHED",{"side":0,"base":0,"P":2,"depth":6,"cap":7,"internal":true}],["DEHEHED",{"side":0,"base":0,"P":3,"depth":6,"cap":7,"internal":true}],["DEHEH",{"side":0,"base":0,"P":2,"depth":6,"cap":7,"internal":true}],["DEHEH",{"side":0,"base":0,"P":3,"depth":6,"cap":7,"internal":true}],["DEDEHEH",{"side":0,"base":0,"P":3,"depth":6,"cap":7,"internal":true}],["DEDEHEDE",{"side":0,"base":0,"P":3,"depth":6,"cap":7,"internal":true}],["EEDEHE",{"side":0,"base":0,"P":1,"depth":6,"cap":7,"internal":true}],["EEDEHE",{"side":0,"base":0,"P":2,"depth":6,"cap":7,"internal":true}],["EEDEHE",{"side":0,"base":0,"P":3,"depth":6,"cap":7,"internal":true}],["EEDEHEH",{"side":0,"base":0,"P":1,"depth":6,"cap":7,"internal":true}],["EEDEHEH",{"side":0,"base":0,"P":2,"depth":6,"cap":7,"internal":true}],["EEDEHEH",{"side":0,"base":0,"P":3,"depth":6,"cap":7,"internal":true}],["EEDEHEHE",{"side":0,"base":0,"P":1,"depth":6,"cap":7,"internal":true}],["EEDEHEHE",{"side":0,"base":0,"P":2,"depth":6,"cap":7,"internal":true}],["EEDEHEHE",{"side":0,"base":0,"P":3,"depth":6,"cap":7,"internal":true}]])enrich(w,op);
console.log("D targeted",aM,bM,cM);makeMulti(dStart);
{

let Q=0
function main(w,n,m){if(/HD|DH/.test(w))return;
 if(n>13||w.length>8||m>3)return;
 if(w.startsWith("H")&&w.endsWith("H")&&m>=2){
  for(let q of [1,2,3]){
    let ws=[]
    function test(v,S){
       if(S+n>(m===2?14:15))return;
       if(v.length<m){for(let i of [0,1,2,3])test(v.concat(i),S+i);return}
       if(ws.some(x=>v.every((y,i)=>x[i]<=Math.max(y,1))))return
       for(let r of [0,m-1,...(m===3?[1]:[])]){
          let t=seed(w,v,q,r,80000);if(!t)continue;
          auditMulti(t);ws.push(v);(dStart[w]??=[]).push([w,q,v,...t.slice(3)]);Q++;return
       }
    }
    test([],0)
  }
 }
 main(w+'E',n+1,m);main(w+'D',n+2,m);if(!w.endsWith("H"))main(w+'H',n+2,m+1)
}
main("H",2,1);console.log("extras",Q)
}
// Begin closure
const answer=build(R,D,D4,V,V4).walk();console.log("closure",JSON.stringify(answer));if(answer[0]!==answer[1]||answer[5].length)throw Error("closure failed");
