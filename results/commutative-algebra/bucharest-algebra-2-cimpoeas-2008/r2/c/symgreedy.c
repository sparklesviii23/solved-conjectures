// rotation-symmetric greedy (r prime): orbit reps processed level by level, first-fit bracket candidate
// usage: symgreedy w j seed  -> prints orbit-rep intervals "F G" to stdout
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned long long u64;
int r,w,j,d; u64 MASK;
static inline u64 rot(u64 x,int t){ t%=r; if(!t) return x; return ((x<<t)|(x>>(r-t)))&MASK; }
static inline u64 canon(u64 x){ u64 b=x; for(int t=1;t<r;t++){ u64 y=rot(x,t); if(y<b) b=y;} return b; }
u64 *H; size_t HS;
static inline size_t hh(u64 x){ x^=x>>33; x*=0xff51afd7ed558ccdULL; x^=x>>33; return x&(HS-1); }
static inline int has(u64 x){ size_t i=hh(x); while(H[i]){ if(H[i]==x+1) return 1; i=(i+1)&(HS-1);} return 0; }
static inline void ins(u64 x){ size_t i=hh(x); while(H[i]){ if(H[i]==x+1) return; i=(i+1)&(HS-1);} H[i]=x+1; }
u64 unmatched(u64 F){ int st=0; u64 cl=0; for(int t=0;t<2*r;t++){ int i=t%r; if(F>>i&1){ if(t<r) st+=j; } else if(st>0 && !(cl>>i&1)){ st--; cl|=1ULL<<i; } } return MASK&~F&~cl; }
u64 *L[70]; size_t nL[70],cL[70];
void dfs(int p0,int last,int cnt,u64 m){ if(r-last+p0<=w && cnt>=j+2){ if(canon(m)==m){ if(nL[cnt]==cL[cnt]){cL[cnt]=cL[cnt]?2*cL[cnt]:1024; L[cnt]=realloc(L[cnt],cL[cnt]*8);} L[cnt][nL[cnt]++]=m; } }
  if(cnt==w) return; for(int g=1;g<=w;g++){ int p=last+g; if(p>=r) break; dfs(p0,p,cnt+1,m|(1ULL<<p)); } }
u64 rng=88172645463325252ULL; static inline u64 xr(){ rng^=rng<<13; rng^=rng>>7; rng^=rng<<17; return rng; }
int main(int argc,char**argv){ w=atoi(argv[1]); j=atoi(argv[2]); int seed=atoi(argv[3]); rng+=seed; d=w+1; r=(j+1)*w+1; MASK=(1ULL<<r)-1;
  for(int p0=0;p0<w;p0++) dfs(p0,p0,1,1ULL<<p0);
  size_t tot=0; for(int s=j+2;s<=w;s++) tot+=nL[s]; HS=1; while(HS<4*tot*r) HS<<=1; H=calloc(HS,8);
  int pos[64],c[64]; long nint=0;
  for(int s=j+2;s<=w;s++){ int e=d-s;
    if(seed) for(size_t i=nL[s]-1;i>0;i--){ size_t k=xr()%(i+1); u64 t=L[s][i]; L[s][i]=L[s][k]; L[s][k]=t; }
    for(size_t i=0;i<nL[s];i++){ u64 F=L[s][i]; if(has(F)) continue;
      u64 U=unmatched(F); int q=0; for(int p=0;p<r;p++) if(U>>p&1) pos[q++]=p;
      // candidate order: random rotation of lexicographic order if seed
      long ncand=0; for(int k=0;k<e;k++) c[k]=k; int found=0; u64 V=0;
      while(1){ V=0; for(int k=0;k<e;k++) V|=1ULL<<pos[c[k]];
        int ok=1; u64 sub=V; static u64 seen[1<<14]; int ns=0;
        while(ok){ u64 Z=F|sub; for(int t=0;t<r&&ok;t++){ u64 Zt=rot(Z,t); if(has(Zt)) ok=0; } if(!sub) break; sub=(sub-1)&V; }
        // also orbit members must be distinct: members of one rotation of interval vs another rotation
        if(ok){ // check distinctness by inserting into a temp list
          ns=0; sub=V; while(ok){ u64 Z=F|sub; for(int t=0;t<r;t++){ u64 Zt=rot(Z,t); for(int a=0;a<ns;a++) if(seen[a]==Zt){ok=0;break;} if(!ok) break; seen[ns++]=Zt; } if(!sub) break; sub=(sub-1)&V; } }
        if(ok){ found=1; break; }
        ncand++; int k=e-1; while(k>=0 && c[k]==q-e+k) k--; if(k<0) break; c[k]++; for(int t=k+1;t<e;t++) c[t]=c[t-1]+1; }
      if(!found){ fprintf(stderr,"FAIL level %d after %ld orbit intervals\n",s,nint); return 1; }
      u64 sub=V; while(1){ u64 Z=F|sub; for(int t=0;t<r;t++) ins(rot(Z,t)); if(!sub) break; sub=(sub-1)&V; }
      printf("%llx %llx\n",F,F|V); nint++; } }
  fprintf(stderr,"DONE r=%d d=%d j=%d orbit intervals=%ld\n",r,d,j,nint); return 0; }
