// Independent read-only checker for all of the at-most-12-edge root protections.
// No arm table, nimber cutoff, or free-component accelerator is used.
#include <bits/stdc++.h>
using namespace std;
struct Game{
 int m=0,all=0,P[14]; int out[16]{},in[16]{},par[14]{},to[14]{};vector<signed char> seen;long long calls=0;
 int path(int u,int n){while(n--){int v=m+1;par[m]=u;to[m]=v;out[u]|=1<<m;in[v]|=1<<m;++m;u=v;}return u;}
 void init(int mask){for(int i=0;i<9;++i)if(mask>>i&1){
 if(i<3)path(0,i+1);else{int v=path(0,1+(i-3)/3),j=(i-3)%3;path(v,j==2?2:1);path(v,j==0?2:3);}}assert(m<=12);
 all=(1<<m)-1;P[0]=1;for(int j=1;j<=m;++j)P[j]=3*P[j-1];seen.assign(P[m],-1);}
 inline bool ok(int u,int a,int b){int o=out[u],i=in[u],ie=i|o;if(!u||!(ie&(ie-1)))return true;
 return ((~(a|b)&ie)||(((a&o)||(b&i))&&((a&i)||(b&o))));}
 template<class F>bool some(int a,int b,int idx,F cb){int rem=all&~(a|b);while(rem){int j=__builtin_ctz(rem),z=1<<j;rem^=z;
 if(ok(par[j],a|z,b)&&ok(to[j],a|z,b)&&cb(a|z,b,idx+P[j]))return true;
 if(ok(par[j],a,b|z)&&ok(to[j],a,b|z)&&cb(a,b|z,idx+2*P[j]))return true;}
 return false;}
 bool won(int a,int b,int i){if(seen[i]!=-1)return seen[i];++calls;
 if((a&out[0])==out[0]||(b&out[0])==out[0])return seen[i]=0;
 return seen[i]=!some(a,b,i,[&](int u,int v,int j){return !some(u,v,j,[&](int x,int y,int k){return won(x,y,k);});});}
};
int main(){int mask,n=0;while(cin>>mask){Game g;g.init(mask);bool good=g.won(0,0,0);cout<<mask<<" "<<g.m<<" "<<good<<" "<<g.calls<<"\n";assert(good);++n;}assert(n==16);}
