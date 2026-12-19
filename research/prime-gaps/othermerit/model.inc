// Model the closest-prime pair across zero, conditional on the survivors for one t.
// Outcomes inside the known interval are independent Bernoulli(p); outside the
// first unknown distance has an exponential tail. Scores are not prime proofs.
double Lactual=log(start.get_d()), delta=1;
for(int q:ps)delta*=1.-1./q;
double prob=1/(Lactual*delta);
double T=42.55*Lactual;
vector<double> remain(n+1,1);
for(int j=1;j<=n;j++)remain[j]=remain[j-1]*(1-prob);
long double meritprob=0;
long Nsample=0;
auto expectancy=[&](int t){
 int left[4096],right[4096],nl=0,nr=0;
 for(int i=mid-1;i>=0;i--)if(t<0||!(bits[(i>>3)*B+t]&(1<<(i&7))))left[nl++]=-xs[i];
 for(int i=mid;i<n;i++)if(t<0||!(bits[(i>>3)*B+t]&(1<<(i&7))))right[nr++]=xs[i];
 double total=remain[nl+nr];
 // Count nearest-left cases inside W, with the right arbitrary.
 for(int j=0,k=nr;j<nl;j++){
  double wanted=T-left[j];
  while(k>0&&right[k-1]>=wanted)--k;
  total+=prob*remain[j+k]*exp(-max(0.,wanted-W)/Lactual);
 }
 // Count cases with left outside W, right inside W.
 for(int j=0;j<nr;j++){
  total+=prob*remain[nl+j]*exp(-max(0.,T-right[j]-W)/Lactual);
 }
 return total;
};
