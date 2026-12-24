/* check4.c -- read lines "n1 n2 n3 n4 [tag...]" ; print the line followed by
 * e=embedding dim, t=type, cls (SY/AS/NG/no), Betti numbers, F, PF. */
#include <stdio.h>
#include "betti4.h"
int main(){
  char line[4096]; static NSR R;
  while(fgets(line,sizeof line,stdin)){
    ll g[4]; if(sscanf(line,"%lld %lld %lld %lld",&g[0],&g[1],&g[2],&g[3])!=4) continue;
    line[strcspn(line,"\n")]=0;
    if(analyse(g,4,&R)){ printf("%s | gcd>1\n",line); continue; }
    if(R.e!=4){ printf("%s | e=%d\n",line,R.e); continue; }
    ll B[4]; betti4(&R,B,NULL,NULL);
    const char*c = R.t==1?"SY":R.AS?"AS":R.NG?"NG":"no";
    printf("%s | e=4 t=%d %s B=1,%lld,%lld,%lld F=%lld PF=",line,R.t,c,B[1],B[2],B[3],R.F);
    for(int i=0;i<R.t;i++) printf("%lld%s",R.pf[i],i<R.t-1?",":"\n");
  }
  return 0;
}
