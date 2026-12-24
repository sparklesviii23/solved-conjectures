/* probe.c: greedy on the remainder R of a tight case with the plain top-i rule on Z_n,
   weights +a on X, -b off (no recursion), to count conflicts outside the proved range.
   usage: probe d q a b */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef uint64_t u64;
static int n,d,q,k,A_,B_; static u64 C[70][70];
static u64 rk(u64 S){u64 r=0;int i=0;while(S){int p=__builtin_ctzll(S);S&=S-1;i++;r+=C[p][i];}return r;}
static u64 nextc(u64 x){u64 c=x&-x,r=x+c;return (((r^x)>>2)/c)|r;}
static u64 YF(u64 F){ long L=0;u64 res=0; for(int t=0;t<2*n;t++){int p=t%n;u64 b=1ULL<<p;
  if(F&b)L+=q; else { if(L>0)L--; else if(t>=n) res|=b;} } return res;}
static u64 Uw(u64 X){ long W=0,mn=0; u64 res=0;
  for(int t=0;t<2*n;t++){int p=t%n; W+= (X>>p&1)?A_:-B_; if(W<mn){ if(t>=n) res|=1ULL<<p; mn=W;} } return res; }
int main(int argc,char**argv){
  d=atoi(argv[1]);q=atoi(argv[2]);A_=atoi(argv[3]);B_=atoi(argv[4]);n=d+q*(d+1);k=d+q;
  for(int i=0;i<70;i++){C[i][0]=1;for(int j=1;j<=i;j++)C[i][j]=C[i-1][j-1]+(j<=i-1?C[i-1][j]:0);}
  int s=d+2; unsigned char *L1[70]={0},*cov[70]={0};
  for(int L=s;L<=k;L++){ L1[L]=calloc(C[n][L]/8+1,1); cov[L]=calloc(C[n][L]/8+1,1); }
  u64 last=((1ULL<<d)-1)<<(n-d);
  for(u64 F=(1ULL<<d)-1;;F=nextc(F)){ u64 Y=YF(F);
    for(u64 J=Y;;J=(J-1)&Y){ int L=d+__builtin_popcountll(J); if(L>=s && L<=k){u64 r=rk(F|J); L1[L][r>>3]|=1<<(r&7);} if(!J)break; }
    if(F==last) break; }
  long conf[70]={0},small[70]={0},nb[70]={0};
  for(int L=s;L<=k-1;L++){ u64 lastL=((1ULL<<L)-1)<<(n-L); int i=k-L;
    for(u64 X=(1ULL<<L)-1;;X=nextc(X)){ u64 r=rk(X);
      if(!(L1[L][r>>3]>>(r&7)&1) && !(cov[L][r>>3]>>(r&7)&1)){ nb[L]++;
        u64 U=Uw(X),T=0; int ok=1; for(int j=0;j<i;j++){ if(!U){ok=0;break;} int h=63-__builtin_clzll(U); T|=1ULL<<h; U&=~(1ULL<<h);}
        if(!ok) small[L]++; else { int c=0;
          for(u64 J=T;;J=(J-1)&T){ if(J){ int LL=L+__builtin_popcountll(J); u64 r2=rk(X|J); if(cov[LL][r2>>3]>>(r2&7)&1) c=1; } if(!J)break; }
          if(c) conf[L]++;
          for(u64 J=T;;J=(J-1)&T){ int LL=L+__builtin_popcountll(J); u64 r2=rk(X|J); cov[LL][r2>>3]|=1<<(r2&7); if(!J)break; } } }
      if(X==lastL) break; } }
  printf("probe d=%d q=%d n=%d a=%d b=%d:",d,q,n,A_,B_);
  for(int L=s;L<=k-1;L++) printf(" L%d bottoms %ld conflicts %ld smallU %ld;",L,nb[L],conf[L],small[L]); printf("\n");
}
