/* addgenr.c -- H = <L, y1 < y2 < ... < yd>, yi gaps of the previous semigroup,
 * d <= depth.  Reports max type of NG / AS results per embedding dimension.
 * Usage: ./addgenr depth emax g1 ... gk */
#include <stdio.h>
#include "nslib.h"
static int depth, emax, k; static ll G[64];
static int bestNG[64], bestAS[64]; static ll ex[64][8]; static int exn[64];
static void rec(int d, ll lo){
  NSR R; if(analyse(G,k+d,&R)) return;
  if(d>0 && R.NG && R.e<64){
    if(R.t>bestNG[R.e]){ bestNG[R.e]=R.t; exn[R.e]=d; for(int i=0;i<d;i++) ex[R.e][i]=G[k+i]; }
    if(R.AS && R.t>bestAS[R.e]) bestAS[R.e]=R.t;
  }
  if(d==depth) return;
  for(ll y=lo; y<=R.F; y++){ if(nsin(&R,y)) continue; G[k+d]=y;
    /* quick e bound: e(H) can only be checked after; prune by e<=emax at leaf */
    rec(d+1,y+1); }
}
int main(int argc,char**argv){
  depth=atoi(argv[1]); emax=atoi(argv[2]); k=argc-3; for(int i=0;i<k;i++) G[i]=atoll(argv[3+i]);
  NSR R; analyse(G,k,&R); printf("base m=%d F=%lld e=%d t=%d\n",R.m,R.F,R.e,R.t);
  rec(0,R.m+1);
  for(int e=0;e<=emax;e++) if(bestNG[e]){ printf("e=%d bestNG=%d bestAS=%d added:",e,bestNG[e],bestAS[e]); for(int i=0;i<exn[e];i++) printf(" %lld",ex[e][i]); printf("\n"); }
  return 0;
}
