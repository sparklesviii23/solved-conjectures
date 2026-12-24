// hschk r d cert : independent check of an HS certificate (lines "F G", hexadecimal bitmasks, bit p = position p).
// The listed intervals [F,G] (bitmasks) with the true SAT variables must be pairwise disjoint, have F hitting
// every cyclic window of d-1 consecutive positions of Z_r, |G| = d, and cover every hitting set of size < d.
// Coverage is checked by enumerating all subsets of size < d in lexicographic combination order (no pruning)
// and looking each hitting one up in a hash set of covered sets.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned long long u64;
int r,d,w,step=0; u64 MASK;
static inline u64 rot(u64 x,int t){ t%=r; if(!t) return x; return ((x<<t)|(x>>(r-t)))&MASK; }
int hits(u64 s){ for(int t=0;t<r;t++){ int ok=0; for(int q=0;q<w;q++){ int p=(t+q)%r; if(s>>p&1){ok=1;break;} } if(!ok) return 0;} return 1; }
u64 *H; size_t HS;
static inline size_t hh(u64 x){ x^=x>>33; x*=0xff51afd7ed558ccdULL; x^=x>>33; return x&(HS-1); }
int ins(u64 x){ size_t i=hh(x); while(H[i]){ if(H[i]==x+1) return 0; i=(i+1)&(HS-1);} H[i]=x+1; return 1; }
int has(u64 x){ size_t i=hh(x); while(H[i]){ if(H[i]==x+1) return 1; i=(i+1)&(HS-1);} return 0; }
int main(int argc,char**argv){ r=atoi(argv[1]); d=atoi(argv[2]); w=d-1; if(argc>4) step=atoi(argv[4]); MASK=(1ULL<<r)-1;
  FILE *fm=fopen(argv[3],"r"); size_t cap=1<<20,nm=0; u64 *F=malloc(cap*8),*G=malloc(cap*8);
  while(fscanf(fm,"%llx %llx",&F[nm],&G[nm])==2){ nm++; if(nm==cap){cap*=2;F=realloc(F,cap*8);G=realloc(G,cap*8);} } fclose(fm);
  if(step){ size_t n0=nm; for(size_t i=0;i<n0;i++){ for(int a=step;a%r!=0;a+=step){ u64 F2=rot(F[i],a),G2=rot(G[i],a);
        if(F2==F[i]&&G2==G[i]) break; if(nm==cap){cap*=2;F=realloc(F,cap*8);G=realloc(G,cap*8);} F[nm]=F2; G[nm]=G2; nm++; } } }
  char *tv=malloc(nm+2); memset(tv,1,nm+2);
  HS=1; while(HS<4*nm*64) HS<<=1; if(HS>(1ULL<<31)) HS=1ULL<<31; H=calloc(HS,8);
  long ni=0, cov=0;
  for(size_t i=0;i<nm;i++) if(tv[i+1]){ ni++;
    if(F[i]&~G[i]){puts("INVALID order");return 1;} if(__builtin_popcountll(G[i])!=d){puts("INVALID top size");return 1;}
    if(!hits(F[i])){puts("INVALID bottom not hitting");return 1;}
    u64 X=G[i]&~F[i], s=X; while(1){ if(!ins(F[i]|s)){puts("INVALID overlap");return 1;} cov++; if(!s) break; s=(s-1)&X; } }
  long need=0; int c[64];
  for(int m=1;m<d;m++){ for(int q=0;q<m;q++) c[q]=q;
    while(1){ u64 s=0; for(int q=0;q<m;q++) s|=1ULL<<c[q];
      if(hits(s)){ need++; if(!has(s)){ printf("INVALID uncovered %llx\n",s); return 1; } }
      int q=m-1; while(q>=0 && c[q]==r-m+q) q--; if(q<0) break; c[q]++; for(int t=q+1;t<m;t++) c[t]=c[t-1]+1; } }
  printf("VALID HS r=%d d=%d: %ld intervals, %ld sets covered, all %ld hitting sets of size < d covered\n",r,d,ni,cov,need);
  return 0; }
