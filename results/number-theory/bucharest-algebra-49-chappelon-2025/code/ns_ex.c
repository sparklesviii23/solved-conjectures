// Enumerate numerical semigroups by genus (tree walk), count n(g,t), leaves l(g), max leaf type.
// Usage: ns G nproc rank  ; prints counts for genus<=G for subtrees assigned to rank.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned __int128 u128;
#define MAXG 50
#define SZ (3*MAXG+8)
static int G, NP, RK, SPLIT;
static unsigned long long cnt[MAXG+1][MAXG+2], leaves[MAXG+1], leaft[MAXG+1][MAXG+2];
static long long splitidx=0; static int printed[MAXG+1];
// state: dec[x], F, m, g, gapmask (bits 1..F)
static int KS=4;
static void walk(unsigned char *dec, int F, int m, int g, u128 gaps, int parent_shared){
  int shared = (g<SPLIT) || (m > g-KS) ;
  if(!shared && parent_shared){ long long k=splitidx++; if(k%NP!=RK) return; }
  // type: PF = gaps x with x+a in S for every min gen a<=F
  u128 bad=0; int haschild=0;
  int lim=(F+m>m)?F+m:m;
  for(int a=1;a<=lim;a++){
    if(dec[a]==1){ // min generator (a in S, only 0+a)
      if(a<=F) bad |= (gaps>>a);
      else haschild=1;
    }
  }
  u128 pf = gaps & ~bad;
  int t=0; for(u128 z=pf; z; z&=z-1) t++;
  if(!shared || RK==0){ cnt[g][t]++; if(!haschild){leaves[g]++; leaft[g][t]++;
    int q=g/4, r=g%4; int b = (r<=1)? 2*q-1 : (r==2? 2*q : 2*q+1);
    if(g>=2 && t>b && printed[g]<3){ printed[g]++; printf("LEAF g=%d t=%d bound=%d F=%d gens:",g,t,b,F); for(int a=1;a<=lim;a++) if(dec[a]==1) printf(" %d",a); printf("\n"); } } }
  if(g==G) return;
  unsigned char nd[SZ];
  for(int a=(F+1>1?F+1:1);a<=lim && a<=2*G;a++){
    if(dec[a]!=1) continue;
    // child: remove a. new F=a.  a<=2g+1 always for child genus<=G: F<=2g-1
    memcpy(nd,dec,SZ);
    nd[a]=0;
    // for s in S (s<=SZ-1-a): dec[a+s]-=1 ; s in S iff s==0 or s>F (and s!=a) or (s<=F and not gap)
    for(int s=0;a+s<SZ;s++){
      int inS = (s==0) || (s>F) || !((gaps>>s)&1);
      if(inS) nd[a+s]--; 
    }
    // note s==a counted once (pair (a,a)) correct; nd[a] (s=0) set already
    nd[a]=0;
    int nm = (a==m)? m+1 : m; // if removing multiplicity, new multiplicity = smallest element >a ... handle
    if(a==m){ nm=a+1; while(nm<SZ && nd[nm]==0) nm++; }
    walk(nd,a,nm,g+1,gaps|((u128)1<<a),shared);
  }
}
int main(int argc,char**argv){
  G=atoi(argv[1]); NP=atoi(argv[2]); RK=atoi(argv[3]); SPLIT= argc>4? atoi(argv[4]) : 12; KS= argc>5? atoi(argv[5]) : 4; if(SPLIT>G) SPLIT=G;
  unsigned char dec[SZ]; // N: all elements in S. dec[x]= #pairs y<=z, y+z=x : floor(x/2)+1
  for(int x=0;x<SZ;x++) dec[x]= (x/2+1)>255?255:(x/2+1);
  // careful: overflow; counts only need to distinguish 0/1/>1 relative decrements -> use saturating? use int instead
  walk(dec,-1,1,0,0,1);
  for(int g=0;g<=G;g++){ printf("g %d leaves %llu |",g,leaves[g]); for(int t=0;t<=g+1;t++) printf(" %llu",cnt[g][t]); printf(" | lt"); for(int t=0;t<=g+1;t++) printf(" %llu",leaft[g][t]); printf("\n"); }
}
