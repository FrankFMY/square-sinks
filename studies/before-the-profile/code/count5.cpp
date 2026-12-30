// Enumerate the five omitted undirected edges of Q5. All 24,040,016 choices.
// NB[v] is the bitmask of omitted directions at v. Edge IDs use increasing
// lower endpoint and, within it, increasing one-hot direction.
#include <array>
#include <cassert>
#include <cstdio>
#ifdef NDEBUG
#error Enable assertions
#endif
using namespace std;
struct Edge {int u, bit, v;};
Edge edges[80];
int nb[32]{}, weight[32]{};
long long counts[11][11][121]{};
array<int,5> choice;
int largest=0;

void visit() {
    int a=0, b=0, c=0;
    for(int k:choice) {
        auto [u,bit,v]=edges[k];
        int x=weight[nb[u]]-1, y=weight[nb[v]]-1;
        a+=x+y;
        b+=x*(x-1)+y*(y-1);
        // Order two other spokes at u, then extend the bridge uv at v.
        // Remove all triples that repeat an axis. Include both roles of uv.
        int shared=weight[nb[u]&nb[v]]-1;
        if(x>=2) c+=x*(x-1)*y-2*shared*(x-1);
        if(y>=2) c+=y*(y-1)*x-2*shared*(y-1);
    }
    assert(a%2==0 && b%6==0);
    a/=2;
    b/=6;
    assert(0<=a && a<=10 && 0<=b && b<=10 && 0<=c && c<=120);
    const int score=12*a-5*b+c;
    assert(score<=70);
    if(score>largest) largest=score;
    ++counts[a][b][c];
}
void walk(int depth,int start) {
    if(depth==5) {
        visit();
        return;
    }
    for(int j=start;j<=80-(5-depth);++j) {
        auto [u,i,v]=edges[j];
        nb[u]^=i;
        nb[v]^=i;
        choice[depth]=j;
        walk(depth+1,j+1);
        nb[u]^=i;
        nb[v]^=i;
    }
}
int main() {
    int num=0;
    for(int v=0;v<32;++v) {
        weight[v]=__builtin_popcount(v);
        for(int i=1;i<32;i<<=1) if(!(v&i)) edges[num++]={v,i,v+i};
    }
    assert(num==80);
    walk(0,0);
    puts("incident_pairs,three_stars,ordered_extensions,score,masks");
    long long total=0;
    for(int a=0;a<11;++a)for(int b=0;b<11;++b)for(int c=0;c<=120;++c) {
        if(auto f=counts[a][b][c]) {
            printf("%d,%d,%d,%d,%lld\n",a,b,c,12*a-5*b+c,f);
            total+=f;
        }
    }
    assert(largest==70 && total==24040016);
}
