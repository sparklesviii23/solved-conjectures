// Find a partition of the faces of the independence complex of the n-cycle into intervals [F,G] with |G| >= k.
// (Stanley decomposition of S/J_n with sdepth >= k, Herzog-Vladoiu-Zheng.)  DFS: smallest uncovered face = bottom.
#include <stdio.h>
#include <stdlib.h>
static int n,k,STEP; static unsigned char *cov; static int *faces,nf; static long long nodes=0;
static unsigned rot(unsigned x,int r){ r%=n; if(!r) return x; return ((x<<r)|(x>>(n-r)))&((1u<<n)-1);}
static int indep(unsigned x){ unsigned r=(x<<1)|(x>>(n-1)); r&=(1u<<n)-1; return (x&r)==0; }
static int pc(unsigned x){return __builtin_popcount(x);}
static int *sol; static int depth=0;
static unsigned long long rng=88172645463325252ULL; static unsigned rnd(){rng^=rng<<13;rng^=rng>>7;rng^=rng<<17;return (unsigned)rng;}
static long long budget;
static int dfs(int start){
  nodes++;
  int i=start; while(i<nf && cov[faces[i]]) i++;
  if(i==nf) return 1;
  unsigned F=faces[i];
  // candidates G: independent supersets of F with |G|>=k, all of [F,G] uncovered; try larger G first (fewer intervals)
  unsigned comp=((1u<<n)-1)&~F;
  // enumerate subsets T of comp with F|T independent, |F|+|T|>=k; to limit, only T with |F|+|T| in [k, k+1]
  for(int target=k; target<=k+1; target++){
    int need=target-pc(F); if(need<0) continue;
    // enumerate subsets of comp of size need via recursion on bits
    unsigned bits[32]; int nb=0; for(int b=0;b<n;b++) if(comp>>b&1) bits[nb++]=b;
    for(int a=nb-1;a>0;a--){int b=rnd()%(a+1); unsigned t=bits[a];bits[a]=bits[b];bits[b]=t;}
    int idx[32]; if(need>nb) continue;
    for(int j=0;j<need;j++) idx[j]=j;
    while(1){
      unsigned T=0; for(int j=0;j<need;j++) T|=1u<<bits[idx[j]];
      unsigned G=F|T;
      if(indep(G)){
        int ok=1; unsigned sub;
        // all rotations of [F,G] must be pairwise disjoint (or identical) and uncovered
        for(int r=0;r<n && ok;r+=STEP){ unsigned Fr=rot(F,r),Tr=rot(T,r); int dup=0; for(int q=0;q<r;q+=STEP) if(rot(F,q)==Fr && rot(T,q)==Tr){dup=1;break;} if(dup) continue;
          sub=Tr; while(1){ if(cov[Fr|sub]){ok=0;break;} cov[Fr|sub]=2; if(!sub)break; sub=(sub-1)&Tr; } }
        for(unsigned x=0;x<(1u<<n);x++) if(cov[x]==2) cov[x]=0; // reset trial marks (cheap enough? 65536)
        if(ok){
          for(int r=0;r<n;r+=STEP){ unsigned Fr=rot(F,r),Tr=rot(T,r); sub=Tr; while(1){ cov[Fr|sub]=1; if(!sub)break; sub=(sub-1)&Tr; } }
          sol[depth*2]=F; sol[depth*2+1]=G; depth++;
          if(dfs(i+1)) return 1;
          depth--;
          for(int r=0;r<n;r+=STEP){ unsigned Fr=rot(F,r),Tr=rot(T,r); sub=Tr; while(1){ cov[Fr|sub]=0; if(!sub)break; sub=(sub-1)&Tr; } }
        }
      }
      if(nodes>budget) return 0;
      int j=need-1; while(j>=0 && idx[j]==nb-need+j) j--; if(j<0) break; idx[j]++; for(int t=j+1;t<need;t++) idx[t]=idx[t-1]+1;
      if(need==0) break;
    }
  }
  return 0;
}
int main(int argc,char**argv){
  n=atoi(argv[1]); k=atoi(argv[2]); STEP=atoi(argv[6]);
  cov=calloc(1u<<n,1); faces=malloc(sizeof(int)*(1u<<n)); nf=0; sol=malloc(sizeof(int)*2*(1u<<n));
  for(int s=0;s<=n;s++) for(unsigned x=0;x<(1u<<n);x++) if(pc(x)==s && indep(x)) faces[nf++]=x;
  int r=0; budget=atoll(argv[4]); for(int rs=0; rs<atoi(argv[5]) && !r; rs++){ rng=1234567ULL*(rs+1)+99; for(unsigned x=0;x<(1u<<n);x++) cov[x]=0; depth=0; nodes=0; r=dfs(0); if(!r) fprintf(stderr,"restart %d failed\n",rs);}
  printf("n=%d k=%d faces=%d result=%s intervals=%d nodes=%lld\n",n,k,nf,r?"FOUND":"none",depth,nodes);
  if(r){ FILE*f=fopen(argv[3],"w"); for(int i=0;i<depth;i++) fprintf(f,"%u %u\n",sol[2*i],sol[2*i+1]); fclose(f);}
}
