#define main original_main
#include "fs_fast.cpp"
#undef main

using NetSet=unordered_set<S>;
int n;
int triIndex[8][8][8];
void init(int N){n=N;int i=0;for(int a=0;a<n;a++)for(int b=a+1;b<n;b++)for(int c=b+1;c<n;c++){int ls[]={a,b,c};for(int j:ls)for(int k:ls)for(int l:ls)if(j!=k&&j!=l&&k!=l){int q=(l==c?1:(l==b?2:4));triIndex[j][k][l]=i*8+q;}i++;}}
NetSet step(const NetSet& Q,int n){
    NetSet nxt;
    for(const auto& s:Q){
        G g=copy(s,n);assert(g.check());
        int a=g.N,b=a+1;
        for(int j=0;j<g.es;j++)for(int l=0;l<g.es;l++)if(j!=l){
            auto [x,y]=g.e[j];auto [z,w]=g.e[l];
            if(g.pi[y]==2||g.pi[w]==2)continue;
            if(w==x || w==y || (g.D[w]>>x&1) || (g.D[w]>>y&1))continue;
            G h(n,a+2);
            for(int i=0;i<g.es;i++)if(i!=j&&i!=l)h.add(g.e[i].first,g.e[i].second);
            h.add(x,a);h.add(a,y);h.add(z,b);h.add(b,w);h.add(a,b);
            if(h.check(false))nxt.insert(move(h.canon));
        }
    }
    return nxt;
}
NetSet basal(int n){
    NetSet Q;
    for(auto t:trees((1<<n)-1)){G g(n,n);addtree(g,t);assert(g.check());Q.insert(g.canon);}
    return Q;
}
S restrict_(S const&s,int x){
    S out;int i=0;for(int a=0;a<n;a++)for(int b=a+1;b<n;b++)for(int c=b+1;c<n;c++){
        if(a!=x&&b!=x&&c!=x)out.push_back(s[i]);i++;}
    return out;
}

int main(int argc,char**argv){
    assert(argc==2); init(atoi(argv[1]));
    long networks=0,real=0,fakes=0,nonSingletonFakes=0, avoidVisibility=0, nondominated=0, newReject=0;
    for(NetSet Q=basal(n);!Q.empty();Q=step(Q,n)){
        for(auto &g:Q){
            G h=copy(g,n);assert(h.check()); networks++;
            auto s=h.triples();
            auto H=[&](int a,int b,int c){int k=triIndex[a][b][c];return bool(s[k/8]&(k%8));};
            for(int a=0;a<n;a++)for(int b=0;b<n;b++)if(a!=b){
                int pa=h.p[a][0],pb=h.p[b][0];
                bool truepair=h.pi[pb]==2&&(h.p[pb][0]==pa||h.p[pb][1]==pa);
                int other=truepair?h.p[pb][h.p[pb][0]==pa?1:0]:-1;
                int Vmask=0;
                if(truepair){
                    int seen=(1<<other);vector<int> stack{h.root};
                    while(!stack.empty()){int x=stack.back();stack.pop_back();if(seen>>x&1)continue;seen|=1<<x;
                        for(int i=0;i<h.ci[x];i++)stack.push_back(h.c[x][i]);}
                    Vmask=((1<<n)-1)&~seen;
                }
                vector<int> T;
                bool fit=true;
                for(int x=0;x<n;x++)if(x!=a&&x!=b){fit&=H(a,b,x);T.push_back(x);}
                for(int x:T)for(int y:T)if(x!=y) fit&=(!H(a,x,y)||H(b,x,y))&&(!H(x,y,a)||H(x,y,b));
                if(truepair) assert(fit);
                if(!fit)continue;
                int tested=0;
                bool foundTrue=false;
                for(int c:T){
                    vector<int> W{c},O;
                    int wm=1<<c;
                    for(int x:T)if(x!=c){if(!H(b,c,x)){W.push_back(x);wm|=1<<x;}else O.push_back(x);}
                    if(tested>>c&1) continue; 
                    bool pass=true;
                    for(int v:W){
                        pass&=H(b,v,a)&&!H(a,v,b);
                        for(int x:O)pass&=H(b,v,x)&&(H(v,x,a)==H(b,x,a));
                        for(int w:W)if(w!=v)pass&=!H(b,v,w);
                        for(int x:O)for(int y:O)if(x!=y&&H(b,x,y)&&!H(a,x,y))pass&=H(v,x,y);
                        for(int x=0;x<n;x++)for(int y=x+1;y<n;y++)if(x!=b&&y!=b&&x!=v&&y!=v)pass&=!H(x,y,v)||H(x,y,b);
                    }
                    if(!pass) continue;
                    tested|=wm;
                    bool passesNew=true;
                    for(int c:W)for(int x:O)passesNew&=!H(b,x,c)||H(a,x,b);
                    if(truepair){assert(passesNew);assert(wm==Vmask);foundTrue=true;real++;}
                    else{
                        bool first=fakes==0 || (W.size()>1&&nonSingletonFakes==0);
                        fakes++;if(W.size()>1)nonSingletonFakes++;
                        assert(h.pi[pb]!=2);
                        int lv=h.c[pb][0]==b?h.c[pb][1]:h.c[pb][0];
                        assert(h.pi[lv]==2 && h.pi[h.p[pb][0]]==2);
                        assert(!(h.D[lv]>>a&1) && (h.D[lv]&wm)==wm);
                        int seen=1<<lv; vector<int> stack{h.root};
                        while(!stack.empty()){int x=stack.back();stack.pop_back();if(seen>>x&1)continue;seen|=1<<x;for(int i=0;i<h.ci[x];i++)stack.push_back(h.c[x][i]);}
                        int lvis=((1<<n)-1)&~seen;
                        assert(wm==lvis);
                        int up=h.p[pb][0];
                        int aParent=h.p[a][0];
                        int u=h.p[up][0]==aParent?h.p[up][1]:h.p[up][0];
                        assert(h.p[up][0]==aParent||h.p[up][1]==aParent);
                        int q=h.p[lv][0]==pb?h.p[lv][1]:h.p[lv][0];
                        int scr=1<<u;vector<int> T0{h.root};
                        while(!T0.empty()){int x=T0.back();T0.pop_back();if(scr>>x&1)continue;scr|=1<<x;for(int j=0;j<h.ci[x];j++)T0.push_back(h.c[x][j]);}
                        bool notdom=scr>>q&1;
                        nondominated+=notdom;
                        newReject+=!passesNew;
                        if(notdom)assert(!passesNew);
                        if(first){
                            cerr<<"first obstruction, n="<<n<<", a="<<a<<", b="<<b<<", W:";
                            for(int w:W)cerr<<" "<<w;
                            cerr<<"\n";print(g,n);
                        }
                    }
                }
                if(truepair)assert(foundTrue);
            }
        }
    }
    cout<<"n="<<n<<" networks="<<networks<<" true records="<<real<<" false records="<<fakes<<" nonsingleton false records="<<nonSingletonFakes<<" avoidVisibility="<<avoidVisibility<<" nondominated="<<nondominated<<" rejected-by-new-implication="<<newReject<<"\n";
}
