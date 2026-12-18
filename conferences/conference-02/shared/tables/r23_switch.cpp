// C++17 -O3 -march=native without -DNDEBUG.
// gzip -dc h4_witness.csv.gz | ./switch
// Input SHA256 (before decompression)
// 5d36c8ec6e9d29ee9dcfcb4adb14e9440cac41cecfec0e2158f9123b9f80f455
// https://github.com/pruzze/bounded-gaps-witnesses/tree/e04144013918630e5663f4cc17c5c87851d89d37/kapila_h2_h5/data
#include <algorithm>
#include <cassert>
#include <cstdio>
#include <vector>
#include <cstdint>
using namespace std;
#ifdef NDEBUG
#error assertions required
#endif
constexpr int xmin=-37934836,xmax=44318042,n=(xmax-xmin)/2+1,limit=650000,D=82099816,K=5089150;
int a[limit],old[limit],owner[n],hits[n],possible[n],vis;
alignas(64) uint8_t alive[n],w[limit];
vector<int> pr;
struct Edge{int p;vector<int> pts;int mark=0;};
vector<Edge> edges(1);
bool add(int i){
 if(edges[i].mark==vis)return false;
 edges[i].mark=vis;
 for(int j:edges[i].pts)if(!owner[j]){owner[j]=i;return true;}
 for(int j:edges[i].pts)if(add(owner[j])){owner[j]=i;return true;}
 return false;
}
int main(){
 vector<bool> composite(K+1);
 for(int p=2;p*p<=K;p++)if(!composite[p])for(int j=p*p;j<=K;j+=p)composite[j]=true;
 char buf[200];assert(fgets(buf,sizeof(buf),stdin));
 for(int p=2;p<=K;p++)if(!composite[p]){
  int q,r;
  assert(scanf("%d,%d",&q,&r)==2&&p==q&&0<=r&&r<p);
  if(p==2){assert(r==1);continue;}
  if(p==3)assert(r==0);
  int i=(r-xmin)%p; if(i%2)i+=p;i/=2;
  if(p>=130000&&p<=limit){pr.push_back(p);a[p]=i;}
  for(int j=i;j<n;j+=p)hits[j]++;
 }
 vector<int> t;
 for(int j=0;j<n;j++)if(!hits[j])alive[j]=1,t.push_back(xmin+2*j);
 assert(t.size()==K);
 int gain=0,shared=0,changes=0,nopts=0,paid=0;
 for(int q:pr){
  int z=a[q];
  for(int j=z;j<n;j+=q)old[q]+=hits[j]==1;
  // Each q-column has <=317 entries and each triple loses one to 3.
  assert((n+q-1)/q<=317);
  fill_n(w,q,0);
  int i=0;
  for(;i+q<=n;i+=q)for(int j=0;j<q;j++)w[j]+=alive[i+j];
  for(int j=0;j<n-i;j++)w[j]+=alive[i+j];
  assert(!w[z]);
  int start=edges.size(),num=0;
  for(int r=0;r<q;r++)if(r!=z&&w[r]<=old[q]+1){
   num++;
   if(old[q]){
    edges.push_back({q,{}});
    for(int j=r;j<n;j+=q)if(alive[j]&&2*j<=D&&2*(n-1-j)<=D)edges.back().pts.push_back(j);
   }
  }
  if(!num)continue;
  changes++; nopts+=num;
  for(int j=z;j<n;j+=q)possible[j]++;
  if(old[q]){
   paid++;
   int target=old[q];
   for(int i=start;i<(int)edges.size();i++)
    for(int j=0;j<target;j++){vis++;if(!add(i)){target=j;break;}}
  }
 }
 // Check the final packing from scratch. No old point contributes twice.
 vector<int> assigned(edges.size(),0),cost(old,old+limit);
 for(int j=0;j<n;j++){
  if(hits[j]>=2&&possible[j]==hits[j])shared++;
  if(owner[j]){
   auto &v=edges.at(owner[j]).pts;
   assert(binary_search(v.begin(),v.end(),j));
   assigned[owner[j]]++;
  }
 }
 for(size_t i=1;i<edges.size();i++){
  int p=edges[i].p;
  cost[p]=min(cost[p],assigned[i]);
 }
 for(int q:pr)gain+=old[q]-cost[q];
 int cut=shared+gain+1949;
 printf("moduli %zu movable %d options %d paying %d paid choices %zu\n",pr.size(),changes,nopts,paid,edges.size()-1);
 printf("single %d shared %d cut %d\n",gain,shared,cut);
 // Count the pairs among original points beyond D after arbitrary deletions.
 int m=0;
 while(t[m]+D<t.back())m++;
 vector<long long> L(K+1),R(K+1);
 for(int j=0;j<m;j++)L[j+1]=L[j]+(t.end()-upper_bound(t.begin(),t.end(),t[j]+D));
 assert(m>cut&&2*cut<K);
 for(int j=0;j<cut;j++)R[j+1]=R[j]+(lower_bound(t.begin(),t.end(),t[K-j-1]-D)-t.begin());
 long long ans=L[m];int idx=0;
 for(int i=0;i<=cut;i++){
  int j=cut-i;
  if(i&&j)assert(t[K-j]-t[i-1]>D);
  long long val=L[m]-L[i]-R[j]+1LL*i*j;
  if(val<ans)ans=val,idx=i;
 }
 printf("original %lld best %lld remove %d %d\n",L[m],ans,idx,cut-idx);
}
