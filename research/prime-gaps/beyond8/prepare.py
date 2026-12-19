"""Generate a 379# beam search and a cost-sensitive covariance scorer."""
from pathlib import Path
import sys

root = Path(sys.argv[1])
def edit(src, replacements):
    code = (root/src).read_text()
    for old, new in replacements:
        if code.count(old) != 1:
            raise ValueError(old)
        code = code.replace(old,new)
    (Path('build')/Path(src).name).write_text(code)

edit('wheel5/base.h',[
    ('12000','14400'),
    ('14016','16128'),
    ('317,331','317,331,337,347,349,353,359,367,373,379'),
    ('q=337','q=383'),
    ('2500000000.+(i+.5)*200000000.','1.+(i+.5)*110100480.'),
    ('2.7477813854449926','2.3263478740408408'),
    ('.94+.58*c/1030.','1.82+.555*c/1098.'),
])

edit('wheel5/optimize.cpp',[
    ('reduce(pairs,24);','''reduce(pairs,32);
   vector<Candidate> triples;
   for(auto& pair:pairs)for(auto& single:singles){
     auto r=pair.r;
     bool disjoint=true;
     for(int i=4;i<k;i++)if(single.r[i]!=base[i]){
       disjoint=(r[i]==base[i]);
       r[i]=single.r[i];
     }
     if(disjoint)triples.push_back({r,score(r)});
   }
   reduce(triples,24);
   groups.insert(groups.end(),triples.begin(),triples.end());'''),
    ('reduce(groups,1000)','reduce(groups,600)'),
    ('dx=-900;dx<=900;dx+=60','dx=-1350;dx<=1350;dx+=90'),
    ('best-59;dx<=best+59;dx++','best-80;dx<=best+80;dx+=10'),
])

edit('shape6/evaluate.cpp',[
    ('q=367','q=383'),
    ('3000000000.+(z+.5)*200000000.','1.+(z+.5)*110100480.'),
    ('int low=floor(mean-3.7*sd),high=floor(mean-1.65*sd);','int low=floor(mean-2.7*sd),high=floor(mean-1.95*sd);'),
    ('row width offsets mean sd raw cutoff fraction kept predicted rate','row width offsets mean sd raw cutoff fraction kept predicted expected_screens'),
    ('if(h/cost>best){best=h/cost;hit=h;cut=v;frac=s;}','''cout<<row+1<<' '<<n<<' '<<c<<' '<<mean<<' '<<sd<<' '<<total<<' '<<v<<' '<<s<<' '<<h/total<<' '<<h<<' '<<s*screens<<'\\n';'''),
    ("cout<<++row<<' '<<n<<' '<<c<<' '<<mean<<' '<<sd<<' '<<total<<' '<<cut<<' '<<frac<<' '<<hit/total<<' '<<hit<<' '<<best*1e6<<'\\n';","++row;"),
    ('double best=0,hit=0,frac=0;\n  int cut=0;',''),
    ('double s=cdf(z),cost=.555*c/1098.+s*screens*8.1;','double s=cdf(z);'),
])
