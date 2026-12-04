// Baseline independent full-mex recurrence from the arrow02 worker; this adapter reads edges and statuses.
#include <bits/stdc++.h>
using namespace std; using U=uint32_t; int n; U N,adj[32],side[32][32],leafs; unsigned bit(U x){return __builtin_ctz(x);} int ct(U x){return __builtin_popcount(x);} U b(int i){return 1u<<i;}
struct Key{U X,I,O;bool operator==(Key k)const{return X==k.X&&I==k.I&&O==k.O;}}; struct Hash{size_t operator()(Key k)const{uint64_t x=(uint64_t)k.X*0x9e3779b97f4a7c15ull+(uint64_t)k.I*0xa0761d6478bd642full+(uint64_t)k.O*0xe7037ed1a0b428dbull;x^=x>>29;return x;}};
unordered_map<Key,uint8_t,Hash> mem;uint64_t countstates;
U comp(U X,int u,int v){U Z=X&~b(v),q=b(u),vis=q;while(q){int x=bit(q);q&=q-1;U p=adj[x]&Z&~vis;vis|=p;q|=p;}return vis;}
int solve(U X,U I,U O){if((X&(X-1))==0)return 0;I&=X;O&=X;U internal=0,L=0,D=0,bs=0;int multi=0;for(U its=X;its;its&=its-1){int i=bit(its),degree=ct(adj[i]&X);if(degree==1)L|=b(i);else {internal|=b(i);if(degree==2)D|=b(i);else multi++;}}
U forced=((I^O)&internal);for(U q=forced;q;q&=q-1){int u=bit(q);if(adj[u]&L&((I&b(u))?O&~I:I&~O)){I|=b(u);O|=b(u);}}
if(O<I)swap(I,O);Key key={X,I,O};auto it=mem.find(key);if(it!=mem.end())return it->second;int val=-1;
U split=internal&I&O;if(split){int u=bit(split);val=0;for(U q=adj[u]&X;q;q&=q-1){int v=bit(q);U A=X&(side[v][u]|b(u));val^=solve(A,I,O);}}
// homogeneous paths only when every interior status n; a partially oriented degree-three vertex now has degree 2 with status i/o and is not an ordinary run.
if(val<0&&!multi&&!((I|O)&internal)){int a=bit(L),c=bit(L&~b(a)),m=ct(X)-1;bool x=(I&O)&b(a),y=(I&O)&b(c);if(x&&y)val=m%2;else if(x||y)val=m;else val=(m&1)^((!!(I&b(a)))==(!!(I&b(c))));}
if(val<0){U blocked=L&~(I&O),dends=0;int chains=0;for(U q=D;q;q&=q-1){int u=bit(q);U Z=adj[u]&D&~(b(u)-1);chains+=ct(Z);if(Z)dends|=Z|b(u);}bool good=false;if(!chains&&!blocked)good=true;else if(!chains&&ct(blocked)==1&&!(adj[bit(blocked)]&(L|D)))good=true;else if(!blocked&&chains>=1&&chains<=2){for(U q=dends&(I^O);q;q&=q-1)if(ct(adj[bit(q)]&D)==chains)good=true;}if(good)val=(ct(X)-1)&1;}
if(val<0){uint64_t seen=0;for(U its=X;its;its&=its-1){int u=bit(its);for(U q=adj[u]&X&~(b(u)-1);q;q&=q-1){int v=bit(q);U a=b(u),bb=b(v),A=side[u][v]&X,B=X^A;
for(int dir=0;dir<2;dir++){U in=dir?a:bb,out=dir?bb:a;if(((L&in)&~O)||((L&out)&~I))continue;int z=solve(A,I|in,O|out)^solve(B,I|in,O|out);if(z>=63)abort();seen|=1ull<<z;}}}val=__builtin_ctzll(~seen);}mem.emplace(key,val);countstates++;return val;}
void prep(vector<pair<int,int>> E){n=E.size()+1;if(n>31)abort();N=(1u<<n)-1;mem.clear();countstates=0;memset(adj,0,sizeof(adj));for(auto[u,v]:E){adj[u]|=b(v);adj[v]|=b(u);}leafs=0;for(int u=0;u<n;u++)if(ct(adj[u])==1)leafs|=b(u);for(auto[u,v]:E){side[u][v]=comp(N,u,v);side[v][u]=comp(N,v,u);}}
vector<pair<int,int>> pathcore(vector<vector<int>> L, vector<int> K){vector<pair<int,int>> E;int nxt=L.size();for(int i=0;i<L.size();i++){if(i+1<L.size()){int p=i;for(int j=1;j<K[i];j++){E.push_back({p,nxt});p=nxt++;}E.push_back({p,i+1});}for(auto l:L[i]){int p=i;while(l--){E.push_back({p,nxt});p=nxt++;}}}return E;}
int run(vector<vector<int>> L,vector<int> K){prep(pathcore(L,K));return solve(N,leafs,leafs);}

int main(){int n;while(cin>>n){vector<pair<int,int>>e;for(int j=1;j<n;j++){int u,v;cin>>u>>v;e.emplace_back(u,v);}prep(e);U i,o;cin>>i>>o;cout<<solve(N,i,o)<<"\n";}}
