#include <cstdio>
#include <vector>
#include <cmath>
#include <algorithm>
using namespace std;
int main(int argc,char**argv){
 for(int j=3;j<=atoi(argv[1]);j+=2){
 unsigned n=1<<j;vector<unsigned>d(n),f(n);
 vector<double>s(8,0),mins(8,1e9),inv(8,0);vector<unsigned> cnt(8),best(8);
 for(unsigned i=1;i<n;i++)d[i]=d[i-1]+2*(i&-i)-2;
 for(unsigned c=0;c<n;c+=2){
 fill(f.begin(),f.end(),0);
 for(unsigned i=0;i<n;i+=2)f[(d[i]-c*i)&(n-1)]++;
 unsigned v=0;for(unsigned i=1;i<n;i+=2)v+=f[(d[i]-c*i)&(n-1)];
 double val=2.*v/n;
 unsigned g=(c/2)%8;s[g]+=val;
 if(val<mins[g]){mins[g]=val;best[g]=c;}
 if(!v)cnt[g]++;else inv[g]+=1/val;
 }
 for(int z=0;z<8;z++)printf("%d %2d: min %.5g(%u) zero %u inv %.5g\n",j,z*2,mins[z],best[z],cnt[z],inv[z]*16/n);
 fflush(stdout);
 }
}
