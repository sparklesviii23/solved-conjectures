/* rule4.c: test a Theorem-B-type rule for the remainder R in the tight case q=4.
   usage: rule4 d a b [rule] ; rule 0 = u_A = max U(A), 1 = min, 2 = all choices stats only
   weights: +a on S, -b off S. U(S) = {p : every cyclic interval ending at p has negative weight}.
   Square for A in R_{d+2}: [A, A+u+y], u=rule(U(A)), {y}=U(A+u). Edge for other X in R_{d+3}: [X, X+u_X].
   Reports conflicts (middle used twice, top used twice, U(X) not a singleton, y not in U(A)). */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
typedef uint64_t u64;
static int n,d,q=4,k,A_,B_;
static u64 C[70][70];
static u64 rk(u64 S){u64 r=0;int i=0;while(S){int p=__builtin_ctzll(S);S&=S-1;i++;r+=C[p][i];}return r;}
static u64 Uw(u64 S){ /* prefix walk over 2n, record lows in second period */
  long W=0,mn=0; u64 res=0;
  for(int t=0;t<2*n;t++){int p=t%n; W+= (S>>p&1)?A_:-B_; if(W<mn){ if(t>=n) res|=1ULL<<p; mn=W;} }
  return res; }
static u64 unmatchedL(u64 F,u64 S){ long L=0;u64 res=0; for(int t=0;t<2*n;t++){int p=t%n;u64 b=1ULL<<p;
  if(F&b)L+=q; else if(!(S&b)){ if(L>0)L--; else if(t>=n) res|=b;} } return res;}
static unsigned char *bm[70];
#define GET(l,r) (bm[l][(r)>>3]>>((r)&7)&1)
#define SET(l,r) (bm[l][(r)>>3]|=1<<((r)&7))
static u64 nextc(u64 x){u64 c=x&-x,r=x+c;return (((r^x)>>2)/c)|r;}
int main(int argc,char**argv){
  d=atoi(argv[1]);A_=atoi(argv[2]);B_=atoi(argv[3]);int rule=argc>4?atoi(argv[4]):0;
  if(argc>5) q=atoi(argv[5]);
  n=d+q*(d+1);k=d+q;
  for(int i=0;i<70;i++){C[i][0]=1;for(int j=1;j<=i;j++)C[i][j]=C[i-1][j-1]+(j<=i-1?C[i-1][j]:0);}
  int s=d+2;
  /* L1 bitmaps at levels s, s+1 ; use-maps for s+1, s+2 */
  unsigned char *L1s=calloc(C[n][s]/8+1,1),*L1x=calloc(C[n][s+1]/8+1,1);
  unsigned char *usex=calloc(C[n][s+1]/8+1,1),*uset=calloc(C[n][s+2]/8+1,1);
  u64 full=(n==64)?~0ULL:((1ULL<<n)-1);
  for(u64 F=(1ULL<<d)-1;F<=full;F=nextc(F)){
    u64 Y=unmatchedL(F,F); int y[16],m=0; for(u64 t=Y;t;t&=t-1) y[m++]=__builtin_ctzll(t);
    if(m!=q){printf("L1 error\n");return 1;}
    for(int i=0;i<m;i++)for(int j=i+1;j<m;j++){u64 S=F|1ULL<<y[i]|1ULL<<y[j];u64 r=rk(S);L1s[r>>3]|=1<<(r&7);
      for(int l=j+1;l<m;l++){u64 T=S|1ULL<<y[l];u64 r2=rk(T);L1x[r2>>3]|=1<<(r2&7);}}
    if(F>>(n-1)&1 && __builtin_popcountll(F)==d && F==(((1ULL<<d)-1)<<(n-d))) break;
  }
  long nA=0,nX=0,cm=0,ct=0,cu=0,cy=0,hist[70]={0};
  for(u64 A=(1ULL<<s)-1;;A=nextc(A)){
    u64 r=rk(A);
    if(getenv("ALL") || !(L1s[r>>3]>>(r&7)&1)){
      nA++; u64 UA=Uw(A); hist[__builtin_popcountll(UA)]++;
      if(UA){ int u = rule==1? __builtin_ctzll(UA) : 63-__builtin_clzll(UA);
        u64 X=A|1ULL<<u; u64 UX=Uw(X);
        if(__builtin_popcountll(UX)!=1) cu++;
        else { if(!(UX&UA)) cy++;
          u64 X2=A|UX; u64 r1=rk(X),r2=rk(X2),rt=rk(X|UX);
          if(usex[r1>>3]>>(r1&7)&1) cm++; usex[r1>>3]|=1<<(r1&7);
          if(usex[r2>>3]>>(r2&7)&1) cm++; usex[r2>>3]|=1<<(r2&7);
          if(uset[rt>>3]>>(rt&7)&1) ct++; uset[rt>>3]|=1<<(rt&7); }
      } else cu++;
    }
    if(A==(((1ULL<<s)-1)<<(n-s))) break;
  }
  for(u64 X=(1ULL<<(s+1))-1;;X=nextc(X)){
    u64 r=rk(X);
    if((getenv("ALL") || !(L1x[r>>3]>>(r&7)&1)) && !(usex[r>>3]>>(r&7)&1)){
      nX++; u64 UX=Uw(X); if(__builtin_popcountll(UX)!=1) cu++;
      else { u64 rt=rk(X|UX); if(uset[rt>>3]>>(rt&7)&1) ct++; uset[rt>>3]|=1<<(rt&7);} }
    if(X==(((1ULL<<(s+1))-1)<<(n-s-1))) break;
  }
  printf("d=%d q=%d n=%d a=%d b=%d rule=%d |R_s|=%ld edges=%ld |U(A)|hist:",d,q,n,A_,B_,rule,nA,nX);
  for(int i=0;i<70;i++) if(hist[i]) printf(" %d:%ld",i,hist[i]);
  printf(" | middle-conflicts=%ld top-conflicts=%ld nonsingleton=%ld y-notin-UA=%ld %s\n",cm,ct,cu,cy,(cm|ct|cu|cy)?"FAIL":"OK");
  return 0;
}
