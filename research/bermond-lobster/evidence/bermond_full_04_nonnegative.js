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

function auditMixed(w,side,base,row){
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
       K=u;for(let j=0;j<base;j++)link(K,add(1))
     }
   }
 }
 const last=(side+w.length-1)%2,N=s.length-1,exact=v=>v.slice().sort((i,j)=>i-j).every((a,k)=>a===k)
 function ok(b){if(!b)throw Error("invalid mixed row: "+w+JSON.stringify(row))}
 ok(K>=0&&s.length===B.length&&exact(s)&&Number.isInteger(y)&&0<=y&&y<=B.length)
 let filter=x=>x.filter(v=>v>0).map(v=>v-1),k=path.indexOf(K+1)
 ok(filter(path).length===L.length&&exact(filter(path))&&b.length===H.length)
 function counts(x){ok(x.every(v=>v>0||v<0&&-v<=H.length));return H.map((_,i)=>x.filter(v=>v===-i-1).length)}
 ok(counts(path).join(',')===b.join(','))
 if(p!==4)ok(side?s[sp[0]]===p&&p<y:path.indexOf(sp[0]+1)===p)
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
   if(w[i]==='H'){
      if(!a){h.push(add(1));edge(site,h.at(-1))}
      else {if(K>=0)return [];K=add(0);edge(K,site);for(let j=0;j<(op.base||0);j++)edge(K,add(1))}
   }
 }
 let D=h.length,N=v[1].length-1,L=v[0].length,last=(side+n-1)%2
 if(K<0||D>3||N>lim)return []
 let Xp=sp[0],Xq=sp.at(-1),codes={},all=[]
 let tp=side===0,tq=last===0;
 let bit=r=>1<<r,goal=bit(N)-1
 let count=(a)=>{let b=Array(D).fill(0);for(let i of a)if(i<0)b[-1-i]++;return b}
 function check(y,path,Bm,loops){
   let k=path.indexOf(K+1),p=tp?path.indexOf(Xp+1):Bm[Xp],q=tq?path.length-1-path.indexOf(Xq+1):N-Bm[Xq]
   let tp0=tp||p<y,tq0=tq||Bm[Xq]>=y
   let T=c=>c<0?[Bm[h[-1-c]]]:v[0][c-1].map(i=>Bm[i])
   let low=0,high=path.length;
   for(let i=0;i<path.length;i++){
      for(let z of T(path[i])){
        if((z<y)!==(z+i<k+y))return
        if(z<y)low=i+1
        else if(high===path.length)high=i
      }
   }
   let b=count(path)
   for(let P of (p>3||!tp0?[4]:[p,4]))for(let Q of (q>3||!tq0?[4]:[q,4])){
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
     if(!U&&m===goal){for(let y=0;y<=N+1;y++)check(y,path,Bm,loops);loops.length=l;return}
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
  let t=mixed(w,op),n=w.split("H").length-2,T={};
  for(let p=0;p<=4;p++)for(let q=0;q<=4;q++) T[''+n+0+0+p+q]=[]
  for(let [p,q,b,c] of t)T[''+n+0+0+p+q].push({b,...c})
  for(let a of t)auditMixed(w,op.side,op.base,a);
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


function build(R,D,D4,V,V4,lim=9){
 const num=x=>x==='E'?6:x>10?4+x%2:x;
 const sm=x=>x==='E'?0:x;
 function key(v){
   let t=v.map(num).join('')
   for(let i=1;i<v.length;i++)for(let j=0;j+i<v.length;j++)t+=+(sm(v[j])<=sm(v[j+i]))
   return t
 }
 function validsets(w){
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
     if(a.includes('*')||base&&b.includes('*'))continue;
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
 function starter(w){
    let q=validsets(w).reduce((a,b)=>a|b,0)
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
    if(W==='EEEEH')q|=4
    if((W==='EEHEH'&&w[4]===1||W==='EEHEHE')&&w[2]>=1&&w[4]>=1)q|=2
    return q
 }
 function trim(w){
    if(w.length>=lim){
       w=w.slice(1);
    }
    let first=Math.max(0,w.length-7);

    let t=w.map((x,i)=>i<first&&x!=='E'&&x!==0?'*':x)
    let a=t.filter(x=>x>10).sort((x,y)=>x-y)
    t=t.map(x=>x>10?20+2*a.indexOf(x)+x%2:x)
    return t
 }
 function append(w){
     if(w.length&&w.at(-1)!=='E')return [[w.concat("E"),"E"]]
     let out=[["E"],[0],[1],[2],[3]].map(([x])=>[w.concat(x),''+x])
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
const [ST,strongN,strongP]=both();console.log('zero axis',strongN,strongP);
alternating();specialMixed();const MXA=mixedTable();
const answer=build(R,D,D4,V,V4).walk()
console.log('closure',JSON.stringify(answer))
if(answer[0]!==answer[1]||answer[5].length)throw Error('closure failed')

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
