#include <bits/stdc++.h>
using namespace std;
using S=string;
using E=pair<int,int>;
struct G{
    int n,N,root, nr, es;
    int p[32][2]={},c[32][2]={},pi[32]={},ci[32]={},d[32]={},D[32]={},key[32]={};
    int ret[32]={};
    E e[64];
    S canon;
    bool near=false;
    G(int n0,int N0=0):n(n0),N(N0),root(-1),nr(0),es(0){}
    void add(int a,int b){e[es++]={a,b};p[b][pi[b]++]=a;c[a][ci[a]++]=b;}
    bool check(bool full=true){
        if(full){
            for(int x=0;x<N;x++){
                if(pi[x]==0){if(root!=-1||x<n||ci[x]!=2)return false;root=x;}
                else if(pi[x]==2){if(ci[x]!=1||x<n)return false;ret[nr++]=x;}
                else if(x<n?ci[x]!=0:ci[x]!=2)return false;
                if(ci[x] && pi[c[x][0]]==2 && (ci[x]==1||pi[c[x][1]]==2))return false;
            }
        } else {
            for(int x=0;x<N;x++){
                if(pi[x]==0)root=x;
                else if(pi[x]==2)ret[nr++]=x;
                if(ci[x] && pi[c[x][0]]==2 && (ci[x]==1||pi[c[x][1]]==2))return false;
            }
        }
        for(int i=0;i<nr;i++){
            int x=ret[i];for(int j=0;j<2;j++){
                int y=p[x][j];int z=p[x][j^1];
                // y -> x is a shortcut iff y reaches z, as z is the other parent.
                // Checked below after topological closure.
                if(y==root)return false;
                int w=c[y][0]==x?c[y][1]:c[y][0];
                for(int k=0;k<ci[w];k++)if(pi[c[w][k]]==2)return false;
            }
            int t=c[x][0];for(int j=0;j<ci[t];j++)if(pi[c[t][j]]==2)near=true;
        }
        int deg[32],ord[32],h=0,k=0;
        for(int i=0;i<N;i++)if(!(deg[i]=pi[i]))ord[k++]=i;
        while(h<k){int v=ord[h++];for(int j=0;j<ci[v];j++){int w=c[v][j];if(!(--deg[w]))ord[k++]=w;}}
        if(k!=N)return false;
        for(int i=N-1;i>=0;i--){int v=ord[i];if(v<n)d[v]=1<<v;
            for(int j=0;j<ci[v];j++){int w=c[v][j];d[v]|=d[w];D[v]|=D[w]|(1<<w);}
        }
        for(int i=0;i<nr;i++){int v=ret[i];if((D[p[v][0]]>>p[v][1]&1)||(D[p[v][1]]>>p[v][0]&1))return false;}
        int seen[256]={};int vord[32];
        for(int x=0;x<N;x++) {key[x]=d[x]+(pi[x]==2?(1<<n):0); assert(!seen[key[x]]++);vord[x]=x;}
        sort(vord,vord+N,[&](int a,int b){return key[a]<key[b];});
        // Role/descendant-set signatures are complete: assert no two vertices of
        // same graph get the same key; then serialize edges by sorted key pairs.
        for(int i=0;i<N;i++){int u=vord[i];if(ci[u]==2 && key[c[u][1]]<key[c[u][0]])swap(c[u][0],c[u][1]);
            for(int j=0;j<ci[u];j++){canon.push_back(key[u]);canon.push_back(key[c[u][j]]);}
        }
        return true;
    }
    S triples(){
        unsigned char out[40]={};
        for(int mask=0;mask<(1<<nr);mask++){
            int parent[32];
            for(int v=0;v<N;v++)parent[v]=pi[v]?p[v][0]:-1;
            for(int i=0;i<nr;i++)parent[ret[i]]=p[ret[i]][mask>>i&1];
            int anc[8]={},depth[32]={},lcad[8][8]={};
            for(int x=0;x<n;x++){int q=x,k=0;while(q!=-1){anc[x]|=1<<q; q=parent[q];k++;}
                q=x;while(q!=-1){depth[q]=--k;q=parent[q];}}
            for(int a=0;a<n;a++)for(int b=a+1;b<n;b++){
                int m=anc[a]&anc[b],mx=0;while(m){int x=__builtin_ctz(m);m&=m-1;mx=max(mx,depth[x]);}lcad[a][b]=mx;}
            int i=0;
            for(int a=0;a<n;a++)for(int b=a+1;b<n;b++)for(int c0=b+1;c0<n;c0++){
                int x=lcad[a][b],y=lcad[a][c0],z=lcad[b][c0];
                out[i++]|=(x>y&&x>z)?1:((y>z&&y>x)?2:4);}
        }
        return S((char*)out,n*(n-1)*(n-2)/6);
    }
};
G copy(const S& s,int n){int mp[256];fill(mp,mp+256,-1);for(int v=0;v<n;v++)mp[1<<v]=v;int N=n;
    for(unsigned char c:s)if(mp[c]==-1)mp[c]=N++;
    G g(n,N);for(int i=0;i<(int)s.size();i+=2)g.add(mp[(unsigned char)s[i]],mp[(unsigned char)s[i+1]]);
    return g;
}
void print(const S&s,int n){G g=copy(s,n);for(int i=0;i<g.es;i++)cerr<<g.e[i].first<<"->"<<g.e[i].second<<" ";cerr<<endl;}
struct Node {int x;shared_ptr<Node> a,b;};
using P=shared_ptr<Node>;
vector<P> trees(int m){
    if(!(m&(m-1)))return {make_shared<Node>(Node{__builtin_ctz(m),nullptr,nullptr})};
    vector<P> out;int low=m&(-m);
    for(int s=(m-1)&m;s;s=(s-1)&m)if(s&low){
        auto A=trees(s),B=trees(m^s);for(auto a:A)for(auto b:B)out.push_back(make_shared<Node>(Node{-1,a,b}));
    }
    return out;
}
int addtree(G&g,P t){
    if(t->x>=0)return t->x;
    int a=addtree(g,t->a),b=addtree(g,t->b),u=g.N++;
    g.add(u,a);g.add(u,b);return u;
}
void run(int n,int maxr){
    unordered_map<S,S> signatures;
    unordered_set<S> Q;
    for(auto t:trees((1<<n)-1)){G g(n,n);addtree(g,t);assert(g.check());Q.insert(g.canon);}
    for(int r=0;r<=maxr;r++){
        unordered_set<S> nxt;
        size_t near=0, processed=0;
        ofstream dbg("phylo-proof/fast-debug-f"+to_string(n)+".txt",ios::app);
        for(const auto& s:Q){
            G g=copy(s,n);assert(g.check());
            near+=g.near;
            S h=g.triples();
            auto prev=signatures.find(h);
            if(prev!=signatures.end()&&prev->second!=s){cerr<<"COLLISION "<<n<<" "<<r<<endl;print(s,n);print(prev->second,n);exit(42);}
            signatures.emplace(move(h),s);
            if(r<maxr){
                int a=g.N,b=a+1;
                for(int j=0;j<g.es;j++)for(int l=0;l<g.es;l++)if(j!=l){
                    auto [x,y]=g.e[j];auto [z,w]=g.e[l];
                    if(g.pi[y]==2||g.pi[w]==2)continue; // source/final children must be tree/leaf
                    if(z==g.root){} // z is grandparent, not parent, of new reticulation.
                    if(w==x || w==y || (g.D[w]>>x&1) || (g.D[w]>>y&1))continue; // cycle or shortcut
                    // If x can reach z, not necessarily a shortcut (its x->z
                    // paths may all traverse y). Check after insertion.
                    G h(n,a+2);
                    for(int i=0;i<g.es;i++)if(i!=j&&i!=l)h.add(g.e[i].first,g.e[i].second);
                    h.add(x,a);h.add(a,y);h.add(z,b);h.add(b,w);h.add(a,b);
                    if(h.check(false))nxt.insert(move(h.canon));
                }
            }
            if((++processed%100000)==0)dbg<<"r="<<r<<" checked="<<processed<<" next="<<nxt.size()<<endl;
        }
        cout<<"n="<<n<<" r="<<r<<" count="<<Q.size()<<" near="<<near<<" next="<<nxt.size()<<endl;
        Q=move(nxt);
    }
}
int main(int argc,char**argv){assert(argc==3);run(atoi(argv[1]),atoi(argv[2]));}
