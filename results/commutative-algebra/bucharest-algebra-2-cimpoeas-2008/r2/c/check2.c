// check2 r d [rot] < intervals : independent checker for HS(d,j) certificates (lines "F G" hex).
// step>0: lines are orbit representatives under rotation by multiples of step; each line is expanded to its orbit
// (the expansion stops when a rotation returns the line itself, so a line with a smaller orbit is not repeated).
// Checks: F subset G, |G| = d, F has all cyclic gaps <= d-1 (hence every member is a hitting set),
// members of all intervals pairwise distinct (hash set), and for every size s<d the number of members of size s
// equals N(s) = (r/s) * #{compositions of r into s parts in [1,d-1]} (the number of hitting sets of size s).
// Distinct hitting sets of size s, as many as there are, means every hitting set of size s is covered.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned long long u64; typedef unsigned __int128 u128;
int r,d,w; u64 MASK;
u64 *T; size_t TS, tn=0;
static inline size_t hf(u64 x){ x+=0x9e3779b97f4a7c15ULL; x=(x^(x>>30))*0xbf58476d1ce4e5b9ULL; x=(x^(x>>27))*0x94d049bb133111ebULL; x^=x>>31; return x&(TS-1); }
// optional bitmap for members of size < d: index = base[s] + sum over set bits (k-th smallest position p, k=1..s) of binom(p,k)
unsigned char *B=NULL; u64 base[70]; u64 bn[70][70];
int addh(u64 x);
int add(u64 x){ int s=__builtin_popcountll(x); if(B && s<d){ u64 idx=base[s]; int k=0; for(int p=0;p<r;p++) if(x>>p&1){ k++; idx+=bn[p][k]; }
    if(B[idx>>3]&(1<<(idx&7))) return 0; B[idx>>3]|=1<<(idx&7); return 1; } return addh(x); }
int addh(u64 x){ size_t i=hf(x); while(T[i]){ if(T[i]==x+1) return 0; i=(i+1)&(TS-1);} T[i]=x+1; tn++; return 1; }
int gaps_ok(u64 F){ int p[64],n=0; for(int i=0;i<r;i++) if(F>>i&1) p[n++]=i; if(!n) return 0;
  for(int i=0;i+1<n;i++) if(p[i+1]-p[i]>w) return 0; return (p[0]+r-p[n-1])<=w; }
static inline u64 rotl(u64 x,int t){ if(!t) return x; return ((x<<t)|(x>>(r-t)))&MASK; }
long cnt[70]; long nint=0;
int doint(u64 F,u64 G){
  if(F&~G){ puts("INVALID F not subset of G"); exit(1);} if(__builtin_popcountll(G)!=d){ puts("INVALID |G|!=d"); exit(1);}
  if(!gaps_ok(F)){ puts("INVALID F not hitting"); exit(1);}
  u64 X=G&~F, s=X; while(1){ u64 Z=F|s; if(!add(Z)){ printf("INVALID overlap at %llx\n",Z); exit(1);} cnt[__builtin_popcountll(Z)]++; if(!s) break; s=(s-1)&X; }
  nint++; if(tn*10>TS*7){ puts("INCONCLUSIVE hash full (raise size)"); exit(1);} return 0; }
int main(int argc,char**argv){ r=atoi(argv[1]); d=atoi(argv[2]); w=d-1; int step=argc>3?atoi(argv[3]):0; MASK=(r==64)?~0ULL:((1ULL<<r)-1);
  int lg=argc>4?atoi(argv[4]):26; TS=1ULL<<lg; T=calloc(TS,8); if(!T){puts("alloc fail");return 1;}
  int usebm=argc>5?atoi(argv[5]):0;
  if(usebm){ for(int n=0;n<70;n++) for(int k=0;k<70;k++) bn[n][k]=(k==0)?1:(n==0?0:bn[n-1][k-1]+bn[n-1][k]);
    u64 acc=0; for(int s=0;s<d;s++){ base[s]=acc; acc+=bn[r][s]; } B=calloc(acc/8+1,1); if(!B){puts("alloc fail");return 1;}
    fprintf(stderr,"bitmap %llu MB\n",(unsigned long long)(acc/8>>20)); }
  u64 F,G; while(scanf("%llx %llx",&F,&G)==2){ doint(F,G); if(step){ for(int t=step;t%r!=0;t+=step){ u64 F2=rotl(F,t%r),G2=rotl(G,t%r); if(F2==F&&G2==G) break; doint(F2,G2);} } }
  // exact counts N(s)
  int ok=1;
  for(int s=1;s<d;s++){ // compositions of r into s parts in [1,w]
    u128 *dp=calloc(r+1,sizeof(u128)); dp[0]=1;
    for(int k=0;k<s;k++){ u128 *nd=calloc(r+1,sizeof(u128)); for(int t=0;t<=r;t++) if(dp[t]) for(int g=1;g<=w&&t+g<=r;g++) nd[t+g]+=dp[t]; free(dp); dp=nd; }
    u128 N=dp[r]*(u128)r; if(N%s){ puts("count not integral"); return 1;} N/=s; free(dp);
    if((u128)cnt[s]!=N){ printf("INVALID size %d: covered %ld, hitting sets %llu\n",s,cnt[s],(u64)N); ok=0; }
  }
  if(!ok) return 1;
  long small=0; for(int s=1;s<d;s++) small+=cnt[s];
  printf("VALID HS r=%d d=%d: %ld intervals, all %ld hitting sets of size < d covered exactly once, tops distinct\n",r,d,nint,small);
  return 0; }
