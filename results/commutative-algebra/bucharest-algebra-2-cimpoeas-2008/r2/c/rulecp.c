// CP-style rule construction: bottoms by increasing size; V0 = rule-chosen (e-1)-subset of U(F); V = V0 + u(F|V0).
// counts conflicts (sets already covered). usage: rulecp w j rule   rule: 0 first,1 last,2 random,3 consecutive-after-first
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned long long u64;
int r,w,j,d,rule; long argo=0; u64 MASK; u64 *H; size_t HS;
static inline size_t hh(u64 x){ x^=x>>33; x*=0xff51afd7ed558ccdULL; x^=x>>33; return x&(HS-1); }
static inline int has(u64 x){ size_t i=hh(x); while(H[i]){ if(H[i]==x+1) return 1; i=(i+1)&(HS-1);} return 0; }
static inline void ins(u64 x){ size_t i=hh(x); while(H[i]){ if(H[i]==x+1) return; i=(i+1)&(HS-1);} H[i]=x+1; }
u64 unmatched(u64 F){ int st=0; u64 cl=0; for(int t=0;t<2*r;t++){ int i=t%r; if(F>>i&1){ if(t<r) st+=j; } else if(st>0 && !(cl>>i&1)){ st--; cl|=1ULL<<i; } } return MASK&~F&~cl; }
u64 rng=88172645463325252ULL; static inline u64 xr(){ rng^=rng<<13; rng^=rng>>7; rng^=rng<<17; return rng; }
long conf[70], bott[70]; int curS;
void process(u64 F){ if(has(F)) return; bott[curS]++; int e=d-curS; u64 U=unmatched(F); int pos[64],q=0; for(int p=0;p<r;p++) if(U>>p&1) pos[q++]=p;
  u64 V0=0; int k=e-1;
  if(rule==0) for(int t=0;t<k;t++) V0|=1ULL<<pos[t];
  else if(rule==1) for(int t=0;t<k;t++) V0|=1ULL<<pos[q-1-t];
  else if(rule==4){ int st=xr()%q; for(int t=0;t<k;t++) V0|=1ULL<<pos[(st+t)%q]; }
  else if(rule==5){ int st=(int)(argo%q); for(int t=0;t<k;t++) V0|=1ULL<<pos[(st+t)%q]; }
  else if(rule==6){ // block starting at first skeleton position >= origin
    int st=0; while(st<q && pos[st]<argo) st++; st%=q; for(int t=0;t<k;t++) V0|=1ULL<<pos[(st+t)%q]; }
  else if(rule==2){ int c=0; while(c<k){ int t=xr()%q; if(!(V0>>pos[t]&1)){ V0|=1ULL<<pos[t]; c++; } } }
  u64 X=F|V0; u64 u=unmatched(X); // single element when |X|=w
  u64 V=V0|u; if(__builtin_popcountll(u)!=1||(u&~U)){ printf("lemma S violated?\n"); exit(1);} 
  u64 sub=V; while(1){ u64 Z=F|sub; if(has(Z)) conf[curS]++; else ins(Z); if(!sub) break; sub=(sub-1)&V; } }
void dfs(int p0,int last,int cnt,u64 m){ if(cnt==curS){ if(r-last+p0<=w) process(m); return; } for(int g=1;g<=w;g++){ int p=last+g; if(p>=r) break; dfs(p0,p,cnt+1,m|(1ULL<<p)); } }
int main(int argc,char**argv){ w=atoi(argv[1]); j=atoi(argv[2]); rule=atoi(argv[3]); argo=argc>4?atol(argv[4]):0; int hl=argc>5?atoi(argv[5]):26; d=w+1; r=(j+1)*w+1; MASK=(r==64)?~0ULL:((1ULL<<r)-1);
  HS=1ULL<<hl; H=calloc(HS,8);
  for(curS=j+2;curS<=w;curS++) for(int p0=0;p0<w;p0++) dfs(p0,p0,1,1ULL<<p0);
  printf("w=%d j=%d rule=%d conflicts by bottom level:",w,j,rule); long tot=0; for(int s=j+2;s<=w;s++){ printf(" %d:%ld",s,conf[s]); tot+=conf[s]; } printf("  total %ld\n",tot); return 0; }
