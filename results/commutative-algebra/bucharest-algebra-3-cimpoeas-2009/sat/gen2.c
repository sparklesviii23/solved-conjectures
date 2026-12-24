/* CNF for: the sets S of [n] with d <= |S| <= k split into intervals [F,G], |G| = k, |F| >= d (truncated form),
   restricted to partitions invariant under a permutation group Gamma given by generators.
   usage: gen2 n d k groupfile out.cnf      groupfile: one generator per line, n images (0-based); empty file = trivial group
   writes out.cnf.map: "var F G" (bitmasks) for the f vars of orbit representatives.
   Encoding: f[G,F] one-hot per representative top G (F fixed by Stab(G)); c[G,H] <-> f[G,H] or OR_x c[G,H\x];
   for every orbit representative C: exactly one admissible (G,H) with H in the orbit of C, H counted once per
   Stab(G)-orbit; (G,H) inadmissible (c forced false) if the Stab(C)-images of the member gG (g H = C) are not all equal. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int n,d,k; static int ord=0; static unsigned (*tab)[4][256];
static int perms[4096][32];
static unsigned ap(int g,unsigned x){ return tab[g][0][x&255]|tab[g][1][(x>>8)&255]|tab[g][2][(x>>16)&255]|tab[g][3][(x>>24)&255]; }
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
static int addperm(int *p){ for(int g=0;g<ord;g++) if(!memcmp(perms[g],p,sizeof(int)*n)) return 0;
  if(ord>=4096){fprintf(stderr,"group too large\n");exit(1);} memcpy(perms[ord++],p,sizeof(int)*n); return 1; }
int main(int argc,char**argv){
  n=atoi(argv[1]); d=atoi(argv[2]); k=atoi(argv[3]);
  int gens[64][32], ng0=0; FILE *gf=fopen(argv[4],"r");
  while(ng0<64){ int ok=1; for(int i=0;i<n;i++) if(fscanf(gf,"%d",&gens[ng0][i])!=1){ok=0;break;} if(!ok)break; ng0++; }
  fclose(gf);
  int id[32]; for(int i=0;i<n;i++) id[i]=i; addperm(id);
  for(int a=0;a<ord;a++) for(int b=0;b<ng0;b++){ int p[32]; for(int i=0;i<n;i++) p[i]=gens[b][perms[a][i]]; addperm(p); }
  tab=malloc(sizeof(*tab)*ord);
  for(int g=0;g<ord;g++) for(int by=0;by<4;by++) for(int v=0;v<256;v++){ unsigned y=0;
      for(int t=0;t<8;t++) if(v>>t&1){int i=by*8+t; if(i<n) y|=1u<<perms[g][i];} tab[g][by][v]=y; }
  unsigned N=1u<<n;
  unsigned *canon=malloc(sizeof(unsigned)*N); unsigned short *toc=malloc(sizeof(unsigned short)*N);
  for(unsigned x=0;x<N;x++){ int p=pc(x); canon[x]=x; toc[x]=0; if(p<d||p>k) continue;
    for(int g=1;g<ord;g++){ unsigned y=ap(g,x); if(y<canon[x]){canon[x]=y;toc[x]=g;} } }
  long ngr=0; unsigned *G=malloc(sizeof(unsigned)*(N/2+16));
  for(unsigned x=0;x<N;x++) if(pc(x)==k && canon[x]==x) G[ngr++]=x;
  int K=1<<k; long *fv=calloc((size_t)ngr*K,sizeof(long)), *cv=calloc((size_t)ngr*K,sizeof(long));
  out=fopen(argv[5],"w"); fprintf(out,"p cnf %20d %20d\n",0,0);
  char mp[512]; snprintf(mp,512,"%s.map",argv[5]); FILE *mf=fopen(mp,"w");
  int pos[32]; int *stG=malloc(sizeof(int)*ord); int nst;
  for(long g=0;g<ngr;g++){ unsigned Gm=G[g]; int t=0; for(int i=0;i<n;i++) if(Gm>>i&1) pos[t++]=i;
    nst=0; for(int e=1;e<ord;e++) if(ap(e,Gm)==Gm) stG[nst++]=e;
    for(int m=0;m<K;m++){ unsigned S=0; for(int i=0;i<k;i++) if(m>>i&1) S|=1u<<pos[i];
      if(pc(S)<d) continue; int okf=1; for(int j=0;j<nst;j++) if(ap(stG[j],S)!=S){okf=0;break;}
      if(okf){ fv[g*K+m]=++nv; fprintf(mf,"%ld %u %u\n",nv,S,Gm); } cv[g*K+m]=++nv; }
    int *l=malloc(sizeof(int)*K); int m2=0; for(int m=0;m<K;m++) if(fv[g*K+m]) l[m2++]=fv[g*K+m];
    for(int i=0;i<m2;i++) lit(l[i]); endcl(); amo(l,m2); free(l);
    for(int m=0;m<K;m++){ long c=cv[g*K+m]; if(!c) continue;
      if(fv[g*K+m]){lit(-fv[g*K+m]);lit(c);endcl();}
      lit(-c); if(fv[g*K+m]) lit(fv[g*K+m]);
      for(int i=0;i<k;i++) if(m>>i&1){ long c2=cv[g*K+(m&~(1<<i))]; if(c2) lit(c2);} endcl();
      for(int i=0;i<k;i++) if(m>>i&1){ long c2=cv[g*K+(m&~(1<<i))]; if(c2){lit(-c2);lit(c);endcl();}} }
  }
  fclose(mf);
  int *cnt=calloc(N,sizeof(int)); long *start=NULL; int *lst=NULL; int *fill=NULL; int *stC=malloc(sizeof(int)*ord);
  for(int pass=0;pass<2;pass++){
    if(pass==1){ start=malloc(sizeof(long)*(N+1)); long s=0; for(unsigned x=0;x<N;x++){start[x]=s;s+=cnt[x];} start[N]=s;
      lst=malloc(sizeof(int)*(s+1)); fill=calloc(N,sizeof(int)); }
    for(long g=0;g<ngr;g++){ unsigned Gm=G[g]; int t=0; for(int i=0;i<n;i++) if(Gm>>i&1) pos[t++]=i;
      nst=0; for(int e=1;e<ord;e++) if(ap(e,Gm)==Gm) stG[nst++]=e;
      for(int m=0;m<K;m++){ long c=cv[g*K+m]; if(!c) continue;
        unsigned S=0; for(int i=0;i<k;i++) if(m>>i&1) S|=1u<<pos[i];
        int minimal=1; for(int j=0;j<nst;j++) if(ap(stG[j],S)<S){minimal=0;break;} if(!minimal) continue;
        unsigned C=canon[S]; int r0=toc[S]; unsigned member=ap(r0,Gm); int bad=0;
        for(int e=1;e<ord && !bad;e++) if(ap(e,C)==C && ap(e,member)!=member) bad=1;
        if(bad){ if(pass==0){lit(-c);endcl();} continue; }
        if(pass==0) cnt[C]++; else lst[start[C]+fill[C]++]=(int)c; } }
    if(pass==1){ long ncov=0, unc=0;
      for(unsigned x=0;x<N;x++){ int p=pc(x); if(p<d||p>k||canon[x]!=x) continue; ncov++;
        int m=cnt[x]; if(m==0){unc++; if(unc<5) fprintf(stderr,"set %u uncoverable\n",x);}
        for(int i=0;i<m;i++) lit(lst[start[x]+i]); endcl(); amo(lst+start[x],m); }
      fprintf(stderr,"n=%d d=%d k=%d |group|=%d Greps=%ld covsets=%ld vars=%ld clauses=%ld\n",n,d,k,ord,ngr,ncov,nv,ncl); }
  }
  rewind(out); fprintf(out,"p cnf %20ld %20ld\n",nv,ncl); fclose(out); return 0;
}
