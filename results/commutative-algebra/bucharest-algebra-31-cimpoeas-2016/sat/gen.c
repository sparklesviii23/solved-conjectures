/* Encoding A31: is there a partition of the faces of size <= k of
   D(n,m) = { S subset of Z_n : S contains no m cyclically consecutive vertices }
   into intervals [F,G] with |G| = k exactly (Lemma T)?
   Variables per top G (a k-face): b[G,v] (v in G): v in F (the bottom);
   x[G,H] (H subset of G): H lies in [F,G]  <=>  F subset of H  <=>  no v in G\H has b[G,v].
   Chained definition: x[G,H] <-> x[G,H+w] & !b[G,w], w = highest element of G\H;  x[G,G] = true.
   Each face H with |H| <= k: exactly one top G with x[G,H] (ALO clause + sequential-counter AMO).
   Optional symmetry breaking (sym=1): the interval containing the empty set has its top among
   dihedral orbit representatives (only restricts the search; found partitions are checked without it).
   Usage: gen n m k sym out.cnf out.map     (map: for each top G: "G firstvar" ; b[G,v] = firstvar + rank of v in G)
*/
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
static int n, m, k;
static uint32_t full;
static uint32_t rot(uint32_t x, int r){ r%=n; if(!r) return x; return ((x<<r)|(x>>(n-r)))&full; }
static int isface(uint32_t x){ uint32_t a=x; for(int i=1;i<m;i++) a&=rot(x,i); return a==0; }
static uint32_t refl(uint32_t x){ uint32_t y=0; for(int i=0;i<n;i++) if(x>>i&1) y|=1u<<((n-i)%n); return y; }
static FILE *out; static long ncl=0; static long nv=0;
static void cl1(int a){ fprintf(out,"%d 0\n",a); ncl++; }
static void cl2(int a,int b){ fprintf(out,"%d %d 0\n",a,b); ncl++; }
static void cl3(int a,int b,int c){ fprintf(out,"%d %d %d 0\n",a,b,c); ncl++; }
/* pdep: spread local index bits onto the positions of G */
static uint32_t dep(uint32_t loc, uint32_t G){ uint32_t r=0; int j=0; for(int i=0;i<n;i++) if(G>>i&1){ if(loc>>j&1) r|=1u<<i; j++; } return r; }
static uint32_t ext(uint32_t H, uint32_t G){ uint32_t r=0; int j=0; for(int i=0;i<n;i++) if(G>>i&1){ if(H>>i&1) r|=1u<<j; j++; } return r; }
int main(int argc,char**argv){
  if(argc<7){fprintf(stderr,"usage\n");return 1;}
  n=atoi(argv[1]); m=atoi(argv[2]); k=atoi(argv[3]); int sym=atoi(argv[4]);
  full=(n==32)?0xffffffffu:((1u<<n)-1);
  uint32_t N=1u<<n;
  /* tops */
  int ntops=0; uint32_t *tops=malloc(sizeof(uint32_t)*2000000);
  for(uint32_t x=0;x<N;x++) if(__builtin_popcount(x)==k && isface(x)) tops[ntops++]=x;
  long L=1L<<k;
  /* variable layout per top: b (k vars), then x (2^k vars) */
  long per=k+L;
  /* count tops containing each face */
  int *cnt=calloc(N,sizeof(int));
  for(int t=0;t<ntops;t++) for(long l=0;l<L;l++) cnt[dep((uint32_t)l,tops[t])]++;
  long *off=malloc(sizeof(long)*(N+1)); off[0]=0; for(uint32_t x=0;x<N;x++) off[x+1]=off[x]+cnt[x];
  int *lst=malloc(sizeof(int)*off[N]); memset(cnt,0,sizeof(int)*N);
  long nfaces=0; for(uint32_t x=0;x<N;x++) if(__builtin_popcount(x)<=k && isface(x)) nfaces++;
  out=fopen(argv[5],"w");
  /* header placeholder: fixed width, rewritten at end */
  fprintf(out,"p cnf %20d %20d\n",0,0);
  nv=(long)ntops*per;
  for(int t=0;t<ntops;t++){
    uint32_t G=tops[t]; long base=(long)t*per+1; /* b: base..base+k-1 ; x[l]: base+k+l */
    for(long l=0;l<L;l++){
      int xv=(int)(base+k+l);
      lst[off[dep((uint32_t)l,G)]+cnt[dep((uint32_t)l,G)]++]=xv;
      if(l==L-1){ cl1(xv); continue; }
      int w=63-__builtin_clzll((unsigned long long)(~l & (L-1))); /* highest local bit not in l */
      int up=(int)(base+k+(l|(1L<<w))); int bw=(int)(base+w);
      /* xv <-> up & !bw */
      cl2(-xv,up); cl2(-xv,-bw); cl3(xv,-up,bw);
    }
  }
  /* exactly one per face */
  for(uint32_t H=0;H<N;H++){
    long a=off[H], c=off[H+1]-off[H];
    if(c==0){ if(__builtin_popcount(H)<=k && isface(H)){ fprintf(stderr,"face %u in no top\n",H); fprintf(out,"0\n"); ncl++; } continue; }
    /* ALO */
    for(long i=0;i<c;i++) fprintf(out,"%d ",lst[a+i]); fprintf(out,"0\n"); ncl++;
    if(c<=5){ for(long i=0;i<c;i++) for(long j=i+1;j<c;j++) cl2(-lst[a+i],-lst[a+j]); }
    else { long s0=nv+1; nv+=c-1;
      for(long i=0;i<c;i++){ int xi=lst[a+i];
        if(i<c-1) cl2(-xi,(int)(s0+i));
        if(i>0){ cl2(-xi,-(int)(s0+i-1)); if(i<c-1) cl2(-(int)(s0+i-1),(int)(s0+i)); } }
    }
  }
  if(sym){ /* interval containing empty set: x[G,0] for some representative G */
    for(int t=0;t<ntops;t++){ uint32_t G=tops[t], mn=G;
      for(int r=0;r<n;r++){ uint32_t a=rot(G,r), b=rot(refl(G),r); if(a<mn) mn=a; if(b<mn) mn=b; }
      if(mn==G) fprintf(out,"%ld ",(long)t*per+1+k); }
    fprintf(out,"0\n"); ncl++;
  }
  fseek(out,0,SEEK_SET); fprintf(out,"p cnf %20ld %20ld",nv,ncl); fclose(out);
  FILE*mp=fopen(argv[6],"w"); for(int t=0;t<ntops;t++) fprintf(mp,"%u %ld\n",tops[t],(long)t*per+1); fclose(mp);
  fprintf(stderr,"n=%d m=%d k=%d tops=%d faces<=k=%ld vars=%ld clauses=%ld\n",n,m,k,ntops,nfaces,nv,ncl);
  return 0;
}
