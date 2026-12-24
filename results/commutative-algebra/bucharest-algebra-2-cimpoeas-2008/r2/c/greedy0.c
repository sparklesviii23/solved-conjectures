// greedy bracket-restricted construction of an HS(d,j) partition.
// usage: greedy w j seed outfile   (d=w+1, r=(j+1)w+1). Writes lines "F G" (hex) for intervals with |F|<d.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned long long u64;
int r,w,j,d; u64 MASK;
u64 *H; size_t HS; size_t hcount=0;
static inline size_t hh(u64 x){ x^=x>>33; x*=0xff51afd7ed558ccdULL; x^=x>>33; x*=0xc4ceb9fe1a85ec53ULL; x^=x>>33; return x&(HS-1); }
static inline int has(u64 x){ size_t i=hh(x); while(H[i]){ if(H[i]==x+1) return 1; i=(i+1)&(HS-1);} return 0; }
static inline void ins(u64 x){ size_t i=hh(x); while(H[i]){ if(H[i]==x+1) return; i=(i+1)&(HS-1);} H[i]=x+1; hcount++; }
u64 *L[70]; size_t nL[70], cL[70];
void push(int s,u64 m){ if(nL[s]==cL[s]){ cL[s]=cL[s]?2*cL[s]:1024; L[s]=realloc(L[s],cL[s]*8);} L[s][nL[s]++]=m; }
// enumerate subsets with all cyclic gaps <= w and size <= w (sizes j+2..w)
void dfs(int p0,int last,int cnt,u64 m){
  if(r-last+p0<=w && cnt>=j+2) push(cnt,m);
  if(cnt==w) return;
  for(int g=1;g<=w;g++){ int p=last+g; if(p>=r) break; dfs(p0,p,cnt+1,m|(1ULL<<p)); }
}
// generalized bracket: elements = openers of multiplicity j, nonelements = closers. returns unmatched closers mask.
u64 unmatched(u64 F){
  int stack=0; u64 cl=0; // count-based since all openers identical for matching purposes? need positions: matching closer to nearest open slot; only need which closers matched.
  // closers matched iff an open slot exists; slots are fungible. two passes.
  for(int t=0;t<2*r;t++){ int i=t%r;
    if(F>>i&1){ if(t<r) stack+=j; }
    else { if(stack>0 && !(cl>>i&1)){ stack--; cl|=1ULL<<i; } }
  }
  return MASK&~F&~cl;
}
u64 rng=88172645463325252ULL; static inline u64 xr(){ rng^=rng<<13; rng^=rng>>7; rng^=rng<<17; return rng; }
int main(int argc,char**argv){
  w=atoi(argv[1]); j=atoi(argv[2]); rng+=atoll(argv[3]); d=w+1; r=(j+1)*w+1; MASK=(r==64)?~0ULL:((1ULL<<r)-1);
  for(int p0=0;p0<w;p0++) dfs(p0,p0,1,1ULL<<p0);
  size_t tot=0; for(int s=j+2;s<=w;s++) tot+=nL[s];
  HS=1; while(HS<3*tot) HS<<=1; H=calloc(HS,8);
  fprintf(stderr,"r=%d d=%d small sets=%zu hash=%zu MB\n",r,d,tot,HS*8>>20);
  FILE *out=fopen(argv[4],"w");
  long nint=0, fallback=0;
  int pos[64];
  for(int s=j+2;s<=w;s++){
    // shuffle level
    if(rng!=88172645463325252ULL) for(size_t i=nL[s]-1;i>0;i--){ size_t k=xr()%(i+1); u64 t=L[s][i]; L[s][i]=L[s][k]; L[s][k]=t; }
    int e=d-s;
    for(size_t i=0;i<nL[s];i++){ u64 F=L[s][i]; if(has(F)) continue;
      u64 U=unmatched(F); int q=0; for(int p=0;p<r;p++) if(U>>p&1) pos[q++]=p;
      int found=0; u64 best=0;
      // enumerate e-subsets of U positions, random start offset
      int c[64]; for(int k=0;k<e;k++) c[k]=k;
      if(e<=q) while(1){
        u64 V=0; for(int k=0;k<e;k++) V|=1ULL<<pos[c[k]];
        // test all F|V' for V' subset V
        int ok=1; u64 sub=V; while(1){ if(has(F|sub)){ok=0;break;} if(!sub) break; sub=(sub-1)&V; }
        if(ok){ found=1; best=V; break; }
        int k=e-1; while(k>=0 && c[k]==q-e+k) k--; if(k<0) break; c[k]++; for(int t=k+1;t<e;t++) c[t]=c[t-1]+1;
      }
      if(!found){ // unrestricted fallback
        u64 C=MASK&~F; q=0; for(int p=0;p<r;p++) if(C>>p&1) pos[q++]=p;
        for(int k=0;k<e;k++) c[k]=k;
        while(1){ u64 V=0; for(int k=0;k<e;k++) V|=1ULL<<pos[c[k]];
          int ok=1; u64 sub=V; while(1){ if(has(F|sub)){ok=0;break;} if(!sub) break; sub=(sub-1)&V; }
          if(ok){ found=1; best=V; break; }
          int k=e-1; while(k>=0 && c[k]==q-e+k) k--; if(k<0) break; c[k]++; for(int t=k+1;t<e;t++) c[t]=c[t-1]+1; }
        if(found) fallback++;
      }
      if(!found){ printf("FAIL r=%d d=%d at level %d after %ld intervals\n",r,d,s,nint); return 1; }
      u64 sub=best; while(1){ ins(F|sub); if(!sub) break; sub=(sub-1)&best; }
      fprintf(out,"%llx %llx\n",F,F|best); nint++;
      if(hcount*2>HS){ size_t old=HS; u64 *Ho=H; HS*=2; H=calloc(HS,8); hcount=0; for(size_t t=0;t<old;t++) if(Ho[t]) ins(Ho[t]-1); free(Ho); }
    }
  }
  fclose(out);
  printf("DONE r=%d d=%d j=%d intervals=%ld fallback=%ld\n",r,d,j,nint,fallback);
  return 0;
}
