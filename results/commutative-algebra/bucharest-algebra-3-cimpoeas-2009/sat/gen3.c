/* Tight case n = d + q(d+1), k = d + q. Layer 1 (bracket rule, proved in result.md): each d-set F gets
   [F, F u Y_F], Y_F = closers left unmatched when each point of F opens q brackets and every other point of Z_n
   closes one. This program checks layer 1 (every (d+1)-set covered once, no overlap) and writes a CNF for the
   remainder R = {S : d <= |S| <= k, S not in layer 1}: split R into intervals [A,B] contained in R, |B| = k,
   invariant under rotation by `step` (step = 0: no symmetry).
   usage: gen3 n d k step out.cnf   (out.cnf.map: "var A B" for f vars) */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int n,d,k,step,M; static unsigned full;
static unsigned rotl(unsigned x,int r){ r%=n; if(!r) return x; return ((x<<r)|(x>>(n-r)))&full; }
static int pc(unsigned x){ return __builtin_popcount(x); }
static long nv=0, ncl=0; static FILE *out; static int *buf; static long bufn=0,bufcap=0;
static void lit(long x){ if(bufn==bufcap){bufcap=bufcap?2*bufcap:1<<20; buf=realloc(buf,bufcap*sizeof(int));} buf[bufn++]=(int)x; }
static void endcl(void){ for(long i=0;i<bufn;i++) fprintf(out,"%d ",buf[i]); fprintf(out,"0\n"); bufn=0; ncl++; }
static void amo(int *l,int m){
  if(m<=5){ for(int i=0;i<m;i++)for(int j=i+1;j<m;j++){lit(-l[i]);lit(-l[j]);endcl();} return; }
  long s0=nv+1; nv+=m-1;
  for(int i=0;i<m;i++){ if(i<m-1){lit(-l[i]);lit(s0+i);endcl();}
    if(i>0){lit(-l[i]);lit(-(s0+i-1));endcl(); if(i<m-1){lit(-(s0+i-1));lit(s0+i);endcl();}} }
}
static unsigned Yof(unsigned F,int q){ /* unmatched closers, two-round Lindley scan */
  long pend=0; unsigned Y=0;
  for(int rnd=0;rnd<2;rnd++) for(int i=0;i<n;i++){
    if(F>>i&1) pend+=q; else { if(pend>0) pend--; else if(rnd==1) Y|=1u<<i; } }
  return Y;
}
int main(int argc,char**argv){
  n=atoi(argv[1]); d=atoi(argv[2]); k=atoi(argv[3]); step=atoi(argv[4]); int q=k-d;
  if(n!=d+q*(d+1)){fprintf(stderr,"not tight\n");return 1;}
  full=(1u<<n)-1; unsigned N=1u<<n;
  unsigned char *L1=calloc(N,1);
  long l1=0, bad=0;
  for(unsigned F=0;F<N;F++){ if(pc(F)!=d) continue; unsigned Y=Yof(F,q); if(pc(Y)!=q){fprintf(stderr,"|Y_F| != q\n");return 1;}
    unsigned t=Y; while(1){ unsigned S=F|t; if(L1[S]) bad++; L1[S]=1; l1++; if(!t)break; t=(t-1)&Y; } }
  long miss=0; for(unsigned S=0;S<N;S++) if(pc(S)==d+1 && !L1[S]) miss++;
  fprintf(stderr,"layer1: %ld sets, overlaps %ld, uncovered (d+1)-sets %ld\n",l1,bad,miss);
  if(bad||miss) return 1;
  M = step? n/step : 1; /* rotations by multiples of step */
  unsigned *canon=malloc(sizeof(unsigned)*N); unsigned *stab=malloc(sizeof(unsigned)*N);
  for(unsigned x=0;x<N;x++){ int p=pc(x); canon[x]=x; stab[x]=1; if(p<d||p>k||L1[x]) continue;
    for(int j=1;j<M;j++){ unsigned y=rotl(x,j*step); if(y<canon[x])canon[x]=y; if(y==x) stab[x]|=1u<<j; } }
  long ng=0; unsigned *G=malloc(sizeof(unsigned)*(N/2+16));
  for(unsigned x=0;x<N;x++) if(pc(x)==k && !L1[x] && canon[x]==x) G[ng++]=x;
  int K=1<<k; long *fv=calloc((size_t)ng*K,sizeof(long)), *cv=calloc((size_t)ng*K,sizeof(long));
  char *allR=malloc(K);
  out=fopen(argv[5],"w"); fprintf(out,"p cnf %20d %20d\n",0,0);
  char mp[512]; snprintf(mp,512,"%s.map",argv[5]); FILE *mf=fopen(mp,"w");
  int pos[32];
  for(long g=0;g<ng;g++){ unsigned Bm=G[g]; int t=0; for(int i=0;i<n;i++) if(Bm>>i&1) pos[t++]=i;
    unsigned st=stab[Bm];
    for(int m=K-1;m>=0;m--){ unsigned S=0; for(int i=0;i<k;i++) if(m>>i&1) S|=1u<<pos[i];
      int ok = pc(S)>=d && !L1[S];
      for(int i=0;i<k && ok;i++) if(!(m>>i&1)) if(!allR[m|1<<i]) ok=0;
      allR[m]=ok; }
    for(int m=0;m<K;m++){ unsigned S=0; for(int i=0;i<k;i++) if(m>>i&1) S|=1u<<pos[i];
      if(pc(S)<d || L1[S]) continue;
      int okf=allR[m]; for(int j=1;j<M && okf;j++) if(st>>j&1) if(rotl(S,j*step)!=S) okf=0;
      if(okf){ fv[g*K+m]=++nv; fprintf(mf,"%ld %u %u\n",nv,S,Bm); }
      cv[g*K+m]=++nv; }
    int *l=malloc(sizeof(int)*K); int m2=0; for(int m=0;m<K;m++) if(fv[g*K+m]) l[m2++]=fv[g*K+m];
    for(int i=0;i<m2;i++) lit(l[i]); endcl(); amo(l,m2); free(l);
    for(int m=0;m<K;m++){ long c=cv[g*K+m]; if(!c) continue;
      if(fv[g*K+m]){lit(-fv[g*K+m]);lit(c);endcl();}
      lit(-c); if(fv[g*K+m]) lit(fv[g*K+m]);
      for(int i=0;i<k;i++) if(m>>i&1){ long c2=cv[g*K+(m&~(1<<i))]; if(c2) lit(c2);} endcl();
      for(int i=0;i<k;i++) if(m>>i&1){ long c2=cv[g*K+(m&~(1<<i))]; if(c2){lit(-c2);lit(c);endcl();}} }
  }
  fclose(mf);
  int *cnt=calloc(N,sizeof(int)); long *start=NULL; int *lst=NULL; int *fill=NULL;
  for(int pass=0;pass<2;pass++){
    if(pass==1){ start=malloc(sizeof(long)*(N+1)); long s=0; for(unsigned x=0;x<N;x++){start[x]=s;s+=cnt[x];} start[N]=s;
      lst=malloc(sizeof(int)*(s+1)); fill=calloc(N,sizeof(int)); }
    for(long g=0;g<ng;g++){ unsigned Bm=G[g]; int t=0; for(int i=0;i<n;i++) if(Bm>>i&1) pos[t++]=i; unsigned st=stab[Bm];
      for(int m=0;m<K;m++){ long c=cv[g*K+m]; if(!c) continue;
        unsigned S=0; for(int i=0;i<k;i++) if(m>>i&1) S|=1u<<pos[i];
        int minimal=1; for(int j=1;j<M;j++) if(st>>j&1) if(rotl(S,j*step)<S){minimal=0;break;} if(!minimal) continue;
        unsigned C=canon[S]; unsigned sc=stab[C]; int mult=pc(sc)/pc(sc&st);
        if(mult>1){ if(pass==0){lit(-c);endcl();} continue; }
        if(pass==0) cnt[C]++; else lst[start[C]+fill[C]++]=(int)c; } }
    if(pass==1){ long ncov=0,unc=0;
      for(unsigned x=0;x<N;x++){ int p=pc(x); if(p<d||p>k||L1[x]||canon[x]!=x) continue; ncov++;
        int m=cnt[x]; if(m==0){unc++; if(unc<5) fprintf(stderr,"set %u uncoverable\n",x);}
        for(int i=0;i<m;i++) lit(lst[start[x]+i]); endcl(); amo(lst+start[x],m); }
      fprintf(stderr,"n=%d d=%d k=%d step=%d Breps=%ld remainder-reps=%ld vars=%ld clauses=%ld\n",n,d,k,step,ng,ncov,nv,ncl); }
  }
  rewind(out); fprintf(out,"p cnf %20ld %20ld\n",nv,ncl); fclose(out); return 0;
}
