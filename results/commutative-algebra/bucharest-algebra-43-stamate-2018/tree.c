/* tree.c -- enumerate all numerical semigroups of genus <= G (semigroup tree:
 * children of S are S \ {x} for minimal generators x > F(S)), and record the
 * maximal type for each embedding dimension e, separately for
 *   all semigroups, nearly Gorenstein (NG), almost symmetric (AS).
 * Usage: ./tree G [emin]   -- prints node counts per genus (to validate against
 * the known sequence 1,1,2,4,7,12,23,39,67,118,204,343,592,1001,...) and tables.
 * Record examples (first semigroup reaching a new max type for (e,prop)) are printed
 * for e >= emin.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MAXL 200
#define MAXG 66
static int G, L, emin=4, etar=-1, tthr=1000, ecut=1000;
static long long cnt[MAXG+1];
static int maxT[32][3][MAXG+1];     /* e, prop(0 all,1 NG,2 AS), genus */
static int recT[32][3];

static void report(const char *S, int F, int m, int g, int e, int t, int prop, int *gens){
  printf("REC e=%d prop=%s t=%d g=%d F=%d m=%d gens:", e, prop==1?"NG":"AS", t, g, F, m);
  for(int i=0;i<e;i++) printf(" %d", gens[i]);
  printf("\n"); fflush(stdout);
}

static void dfs(char *S, int *dec, int g, int F){
  cnt[g]++;
  int m=1; while(!S[m]) m++;
  int gens[64], e=0;
  for(int x=1;x<=(F+m>m?F+m:m) && x<L;x++) if(S[x] && dec[x]==2) gens[e++]=x;
  /* PF */
  int pf[64*4], t=0;
  for(int x=1;x<=F;x++) if(!S[x]){
    int ok=1;
    for(int k=0;k<e && ok;k++){ int y=x+gens[k]; if(y<=F && !S[y]) ok=0; }
    if(ok) pf[t++]=x;
  }
  if(F<0) t=0;
  /* NG */
  int NG=1;
  for(int k=0;k<e && NG;k++){
    int ok=0;
    for(int a=0;a<t && !ok;a++){
      int all=1;
      for(int b=0;b<t && all;b++){ int y=gens[k]+pf[a]-pf[b]; if(y<0 || (y<=F && !S[y])) all=0; }
      if(all) ok=1;
    }
    if(!ok) NG=0;
  }
  /* AS: x gap, F-x gap => x in PF.  (pf sorted ascending) */
  int AS=1;
  for(int x=1;x<=F && AS;x++) if(!S[x] && !S[F-x]){
    int in=0; for(int a=0;a<t;a++) if(pf[a]==x){in=1;break;}
    if(!in) AS=0;
  }
  if(e==etar && t>=tthr && NG){ printf("HIT NG=%d AS=%d t=%d g=%d F=%d gens:",NG,AS,t,g,F); for(int i=0;i<e;i++) printf(" %d",gens[i]); printf("\n"); }
  if(e<32){
    if(t>maxT[e][0][g]) maxT[e][0][g]=t;
    if(NG && t>maxT[e][1][g]) maxT[e][1][g]=t;
    if(AS && t>maxT[e][2][g]) maxT[e][2][g]=t;
    if(e>=emin){
      if(NG && t>recT[e][1]){ recT[e][1]=t; report(S,F,m,g,e,t,1,gens);}
      if(AS && t>recT[e][2]){ recT[e][2]=t; report(S,F,m,g,e,t,2,gens);}
    }
  }
  if(g==G) return;
  if(e>ecut) return;   /* heuristic pruning (not exhaustive when ecut<1000) */
  char S2[MAXL]; int dec2[MAXL];
  for(int k=0;k<e;k++){
    int x=gens[k]; if(x<=F) continue;
    memcpy(S2,S,L); memcpy(dec2,dec,sizeof(int)*L);
    /* remove x */
    for(int y=x;y<L;y++) if(S2[y-x]) dec2[y] -= (y==2*x)?1:2;
    S2[x]=0;
    dfs(S2,dec2,g+1,x);
  }
}

int main(int argc,char**argv){
  G=atoi(argv[1]); if(argc>2) emin=atoi(argv[2]); if(argc>4){etar=atoi(argv[3]); tthr=atoi(argv[4]);} if(argc>5) ecut=atoi(argv[5]);
  L=3*G+3; if(L>MAXL){fprintf(stderr,"G too big\n");return 1;}
  char S[MAXL]; int dec[MAXL];
  for(int i=0;i<L;i++){ S[i]=1; dec[i]=i+1; }
  dfs(S,dec,0,-1);
  printf("COUNTS"); for(int g=0;g<=G;g++) printf(" %lld",cnt[g]); printf("\n");
  const char *pn[3]={"ALL","NG","AS"};
  for(int p=0;p<3;p++){
    printf("TABLE %s (rows e=2..12, columns genus 0..%d: max type)\n",pn[p],G);
    for(int e=2;e<=12;e++){ printf("e=%2d:",e); for(int g=0;g<=G;g++) printf(" %2d",maxT[e][p][g]); printf("\n"); }
  }
  return 0;
}
