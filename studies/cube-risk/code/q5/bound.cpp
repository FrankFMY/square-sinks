// Verify an upper bound on A*a + B*b + C*c + D*j for every omission
// pattern of m edges in Q5. At m=29 collect the whole superlevel set
// instead. Only degree >= 2 vertices need to be assigned.
#include <algorithm>
#include <cassert>
#include <climits>
#include <set>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <fstream>
#include <iostream>
using namespace std;
using U = uint32_t;
using Stats = array<int,4>;
set<Stats> tight;
constexpr int K = 5;
constexpr int cap[] = {0,0,0,4,10,24};
int m,A,B,C,D,target, mu[K];
int pc[32], nb[32], loss[32][32], local[6], fee[32][32], score[32][32];
U adj[32], vertices[32][32], H;
int order[32], r[32], back[32], h;
long long nodes=0, leaves=0;
struct Choice {int bits, cost, value; U outside;};
Choice choices[32][32];

void prepare(){
    for(int u=0;u<32;u++){
        pc[u]=__builtin_popcount(u);
        for(int i=1;i<32;i*=2) adj[u]|=1u<<(u^i);
        for(int mask=0;mask<32;mask++)
            for(int t=mask;t;t&=t-1) vertices[u][mask]|=1u<<(u^(t&-t));
    }
    for(int d=0;d<=5;d++) local[d]=A*d*(d-1)/2+B*d*(d-1)*(d-2)/6;
    for(int a=0;a<32;a++) for(int b=0;b<32;b++){
        int d=pc[b], k=pc[a&b];
        fee[a][b]=2*d-k;
        score[a][b]=local[d]+(C+D)*cap[d]*k;
        if(k && pc[a]>=2 && pc[b]>=2){
            int x=pc[a]-1, y=pc[b]-1;
            int both=(x+y-2)*(x*y-2*(k-1));
            loss[a][b]=(C+D)*(cap[x+1]+cap[y+1]-both);
            assert(loss[a][b]>=0);
        }
    }
}

// Direct ordered pattern counts at surviving leaves. Low-degree vertices
// have no usable continuation and may be represented by an empty mask.
Stats exact(){
    int a=0, b=0, c=0, j=0;
    for(int u=0;u<32;u++){
        int x=nb[u];
        int d=pc[x];
        a+=d*(d-1)/2;
        b+=d*(d-1)*(d-2)/6;
        if(pc[x]<3) continue;
        for(int t=x;t;t&=t-1){
            int i=t&-t, y=u^i;
            for(int a=nb[y]&~i;a;a&=a-1){
                int k=a&-a, z=y^k, pool=x&~(i|k);
                c+=pc[pool]*(pc[pool]-1);
                for(int t3=nb[z]&~(i|k);t3;t3&=t3-1){
                    int n=pc[pool&~(t3&-t3)];
                    j+=n*(n-1);
                }
            }
        }
    }
    return {a,b,c,j};
}

void dfs(int ix,U used,int budget,int val){
    ++nodes;
    if(ix==h){
        ++leaves;
        auto s=exact();
        int v=A*s[0]+B*s[1]+C*s[2]+D*s[3];
        if(v>=target) tight.insert(s);
        assert(v<=val);
        if(m<29 && v>target){
            cerr<<"bound failed for m="<<m<<" score="<<v<<" target="<<target<<'\n';
            exit(1);
        }
        return;
    }
    int up[K], first[K]={}, len=0, mincost=0, firstcost=0;
    for(int p=0;p<K;p++) up[p]=val+mu[p]*budget;
    for(int w=ix;w<h;w++){
        int u=order[w], R=r[u], b=0, req=0, blocked=0;
        // Only neighbors before the current depth have been assigned.
        for(int t=back[w];t;t&=t-1){
            int i=t&-t, x=nb[u^i];
            if(x){b|=i;req|=x&i;}
        }
        for(int t=31^R;t;t&=t-1){
            int i=t&-t;
            if((used>>(u^i))&1) blocked|=i;
        }
        int allowed=31^(blocked|b), top[K], lo=100;
        fill(top,top+K,INT_MIN);
        for(int t=allowed;;t=(t-1)&allowed){
            int x=t|req, cost=fee[R][x];
            if(pc[x]>=2 && cost<=budget){
                int sc=score[R][x];
                for(int a=req;a;a&=a-1) sc-=loss[x][nb[u^(a&-a)]];
                lo=min(lo,cost);
                for(int p=0;p<K;p++) top[p]=max(top[p],sc-cost*mu[p]);
                if(w==ix) choices[ix][len++]={x,cost,sc,vertices[u][x]&~H};
            }
            if(!t) break;
        }
        mincost+=lo;
        if(mincost>budget) return;
        for(int p=0;p<K;p++) up[p]+=top[p];
        if(w==ix){copy(top,top+K,first);firstcost=lo;}
    }
    for(int p=0;p<K;p++) if(up[p]<target) return;
    int u=order[ix];
    for(int j=0;j<len;j++){
        auto item=choices[ix][j];
        if(mincost-firstcost+item.cost>budget) continue;
        bool skip=false;
        for(int p=0;p<K;p++)
            if(up[p]-first[p]+item.value-item.cost*mu[p]<target) skip=true;
        if(skip) continue;
        nb[u]=item.bits;
        dfs(ix+1,used|item.outside,budget-item.cost,val+item.value);
    }
    nb[u]=0;
}

int main(int argc,char **argv){
    if(argc!=2 || !(cin>>m>>A>>B>>C>>D>>target)) return 2;
    // Keep every score, charge and intermediate sum well inside int32.
    if(m<4 || m>29 || A<0 || A>22000 || B< -15000 || B>0 ||
       C<0 || D<0 || C+D>1600 || target<0 || target>2000000) return 2;
    prepare();
    int table[27][6];
    for(int q=0;q<=26;q++) for(int k=0;k<=5;k++){
        int best=INT_MIN;
        for(int d=2;d<=5;d++){
            int l=min(d,k);
            best=max(best,local[d]+(C+D)*(l*cap[d]-q*(2*d-l)));
        }
        table[q][k]=best;
    }
    ifstream in(argv[1],ios::binary);
    int cores=0;
    while(in.read(reinterpret_cast<char*>(&H),sizeof(H))){
        ++cores;
        h=__builtin_popcount(H);
        if(h>m) continue;
        int R[6]={};
        for(U t=H;t;t&=t-1) R[__builtin_popcount(adj[__builtin_ctz(t)]&H)]++;
        int minbound=INT_MAX,opt=0;
        for(int q=0;q<=26;q++){
            int bound=2*m*q*(C+D);
            for(int k=0;k<=5;k++) bound+=R[k]*table[q][k];
            if(bound<minbound){minbound=bound;opt=q;}
            if(bound<target) break;
        }
        if(minbound<target) continue;
        const int offset[K]={0,-3,3,-7,8};
        for(int j=0;j<K;j++) mu[j]=max(0,opt+offset[j])*(C+D);
        U past=0;
        for(U t=H;t;t&=t-1){
            int u=__builtin_ctz(t);
            r[u]=0;
            for(int j=1;j<=16;j*=2) if(H>>(u^j)&1) r[u]|=j;
        }
        // A fixed high-degree-first order, favoring previously seen neighbors.
        for(int ix=0;ix<h;ix++){
            int best=-1,x=0;
            for(U t=H^past;t;t&=t-1){
                int u=__builtin_ctz(t);
                int pp=4*pc[r[u]]+6*__builtin_popcount(past&adj[u]);
                if(pp>best){best=pp;x=u;}
            }
            order[ix]=x;back[ix]=0;
            for(int j=1;j<=16;j*=2) if(past>>(x^j)&1) back[ix]|=j;
            past|=1u<<x;
        }
        dfs(0,0,2*m,0);
    }
    if(cores!=1228158 || !in.eof() || in.gcount()!=0) return 2;
    cout<<m<<","<<cores<<","<<nodes<<","<<leaves<<","<<target<<"\n";
    for(auto g:tight) cout<<g[0]<<","<<g[1]<<","<<g[2]<<","<<g[3]<<"\n";
}
