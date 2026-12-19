from pathlib import Path
base=Path('seek.cpp').read_text()
base=base.replace('mpz_class center,candidate,nminus,res,base=2;',Path('model.inc').read_text())
base=base.replace('   if((chosen++%128)==0&&elapsed()>=limit)break;', '   chosen++; meritprob+=expectancy(i); ++Nsample;')
base=base[:base.index('   center=start+i*A;')] + base[base.index('  }\n  prptime+='):]
base=base.replace('  if(block%4==0||block+1==stopblocks||elapsed()>=limit){', '''  if(block+1==stopblocks||elapsed()>=limit){
   cout<<"PASS "<<Q<<" "<<fixed<<setprecision(2)<<Lactual<<" "<<cut<<" "<<chosen<<" "<<(block+1)*B<<scientific<<" p "<<prob<<" mean "<<meritprob/Nsample<<" hits "<<meritprob<<" sieve "<<sievetime<<endl;''')
Path('model.cpp').write_text(base)
