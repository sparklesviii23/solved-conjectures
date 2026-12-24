// explicit construction of Theorem (two-level case j = w-3): prints intervals "F G" (hex).
// For F of size w-1: u = least element of U(F), X = F+u, G = X + u(X). For unused X of size w: [X, X+u(X)].
#include <stdio.h>
#include <stdlib.h>
typedef unsigned long long u64;
int r,w,j,d; u64 MASK; u64 *H; size_t HS;
static inline size_t hh(u64 x){ x^=x>>33; x*=0xff51afd7ed558ccdULL; x^=x>>33; return x&(HS-1); }
static inline int has(u64 x){ size_t i=hh(x); while(H[i]){ if(H[i]==x+1) return 1; i=(i+1)&(HS-1);} return 0; }
static inline void ins(u64 x){ size_t i=hh(x); while(H[i]){ if(H[i]==x+1) return; i=(i+1)&(HS-1);} H[i]=x+1; }
u64 unmatched(u64 F){ int st=0; u64 cl=0; for(int t=0;t<2*r;t++){ int i=t%r; if(F>>i&1){ if(t<r) st+=j; } else if(st>0 && !(cl>>i&1)){ st--; cl|=1ULL<<i; } } return MASK&~F&~cl; }
int S, pass;
void visit(u64 m){
  if(S==w-1){ u64 U=unmatched(m); u64 u=U&(~U+1); u64 X=m|u; u64 ux=unmatched(X); if(__builtin_popcountll(ux)!=1){fprintf(stderr,"bad\n");exit(1);}
    ins(X); ins(m|ux); printf("%llx %llx\n",m,X|ux); }
  else { if(!has(m)){ printf("%llx %llx\n",m,m|unmatched(m)); } } }
void dfs(int p0,int last,int cnt,u64 m){ if(cnt==S){ if(r-last+p0<=w) visit(m); return; } for(int g=1;g<=w;g++){ int p=last+g; if(p>=r) break; dfs(p0,p,cnt+1,m|(1ULL<<p)); } }
int main(int argc,char**argv){ w=atoi(argv[1]); j=w-3; d=w+1; r=(j+1)*w+1; MASK=(r==64)?~0ULL:((1ULL<<r)-1);
  HS=1ULL<<(argc>2?atoi(argv[2]):24); H=calloc(HS,8);
  for(S=w-1;S<=w;S++) for(int p0=0;p0<w;p0++) dfs(p0,p0,1,1ULL<<p0);
  return 0; }
