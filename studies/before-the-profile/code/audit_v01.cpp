// Exhaustive, labelled-cube cross-check. C++17, with GCC or Clang.
// Bit 1 means that an edge points to its endpoint with coordinate 1.
// Store the lower facet, upper facet, and then the vertical edges.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <map>
#include <vector>
#ifdef NDEBUG
#error "Run with assertions enabled."
#endif
using namespace std;
using U = uint32_t;
int pc(U x) { return __builtin_popcount(x); }
int ctz(U x) { assert(x); return __builtin_ctz(x); }
int edges(int d) { return d ? d*(1<<(d-1)) : 0; }
int index_of(int d,int x,int i) {
    if (i==d-1) return 2*edges(d-1)+(x&((1<<i)-1));
    return ((x>>(d-1))&1)*edges(d-1)+index_of(d-1,x,i);
}
struct Face {
    int free,base,dim;
    vector<int> vertices;
    vector<U> axes;
};
struct Cube {
    int n,m;
    U bit[16][4]{};
    int direction[32]{};
    vector<Face> faces;
    explicit Cube(int d):n(d),m(1<<d) {
        for(int x=0;x<m;++x) for(int i=0;i<n;++i) {
            int idx=index_of(n,x,i);
            bit[x][i]=U(1)<<idx; direction[idx]=i;
        }
        for(int f=0;f<m;++f) for(int b=0;b<m;++b) if(!(f&b)) {
            Face a{f,b,pc(f),{},{}};
            for(int x=0;x<m;++x) if((x&~f)==b) a.vertices.push_back(x);
            for(int i=0;i<n;++i) if((f>>i)&1) {
                U mask=0;
                for(int x:a.vertices) mask|=bit[x][i];
                a.axes.push_back(mask);
            }
            faces.push_back(a);
        }
    }
    void outmap(U code,int out[]) const {
        for(int x=0;x<m;++x) {
            out[x]=x;
            for(int i=0;i<n;++i) if(code&bit[x][i]) out[x]^=1<<i;
        }
    }
    // Returns one sink per face in fixed order. The oriented edges
    // are tested directly, without using the reconstruction theorem.
    vector<int> all_sinks(U code) const {
        int out[16]; outmap(code,out);
        vector<int> result;
        for(auto& a:faces) {
            int sink=-1;
            for(int x:a.vertices) if(!(out[x]&a.free)) {
                assert(sink==-1); sink=x;
            }
            assert(sink!=-1);
            result.push_back(sink);
        }
        return result;
    }
};
// For any crossing face, the two facet sinks are its only candidate
// sinks. Exactly one survives iff both bridge bits have the same value.
vector<U> generate(int d) {
    if(d==1) return {0,1};
    Cube b(d-1);
    auto lower=generate(d-1);
    vector<vector<int>> sinks;
    for(U c:lower) sinks.push_back(b.all_sinks(c));
    int k=edges(d-1);
    vector<U> result;
    for(unsigned i=0;i<lower.size();++i) for(unsigned j=0;j<lower.size();++j) {
        int partner[8]={};
        for(unsigned t=0;t<b.faces.size();++t) {
            int a=sinks[i][t], y=sinks[j][t];
            if(a!=y) partner[a]|=1<<y;
        }
        for(int h=0;h<(1<<b.m);++h) {
            bool good=true;
            for(int x=0;x<b.m;++x) {
                int opposite=((h>>x)&1) ? ~h : h;
                if(partner[x]&opposite){good=false;break;}
            }
            if(good) result.push_back(lower[i]|(lower[j]<<k)|(U(h)<<(2*k)));
        }
    }
    return result;
}
struct Record {
    uint64_t squares;
    U code;
    int source,bad;
    bool cyclic;
};
Record inspect(const Cube& c,U code) {
    int out[16]; c.outmap(code,out);
    int src=-1, bad=0;
    for(int x=0;x<c.m;++x) if(out[x]==c.m-1) {assert(src==-1);src=x;}
    assert(src>=0);
    uint64_t key=0;
    for(auto& a:c.faces) if(a.dim>=2) {
        int sink=-1;
        for(int x:a.vertices) if(!(out[x]&a.free)) {
            assert(sink==-1); sink=x;
        }
        assert(sink!=-1);
        if(a.dim==2) for(int t=a.free;t;t&=t-1)
            key=2*key+((sink>>ctz(t))&1);
        bool comb=false;
        for(U mask:a.axes) if(!(mask&code)||!(mask&~code)) {comb=true;break;}
        if(!comb) bad=max(bad,a.dim);
    }
    assert(bad!=2);
    // Iteratively delete sinks to test acyclicity.
    U live=(U(1)<<c.m)-1;
    U adj[16]={};
    for(int x=0;x<c.m;++x) for(int j=out[x];j;j&=j-1)
        adj[x]|=U(1)<<(x^(j&-j));
    for(;;) {
        U last=live;
        for(U t=live;t;t&=t-1) if(!(adj[ctz(t)]&live)) live^=(t&-t);
        if(last==live) break;
    }
    return {key,code,src,bad,live!=0};
}
// For a task label, compare all adaptive decision trees via a tiny
// subset DP and all fixed post-data batches by direct enumeration.
struct Task {
    int k;
    U cuts[4]{};
    int answers[5]{};
    int memo[32]{};
    bool constant(U active) const {
        for(U a=active;a;a&=a-1)
            if(answers[ctz(a)]!=answers[ctz(active)]) return false;
        return true;
    }
    int depth(U active) {
        if(constant(active)) return 0;
        if(memo[active]) return memo[active];
        int result=99;
        for(int h=0;h<k;++h) {
            U l=active&cuts[h], r=active^l;
            if(l&&r) result=min(result,1+max(depth(l),depth(r)));
        }
        return memo[active]=result;
    }
    int batch(int size) const {
        int best=99;
        for(int mask=0;mask<(1<<k);++mask) {
            bool ok=true;
            for(int i=0;i<size;++i) for(int j=0;j<i;++j) if(answers[i]!=answers[j]) {
                bool split=false;
                for(int h=0;h<k;++h) if((mask>>h)&1)
                    split|=(((cuts[h]>>i)^(cuts[h]>>j))&1);
                if(!split) ok=false;
            }
            if(ok) best=min(best,pc(mask));
        }
        return best;
    }
};
void audit(int n) {
    auto codes=generate(n);
    Cube c(n);
    vector<Record> a; a.reserve(codes.size());
    for(U code:codes) a.push_back(inspect(c,code));
    sort(a.begin(),a.end(),[](auto& x, auto& y){return x.squares<y.squares;});
    map<array<int,5>,long long> histogram;
    int groups=0, mixed[5]{}, maxbatch[5]{}, maxdepth[5]{}, yes[5]{};
    U sensitive[5]{};
    for(size_t p=0,q;p<a.size();p=q) {
        for(q=p+1;q<a.size()&&a[q].squares==a[p].squares;++q){}
        int size=int(q-p);
        assert(size<=n+1);
        ++groups;
        U varied=0, sources=0;
        int neighbors[5]={}, count=0;
        auto at=[&](int j)->const Record& {return a[p+j];};
        for(int i=0;i<size;++i) {
            varied|=at(i).code^at(0).code;
            assert(!(sources&(U(1)<<at(i).source)));
            sources|=U(1)<<at(i).source;
            assert(at(i).cyclic==at(0).cyclic);
            for(int j=0;j<i;++j) {
                int dist=pc(at(i).code^at(j).code);
                assert(dist==pc(at(i).source^at(j).source));
                if(dist==1) {
                    neighbors[i]|=1<<j;neighbors[j]|=1<<i; ++count;
                }
            }
        }
        assert(count==size-1 && pc(varied)==size-1);
        U axes=0;
        for(U t=varied;t;t&=t-1) axes|=1u<<c.direction[ctz(t)];
        assert(pc(axes)==pc(varied));
        auto connected=[&](U s) {
            if(!s) return true;
            U reached=s&-s;
            for(int j=0;j<size;++j) for(U v=reached;v;v&=v-1)
                reached|=s&neighbors[ctz(v)];
            return reached==s;
        };
        U all=(U(1)<<size)-1;
        assert(connected(all));
        for(int r=0;r<=n;++r) if(r==0||r>=3) {
            Task t{}; U good=0;
            for(int i=0;i<size;++i) {
                t.answers[i]=r ? (at(i).bad<r) : i;
                if(r&&t.answers[i]) good|=1u<<i;
            }
            assert(connected(good));
            yes[r]+=pc(good);
            if(r==n && good && good!=all) {
                assert(pc(all^good)==1);
                assert(pc(neighbors[ctz(all^good)])==1);
            }
            for(U v=varied;v;v&=v-1) {
                for(int i=0;i<size;++i) if(at(i).code&(v&-v)) t.cuts[t.k]|=U(1)<<i;
                ++t.k;
            }
            int boundary=0;
            for(int i=0;i<size;++i) for(int j=0;j<i;++j)
                if(((neighbors[i]>>j)&1)&&t.answers[i]!=t.answers[j]) {
                    ++boundary;
                    sensitive[r]|=at(i).code^at(j).code;
                }
            int batch=t.batch(size), depth=t.depth(all);
            assert(batch==boundary && depth<=batch && batch<=(r?n-r+1:n));
            mixed[r]+=(batch>0);
            maxbatch[r]=max(batch,maxbatch[r]);maxdepth[r]=max(depth,maxdepth[r]);
            ++histogram[{r,size,pc(good),batch,depth}];
        }
    }
    for(int r=0;r<=n;++r) if(r==0||r>=3) {
        assert(maxdepth[r]==(r?n-r+1:n) && maxbatch[r]==maxdepth[r]);
        assert(pc(sensitive[r])==edges(n));
        cerr<<"n="<<n<<" r="<<r<<" USOs="<<a.size()<<" profiles="<<groups
            <<" yes="<<yes[r]<<" mixed="<<mixed[r]<<" max_batch="<<maxbatch[r]
            <<" max_depth="<<maxdepth[r]<<" sensitive="<<pc(sensitive[r])<<"\n";
    }
    for(auto& x:histogram) {
        cout<<n;
        for(int j:x.first) cout<<","<<j;
        cout<<","<<x.second<<"\n";
    }
}
#ifndef CENSUS_WITHOUT_MAIN
int main() {
    cout<<"n,r_or_zero_for_reconstruction,completions,positive_roots,batch,adaptive,profiles\n";
    for(int n=2;n<=4;++n) audit(n);
}
#endif
