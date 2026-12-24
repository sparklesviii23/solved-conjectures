/* circ: enumerate all simplicial complexes on [n] invariant under a group G (cyclic Z_n, or dihedral D_n),
   and print them (one per line: n facet_hex ...) for sdm check / sdm-batch.
   Usage: circ n cyc|dih [count]   -> with "count" only prints the number. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int n,N; static int orb[1<<12], norb, rep[1<<12], osz[1<<12], ord[1<<12];
static int dih; static unsigned char in[1<<12]; static long long cnt; static int countonly;
static int rot(int s,int r){ return ((s<<r)|(s>>(n-r)))&(N-1); }
static int refl(int s){ int t=0; for(int i=0;i<n;i++) if(s>>i&1) t|=1<<((n-i)%n); return t; }
static int pc(int x){return __builtin_popcount(x);}
static void out(void){
  cnt++; if(countonly) return;
  printf("%d",n);
  for(int s=0;s<N;s++) if(in[orb[s]]){ int mx=1; for(int v=0;v<n;v++) if(!(s>>v&1)&&in[orb[s|1<<v]]){mx=0;break;} if(mx) printf(" %x",s); }
  printf("\n");
}
static void dfs(int i){
  if(i==norb){ out(); return; }
  int o=ord[i], r=rep[o];
  /* can include iff all codim-1 subsets' orbits included */
  int ok=1; for(int v=0;v<n;v++) if(r>>v&1) if(!in[orb[r&~(1<<v)]]){ok=0;break;}
  in[o]=0; dfs(i+1);
  if(ok){ in[o]=1; dfs(i+1); in[o]=0; }
}
int main(int argc,char**argv){
  n=atoi(argv[1]); N=1<<n; dih=!strcmp(argv[2],"dih"); countonly=argc>3;
  for(int s=0;s<N;s++) orb[s]=-1; norb=0;
  for(int s=0;s<N;s++) if(orb[s]<0){
    int o=norb++; rep[o]=s; osz[o]=pc(s);
    for(int r=0;r<n;r++){ int t=rot(s,r); orb[t]=o; if(dih) orb[rot(refl(s),r)]=o; }
  }
  /* order orbits by size of sets ascending; empty set orbit forced in, full set orbit forced out */
  int k=0; for(int sz=0;sz<=n;sz++) for(int o=0;o<norb;o++) if(osz[o]==sz) ord[k++]=o;
  memset(in,0,sizeof in);
  in[orb[0]]=1; /* empty face */
  /* dfs over orbits except empty (index 0) ; exclude full set by skipping it */
  /* remove full set orbit from order */
  int m=0; for(int i=0;i<k;i++){ int o=ord[i]; if(rep[o]==0||rep[o]==N-1) continue; ord[m++]=o; }
  norb=m; dfs(0);
  if(countonly) printf("%lld\n",cnt);
  return 0;
}
