/* shape.c -- read lines "NG n1 n2 n3 n4 ..." on stdin; for each H print the degree-1 Betti
 * structure: for every s with dim H~_0(Delta_s) > 0, the connected components of the
 * vertex set of Delta_s (as bitmasks over generator indices 1..4), and for each component
 * the list of all factorizations of s supported... (only counts). Output:
 * H n1 n2 n3 n4 | s:{comp masks} ... */
#include <stdio.h>
#include "betti4.h"
static int comps(unsigned faces, int n, unsigned cm[4]){
  /* vertices present */
  int par[4]; for(int i=0;i<n;i++) par[i]=i;
  #define FIND(x) ({int _x=x; while(par[_x]!=_x) _x=par[_x]; _x;})
  for(int i=0;i<n;i++) for(int j=i+1;j<n;j++) if(faces>>((1u<<i)|(1u<<j))&1){ int a=FIND(i),b=FIND(j); par[a]=b; }
  int nc=0; unsigned seen=0;
  for(int i=0;i<n;i++) if(faces>>(1u<<i)&1){ int r=FIND(i); if(seen>>r&1) continue; seen|=1u<<r; unsigned m=0; for(int j=0;j<n;j++) if((faces>>(1u<<j)&1) && FIND(j)==r) m|=1u<<j; cm[nc++]=m; }
  return nc;
}
int main(){
  char line[4096]; static NSR R;
  while(fgets(line,sizeof line,stdin)){
    ll g[4]; if(sscanf(line,"NG %lld %lld %lld %lld",&g[0],&g[1],&g[2],&g[3])!=4) continue;
    analyse(g,4,&R);
    ll S=0; for(int i=0;i<4;i++) S+=R.mg[i];
    printf("H %lld %lld %lld %lld |",g[0],g[1],g[2],g[3]);
    for(ll s=1;s<=R.F+S;s++){ if(!nsin(&R,s)) continue;
      unsigned faces=0;
      for(unsigned T=0;T<16;T++){ ll x=s; for(int j=0;j<4;j++) if(T>>j&1) x-=R.mg[j]; if(nsin(&R,x)) faces|=1u<<T; }
      unsigned cm[4]; int nc=comps(faces,4,cm);
      if(nc>=2){ printf(" %lld:",s); for(int c=0;c<nc;c++){ printf("%s",c?"/":""); for(int j=0;j<4;j++) if(cm[c]>>j&1) printf("%d",j+1);} }
    }
    printf("\n");
  }
  return 0;
}
