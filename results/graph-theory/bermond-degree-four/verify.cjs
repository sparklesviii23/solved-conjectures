#!/usr/bin/env node
'use strict';
const fs = require('node:fs');
const path = require('node:path');
const read = (file) => fs.readFileSync(path.join(__dirname, 'data', file), 'utf8');

function certify(Fraw,Braw,Uraw,trim=false){
 const letters="0123456789abcd",alphabet="0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ+";
 const heads=Object.fromEntries([[0,0],[0,1],[0,2],[0,3],[1,1],[1,2],[1,3],[2,2],[2,3],[3,3],[1],[2],[3],[0],[]].map((h,i)=>[i.toString(16),h]));
 const chk=(b,m)=>{if(!b)throw Error(m)};
 const rev=s=>[...s].reverse().join(''), path=(p,n)=>n===0||n>=2*p+1&&(!p||n!==4*p+1);
 const D=['eb','0b','da','dc'],F=new Set(Fraw.trim().split(/\s+/));
 const E=n=>'e'.repeat(n);
 const B=new Set(),U=new Set(),usedB=new Set(),usedU=new Set();
 function block(row,ordinary){
  let [key,enc]=row.split(':'),s=ordinary?key.slice(1):key.slice(1,-1),z=[...enc].map(c=>alphabet.indexOf(c)),a=+key[0],b=ordinary?0:+key.at(-1),C=[],P=[],edges=[];
  let add=(c,parent=null)=>{let i=C.length;C.push(c);if(parent!==null)edges.push([i,parent]);return i};
  if(ordinary)add(1);
  for(let t of s){let c=P.length%2,u=add(c,P.length?P.at(-1):ordinary?0:null);P.push(u);
   for(let j of heads[t]){let h=add(1-c,u);for(let l=0;l<j;l++)add(c,h)}}
  const iv=(v,r=0)=>chk(v.every(x=>Number.isInteger(x)&&x>=r&&x<r+v.length)&&new Set(v).size===v.length,key);
  chk(z.length===C.length&&P.length,key);
  let u=P.at(-1);
  if(ordinary){iv(z);chk(z[u]===a,key);iv(edges.map(([i,j])=>Math.abs(z[i]-z[j])),1);U.add(key)}
  else{for(let c of [0,1])iv(z.filter((x,i)=>C[i]===c));iv(edges.map(([i,j])=>z[i]+z[j]));
   chk(z[0]===a&&z[u]===C.filter(c=>c===C[u]).length-1-b,key);B.add(key)}
 }
 for(let r of Braw.trim().split(/\s+/))block(r,false);
 for(let r of Uraw.trim().split(/\s+/))block(r,true);
 const get=(p,w,q)=>B.has(p+w+q)?p+w+q:B.has(q+rev(w)+p)?q+rev(w)+p:null;
 const need=(w,p=0)=>{chk(U.has(p+w),"U "+p+w);usedU.add(p+w)};
 let levels=Array(10).fill(0);
 for(let t of F){chk(/^[0-9a-d]([0-9a-e]*[0-9a-d])?$/.test(t),'shape '+t);levels[t.replaceAll('e','').length]++}
 for(let d of D)for(let p=1;p<=4;p++)for(let m=0;m<=2*p;m++)need(d+E(m),p);
 let mx=0,mi=0,mc=0,nn=0,exceptions=0;
 const L={},options={},contexts={};for(let x of letters){
 const h=heads[x].map(i=>'dabc'[i]);
 contexts[x]=['','X',...['d','e','0'].filter(c=>h.length===2&&h.some(y=>D.includes(c+y)))];
 for(let ctx of contexts[x]){
 let modes=options[x+ctx]=(ctx==='X'?[1,2,3,4]:[0]).map(p=>[p,x]);
 if(h.length===2)for(let j of [0,1])if(!D.includes(ctx+h[1-j]))modes.push([0,h[j]]);
 let a=L[x+ctx]=[];
 for(let [p,y] of modes)for(let i=0;i<=12;i++)for(let q=1;q<=4;q++){
 let r=get(p,y+E(i),q);if(r)a.push([i,q,r])}
 if(ctx&&ctx!=='X')for(let i=0;i<=9;i++)for(let q=1;q<=4;q++)if(U.has(q+ctx+x+E(i)))a.push([i,q,'U:'+q+ctx+x+E(i)]);
 }}
 function direct(x,u,ctx){
 if(F.has(u))return;
 for(let [p,y] of options[x+ctx]){
 let row=get(p,y+u.slice(1),0);if(row){usedB.add(row);return}}
 if(ctx==='X'){
 for(let s=0;s<=7;s++)for(let p=1;p<=4;p++){
 let row=get(p,E(s)+u,0);if(!row)continue;
 usedB.add(row);mc=Math.max(mc,s);
 for(let k=0;k<s;k++)for(let d of D)need(d+E(k)+u);
 return}throw Error("special "+u)}
 if(ctx){exceptions++;need(ctx+u);return}
 throw Error("missing "+u)}
 for(let x of letters)for(let ctx of contexts[x])direct(x,x,ctx);
 for(let t of F){
 let R=[];for(let j=0;j<=13;j++)for(let q=1;q<=4;q++){
 let row=get(q,E(j)+t,0);if(row)R.push([j,q,row])}
 let threshold=Math.min(...R.map(([j,q])=>j+4*q+2));chk(Number.isFinite(threshold),'R '+t);
 mi=Math.max(mi,threshold);
 for(let m=1;m<=threshold;m++){
 let r=R.find(([j,q])=>m===threshold?m>=j+4*q+2:path(q,m-j));
 if(r)usedB.add(r[2]);
 else{let w=E(m-1)+t;if(!D.includes(w))need(w)}
 }
 for(let x of letters)for(let ctx of contexts[x]){
 let joins=[];for(let [i,p,a] of L[x+ctx])for(let [j,q,b] of R)if(p===q)joins.push([i+j,p,a,b]);
 let stop=Math.min(...joins.map(([j,p])=>j+4*p+2));chk(Number.isFinite(stop),'join '+ctx+x+':'+t);mx=Math.max(mx,stop);
 for(let k=0;k<=stop;k++){
 let pair=joins.find(([j,p])=>k===stop?k>=j+4*p+2:path(p,k-j));
 if(pair){if(pair[2].startsWith('U:'))usedU.add(pair[2].slice(2));else usedB.add(pair[2]);usedB.add(pair[3]);}
 else direct(x,x+E(k)+t,ctx);nn++;
 }
 }
 }
 if(trim)return [usedB,usedU];
 return [B.size,U.size,F.size,levels,mi,mx,mc,nn,exceptions,usedB.size,usedU.size]
}

const actual = certify(read('frontier.txt'), read('blocks.txt'), read('trees.txt'));
const expected = [45498,9092,1317,[0,9,175,632,400,73,16,11,1,0],22,31,7,499289,2350,44646,8388];
if (JSON.stringify(actual) !== JSON.stringify(expected)) {
  throw Error('Certificate totals differ: ' + JSON.stringify(actual));
}
console.log('PASS ' + JSON.stringify(actual));
