#include <bits/stdc++.h>
using namespace std;
struct Opt{unsigned char z,v,k;}; struct T{int db,fc,n;vector<Opt> op;};
T tt[90];int initid[9],ind[90],cuts[16];
using A=array<unsigned char,8>;using U=uint64_t;
struct Hash{size_t operator()(U k)const{k^=k>>30;k*=0xbf58476d1ce4e5b9ull;k^=k>>27;k*=0x94d049bb133111ebull;return k^(k>>31);}};
unordered_map<U,uint8_t,Hash> mm;
long long calls;
bool eq(A a,int n,int s,int k) {
 ++calls; if(k>=90)abort();
 if(!n)return !k;
 int val=0; for(int i=0;i<n;++i)val^=tt[a[i]].fc;
 if(s==3)return k==val;
 int fr=s,mask=0;unsigned char seen[90]={};
 for(int i=0;i<n;++i){int u=a[i];
    if(seen[tt[u].db])return k==val;seen[u]=1;
    if(ind[u]>=0)mask|=1<<ind[u];
    if(tt[u].n==1&&tt[u].op.size()==1)fr|=tt[u].op[0].z;
 }
 if(fr==3)return k==val;
 for(int m:cuts)if(m&&(m&mask)==m)return k==val;
 if(s==2){s=1;for(int i=0;i<n;++i)a[i]=tt[a[i]].db;}
 sort(a.begin(),a.begin()+n);
 U key=s;
 for(int i=0;i<n;++i)key=key*128+a[i];
 if(!s){A d;for(int i=0;i<n;++i)d[i]=tt[a[i]].db;sort(d.begin(),d.begin()+n);
     if(lexicographical_compare(d.begin(),d.begin()+n,a.begin(),a.begin()+n)){
      key=0;for(int i=0;i<n;++i)key=key*128+d[i];}}
 // nonzero delimiter for neutral variable-length states: start status-1 keys above 2^56
 key|=((U)s<<56); 
 auto it=mm.find(key);int lb=0;
 if(it!=mm.end()){int v=it->second;if(v>=128)return v-128==k;lb=v;}
 if(k<lb)return false;
 for(int target=lb;target<=k;target++){
   bool found=false;
   for(int i=0;i<n&&!found;++i){int u=a[i];if(i&&a[i-1]==u)continue;
     // Try options that release the central constraint first, then small-arm forced cuts.
     for(int round=0;round<2 && !found;++round)for(Opt o:tt[u].op){
        if(bool(o.z)!=(round==0))continue;
        if(o.z&&n==1&&(s|o.z)!=3)continue;
        A b=a;int m=n;
        if(o.z)b[i]=b[--m];else b[i]=o.v;
        if(eq(b,m,s|o.z,target^o.k)){found=true;break;}
     }
   }
   if(!found){mm[key]=target+128;return k==target;}
 }
 mm[key]=k+1;return false;
}
int main(int argc,char**argv){
 ifstream tab("tbl.txt");int nt;tab>>nt;fill(begin(ind),end(ind),-1);
 for(int i=0;i<9;++i){tab>>initid[i];ind[initid[i]]=i;}
 for(int j=1;j<=nt;++j){int i,b,g,n,m;tab>>i>>b>>g>>n>>m;tt[i]={b,g,n};while(m--){int z,v,k;tab>>z>>v>>k;tt[i].op.push_back({(unsigned char)z,(unsigned char)v,(unsigned char)k});}}
 ifstream cc("cuts.txt");for(int&i:cuts)cc>>i;
 if(argc==2 && string(argv[1])=="states"){int no,s,n;while(cin>>no>>s>>n){if(n<0||n>6||s<0||s>3)return 2;A a{};for(int j=0;j<n;++j){int k;cin>>k;if(k<1||k>nt)return 2;a.at(j)=k;}int v=0;while(!eq(a,n,s,v))++v;cout<<no<<" "<<v<<endl;}return 0;}
 int mask,n;string cat;while(cin>>mask>>n>>cat){
 if(cat!="solve" && (argc<=1||string(argv[1])!="small"||cat!="small"))continue;
 if(argc==2&&string(argv[1])=="small"&&cat!="small")continue;
 A a{};int m=0;for(int i=0;i<9;++i)if(mask>>i&1)a[m++]=initid[i];if(m<2)continue;
 int g=0;while(!eq(a,m,0,g))++g;
 cout<<mask<<" "<<n<<" "<<cat<<" "<<g<<" "<<(g==n%2)<<" "<<mm.size()<<" "<<calls<<endl;}
}
