// explore rules for HS(d,1): r=2w+1, S = subsets with all cyclic gaps <= w.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef uint64_t u64;
static int r,w,d,RULE,SMIN=3,FULL=0;
static unsigned char *cov;
static int inS(u64 m){ // all gaps <= w
  if(!m) return 0;
  // check no run of w consecutive non-members cyclically
  u64 full=(1ULL<<r)-1; u64 c=(~m)&full;
  // run detection: c & rot(c,1)&... w times
  u64 x=c;
  for(int i=1;i<w;i++){ u64 rc=((c>>i)|(c<<(r-i)))&full; x&=rc; }
  return x==0;
}
// U(A): unmatched closers, weight +1 on A, -1 off A; returns mask
static u64 Uset(u64 A){
  // walk; p in U iff every cyclic interval ending at p has negative weight
  // compute via record lows over two periods
  int W[200]; W[0]=0;
  for(int t=0;t<2*r;t++) W[t+1]=W[t]+(((A>>(t%r))&1)?1:-1);
  u64 U=0;
  // p in U iff W(p+1) < W(t) for t in [p+1-r, p]  -> use p in [r,2r)
  for(int p=r;p<2*r;p++){ int ok=1; for(int t=p+1-r;t<=p;t++) if(W[p+1]>=W[t]){ok=0;break;} if(ok) U|=1ULL<<(p-r);}
  return U;
}
static u64 chooseT(u64 F,u64 U,int need){
  int u[64],m=0; for(int i=0;i<r;i++) if((U>>i)&1) u[m++]=i;
  // m = 2*need-1
  u64 T=0; int k=0;
  switch(RULE){
   case 0: for(int i=0;i<m;i+=2) T|=1ULL<<u[i]; return T;          // even positions linear
   case 1: for(int i=m-1;i>=0;i-=2) T|=1ULL<<u[i]; return T;      // same (m odd) 
   case 2: for(int i=m-need;i<m;i++) T|=1ULL<<u[i]; return T;     // largest
   case 3: for(int i=0;i<need;i++) T|=1ULL<<u[i]; return T;       // smallest
   case 4: T|=1ULL<<u[0]; for(int i=1;i<m;i+=2) T|=1ULL<<u[i]; return T; // u0 + odd
   case 5: T|=1ULL<<u[m-1]; for(int i=1;i<m;i+=2) T|=1ULL<<u[i]; return T; // last + odd
  }
  return T;
}
int main(int argc,char**argv){
  d=atoi(argv[1]); RULE=atoi(argv[2]); if(argc>3){FULL=1;SMIN=1;} w=d-1; r=2*w+1;
  cov=calloc(1ULL<<r,1);
  long conflicts=0,bott=0,uncov=0; long firstbad=-1;
  for(int s=SMIN;s<=w;s++){
    // gosper over masks of popcount s
    u64 v=(1ULL<<s)-1, lim=1ULL<<r;
    while(v<lim){
      if(!cov[v] && (FULL||inS(v))){
        u64 U=Uset(v); int need=w+1-s;
        if(__builtin_popcountll(U)!=2*need-1){printf("Ucount err\n");return 1;}
        u64 T=chooseT(v,U,need); bott++;
        // enumerate subsets of T
        u64 sub=0; do{ u64 Y=v|sub; if(cov[Y]){ if(conflicts<5) printf("conflict lvl %d F=%llx T=%llx Y=%llx\n",s,(unsigned long long)v,(unsigned long long)T,(unsigned long long)Y); conflicts++;} cov[Y]=1; sub=(sub-T)&T; }while(sub);
      }
      u64 t=v|(v-1); v=(t+1)|(((~t&-~t)-1)>>(__builtin_ctzll(v)+1));
    }
  }
  printf("d=%d rule=%d bottoms=%ld conflicts=%ld\n",d,RULE,bott,conflicts);
  return 0;
}
