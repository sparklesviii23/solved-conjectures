/* CNF for: the sets S of [n] with d <= |S| <= k split into intervals [F,G], |G| = k, |F| >= d
   (truncated form; equivalent to sdepth(I_{n,d}) >= k by the truncation lemma).
   sym = 0: no restriction. sym = 1: only partitions invariant under the cyclic shift i -> i+1 mod n.
   sym = M >= 2: invariant under sigma = product of floor(n/M) disjoint M-cycles (blocks of M consecutive
   points, shifted by one inside each block), remaining points fixed.
   Vars: f[G,F] (G orbit rep of size k, F subset of G, |F|>=d, F fixed by Stab(G));
         c[G,H] <-> F subset of H for the chosen F of G  (recursive definition).
   Each canonical set C, d<=|C|<=k, lies in exactly one chosen interval of the orbit-expanded family.
   usage: gen n d k sym out.cnf   (writes out.cnf.map: "var F G" for f vars) */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int n,d,k,sym; static unsigned full;
static int M=1; /* group = <sigma>, sigma = product of floor(n/M) M-cycles on blocks [jM,(j+1)M), rest fixed */
static unsigned tab[64][4][256];
static unsigned rotl(unsigned x,int r){ r%=M; if(!r) return x; return tab[r][0][x&255]|tab[r][1][(x>>8)&255]|tab[r][2][(x>>16)&255]|tab[r][3][(x>>24)&255]; }
static void mktab(void){ int c=n/M; for(int r=0;r<M;r++){ int img[32]; for(int i=0;i<n;i++){ if(i<c*M){int b=i/M; img[i]=b*M+((i%M)+r)%M;} else img[i]=i; }
  for(int by=0;by<4;by++) for(int v=0;v<256;v++){ unsigned y=0; for(int t=0;t<8;t++) if(v>>t&1){int i=by*8+t; if(i<n) y|=1u<<img[i];} tab[r][by][v]=y; } } }
static int pc(unsigned x){ return __builtin_popcount(x); }
static unsigned *canon; static unsigned *stab; /* stab: bitmask of r with rot(x,r)=x */
static long nv=0; static long ncl=0; static FILE *out;
static int *buf; static long bufn=0, bufcap=0;
static void lit(long x){ if(bufn==bufcap){bufcap=bufcap?2*bufcap:1<<20; buf=realloc(buf,bufcap*sizeof(int));} buf[bufn++]=(int)x; }
static void endcl(void){ for(long i=0;i<bufn;i++) fprintf(out,"%d ",buf[i]); fprintf(out,"0\n"); bufn=0; ncl++; }
static void amo(int *l,int m){
  if(m<=5){ for(int i=0;i<m;i++)for(int j=i+1;j<m;j++){lit(-l[i]);lit(-l[j]);endcl();} return; }
  long s0=nv+1; nv+=m-1;
  for(int i=0;i<m;i++){
    if(i<m-1){lit(-l[i]);lit(s0+i);endcl();}
    if(i>0){lit(-l[i]);lit(-(s0+i-1));endcl(); if(i<m-1){lit(-(s0+i-1));lit(s0+i);endcl();}}
  }
}
int main(int argc,char**argv){
  n=atoi(argv[1]); d=atoi(argv[2]); k=atoi(argv[3]); sym=atoi(argv[4]); M = sym? sym : 1; if(sym==1) M=n; if(!sym) M=1; mktab();
  full=(n==32)?0xffffffffu:((1u<<n)-1);
  unsigned N=1u<<n;
  canon=malloc(sizeof(unsigned)*N); stab=malloc(sizeof(unsigned)*N);
  for(unsigned x=0;x<N;x++){
    int p=pc(x); if(p<d||p>k){canon[x]=x;stab[x]=1;continue;}
    unsigned best=x, st=1;
    if(sym) for(int r=1;r<M;r++){ unsigned y=rotl(x,r); if(y<best)best=y; if(y==x) st|=1u<<r; }
    canon[x]=best; stab[x]=st;
  }
  /* G reps */
  long ng=0; unsigned *G=malloc(sizeof(unsigned)*N/2+16);
  for(unsigned x=0;x<N;x++) if(pc(x)==k && canon[x]==x) G[ng++]=x;
  /* index of subsets of G by local mask (k bits) */
  int K=1<<k;
  long *fv=malloc(sizeof(long)*ng*K), *cv=malloc(sizeof(long)*ng*K);
  char tmp[64]; snprintf(tmp,64,"%s",argv[5]);
  out=fopen(argv[5],"w"); fprintf(out,"p cnf %20d %20d\n",0,0);
  char mp[512]; snprintf(mp,512,"%s.map",argv[5]); FILE *mf=fopen(mp,"w");
  int pos[32];
  for(long g=0;g<ng;g++){
    unsigned Gm=G[g]; int t=0; for(int i=0;i<n;i++) if(Gm>>i&1) pos[t++]=i;
    for(int m=0;m<K;m++){
      unsigned S=0; for(int i=0;i<k;i++) if(m>>i&1) S|=1u<<pos[i];
      fv[g*K+m]=0; cv[g*K+m]=0;
      if(pc(S)<d) continue;
      int okf=1; unsigned st=stab[Gm];
      for(int r=1;r<M;r++) if(st>>r&1) if(rotl(S,r)!=S){okf=0;break;}
      if(okf){ fv[g*K+m]=++nv; fprintf(mf,"%ld %u %u\n",nv,S,Gm); }
      cv[g*K+m]=++nv;
    }
    /* AMO and ALO on f of G (ALO is implied by cover of G, add anyway) */
    int *l=malloc(sizeof(int)*K); int m2=0;
    for(int m=0;m<K;m++) if(fv[g*K+m]) l[m2++]=fv[g*K+m];
    for(int i=0;i<m2;i++) lit(l[i]); endcl(); amo(l,m2); free(l);
    /* c[H] <-> f[H] or OR_x c[H\x] */
    for(int m=0;m<K;m++){ long c=cv[g*K+m]; if(!c) continue;
      if(fv[g*K+m]){lit(-fv[g*K+m]);lit(c);endcl();}
      lit(-c); if(fv[g*K+m]) lit(fv[g*K+m]);
      for(int i=0;i<k;i++) if(m>>i&1){ long c2=cv[g*K+(m&~(1<<i))]; if(c2) lit(c2);} endcl();
      for(int i=0;i<k;i++) if(m>>i&1){ long c2=cv[g*K+(m&~(1<<i))]; if(c2){lit(-c2);lit(c);endcl();}}
    }
  }
  fclose(mf);
  /* cover lists: count per canonical C */
  int *cnt=calloc(N,sizeof(int));
  for(int pass=0;pass<2;pass++){
    static long *start; static int *lst; static int *fill;
    if(pass==1){ start=malloc(sizeof(long)*(N+1)); long s=0; for(unsigned x=0;x<N;x++){start[x]=s;s+=cnt[x];} start[N]=s;
                 lst=malloc(sizeof(int)*(s+1)); fill=calloc(N,sizeof(int)); }
    for(long g=0;g<ng;g++){
      unsigned Gm=G[g]; int t=0; for(int i=0;i<n;i++) if(Gm>>i&1) pos[t++]=i;
      unsigned st=stab[Gm];
      for(int m=0;m<K;m++){ long c=cv[g*K+m]; if(!c) continue;
        unsigned S=0; for(int i=0;i<k;i++) if(m>>i&1) S|=1u<<pos[i];
        /* keep only S minimal in its Stab(G)-orbit */
        int minimal=1; for(int r=1;r<M;r++) if(st>>r&1) if(rotl(S,r)<S){minimal=0;break;}
        if(!minimal) continue;
        unsigned C=canon[S]; unsigned sc=stab[C];
        int mult=pc(sc)/pc(sc&st);
        if(mult>1){ if(pass==0){lit(-c);endcl();} continue; }
        if(pass==0) cnt[C]++; else lst[start[C]+fill[C]++]=(int)c;
      }
    }
    if(pass==1){
      long ncov=0;
      for(unsigned x=0;x<N;x++){ int p=pc(x); if(p<d||p>k||canon[x]!=x) continue; ncov++;
        int m=cnt[x]; if(m==0){fprintf(stderr,"set %u uncoverable\n",x);} 
        for(int i=0;i<m;i++) lit(lst[start[x]+i]); endcl(); amo(lst+start[x],m); }
      fprintf(stderr,"n=%d d=%d k=%d sym=%d Greps=%ld covsets=%ld vars=%ld clauses=%ld\n",n,d,k,sym,ng,ncov,nv,ncl);
    }
  }
  rewind(out); fprintf(out,"p cnf %20ld %20ld\n",nv,ncl); fclose(out);
  return 0;
}
