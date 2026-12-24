// check Claim A for j=w-3: every hitting X of size w in Z_r (r=(w-2)w+1) has at most one element v with
// X-v hitting and v an unmatched closer of X-v (bracket weights: element +j, non-element -1). 128-bit masks.
#include <stdio.h>
#include <stdlib.h>
typedef unsigned __int128 u128;
int r,w,j; long nX=0, hist[8];
int pos[128];
int unmatched_at(int *el,int n,int skip,int v){ // is position v unmatched closer for set el minus el[skip]? cyclic two-pass
  static char inset[256]; for(int i=0;i<r;i++) inset[i]=0; for(int k=0;k<n;k++) if(k!=skip) inset[el[k]]=1;
  // v unmatched iff every interval ending at v has negative weight: scan backwards from v accumulating weight
  long s=0; for(int m=1;m<=r;m++){ int p=((v-m+1)%r+r)%r; s+= inset[p]? j : -1; if(s>=0) return 0; } return 1; }
void visit(int n){ // pos[0..n-1] sorted positions of X
  int c=0;
  for(int k=0;k<n;k++){ int a=pos[(k+n-1)%n], b=pos[(k+1)%n]; int g1=((pos[k]-a)%r+r)%r, g2=((b-pos[k])%r+r)%r; if(g1+g2>w) continue; // X-v not hitting
    if(unmatched_at(pos,n,k,pos[k])) c++; }
  hist[c]++; nX++; }
void dfs(int p0,int last,int cnt){ if(cnt==w){ if(r-last+p0<=w) visit(w); return; }
  for(int g=1;g<=w;g++){ int p=last+g; if(p>=r) break; pos[cnt]=p; dfs(p0,p,cnt+1); } }
int main(int argc,char**argv){ w=atoi(argv[1]); j=w-3; r=(j+1)*w+1;
  for(int p0=0;p0<w;p0++){ pos[0]=p0; dfs(p0,p0,1); }
  printf("Claim A check w=%d d=%d j=%d r=%d: %ld sets of size w; histogram of #(removable v with v in U(X-v)):",w,w+1,j,r,nX);
  for(int c=0;c<8;c++) if(hist[c]) printf(" %d:%ld",c,hist[c]); printf("  %s\n", (hist[2]||hist[3]||hist[4])?"FAIL":"OK"); return 0; }
