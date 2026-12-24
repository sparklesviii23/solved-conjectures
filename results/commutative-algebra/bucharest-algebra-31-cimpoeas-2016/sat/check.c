/* Checker 1: check n m K file [path]  (with a 5th argument: the path 1-2-...-n instead of the cycle). File lines "F G" (bitmasks, bit i = vertex i+1) after an optional "#" header.
   VALID iff: each G is a face of D(n,m) (no m cyclically consecutive) with |G| >= K, F subset G,
   intervals pairwise disjoint, and every face not covered has size >= K (it is then its own singleton interval). */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
int n,m; uint32_t full;
uint32_t rot(uint32_t x,int r){ r%=n; if(!r) return x; return ((x<<r)|(x>>(n-r)))&full; }
int pathmode=0;
int isface(uint32_t x){ uint32_t a=x; for(int i=1;i<m;i++) a&= pathmode? (x>>i) : rot(x,i); return a==0; }
int main(int c,char**v){ n=atoi(v[1]); m=atoi(v[2]); int K=atoi(v[3]); full=(1u<<n)-1; pathmode=(c>5);
  unsigned char *mark=calloc(1u<<n,1); FILE*f=fopen(v[4],"r"); char line[256]; long ni=0; int bad=0;
  while(fgets(line,256,f)){ if(line[0]=='#') continue; unsigned F,G; if(sscanf(line,"%u %u",&F,&G)!=2) continue; ni++;
    if((F&~G)||!isface(G)||__builtin_popcount(G)<K||G>full){ bad=1; printf("bad interval %u %u\n",F,G); break; }
    uint32_t D=G&~F, s=D; while(1){ uint32_t H=F|s; if(mark[H]){ bad=1; printf("overlap at %u\n",H); break;} mark[H]=1; if(!s) break; s=(s-1)&D; }
    if(bad) break; }
  long nf=0, sing=0;
  if(!bad) for(uint32_t x=0;x<=full;x++){ if(isface(x)){ nf++; if(!mark[x]){ if(__builtin_popcount(x)<K){ bad=1; printf("uncovered %u\n",x); break;} sing++; } } else if(mark[x]){ bad=1; printf("nonface %u\n",x); break; } }
  printf("%s n=%d m=%d K=%d intervals=%ld faces=%ld singletons_added=%ld\n",bad?"INVALID":"VALID",n,m,K,ni,nf,sing); return bad; }
