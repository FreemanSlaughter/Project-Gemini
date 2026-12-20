"""Interleave two intact eight-strip blocks without changing fixed boundaries."""
# Freeman Slaughter, University of South Florida, fslaughter@usf.edu
import argparse,subprocess,sys
from pathlib import Path
here=Path(__file__).resolve().parent
def transform(src):
    def replace(old,new):
        nonlocal src
        if src.count(old)!=1:raise RuntimeError(old)
        src=src.replace(old,new)
    a=src.index('static inline U nearest(')
    src=src[:a]+(here/'interleave.inc').read_text()+src[a:]
    replace('Filter filter;', 'Filter filter[2];')
    replace('std::vector<L> steps[8];', 'std::vector<L> steps[16];')
    a=src.index('        const U stop=std::min(last,p+Filter::span);')
    b=src.index('        bool strict=false;',a)
    src=src[:a]+'''        U edge[17]={p},head[16],limit[16],candidate[2][8];
        int lanes=0;
        // The first block ends on exactly the same prime as in the baseline.
        for(int block=0;block<2&&edge[lanes]+bound<last;block++){
            U from=edge[lanes],stop=std::min(last,from+Filter::span);
            filter[block].prepare(from+2);
            for(int j=0;j<8;j++){
                int i=lanes+j;
                edge[i+1]=nearest(from+((stop-from)*(j+1))/8,-1);
                head[i]=edge[i];limit[i]=head[i]+bound;
                steps[i].clear();
            }
            lanes+=8;
            if(edge[lanes]<=from)throw std::runtime_error("no prime found in block");
        }
'''+src[b:]
    a=src.index('        bool strict=false;')
    src=src[:a]+src[a:].replace('j<8;j++','j<lanes;j++').replace('candidate[j]=p;', 'candidate[j/8][j%8]=edge[j&~7];').replace('candidate[j]', 'candidate[j/8][j%8]').replace('filter.latest(', 'filter[j/8].latest(').replace('active|=256;', 'active|=65536;').replace('if(!(active&255))','if(!(active&65535))').replace('int pass=fermat(candidate)&active;', 'int pass=interleave(candidate,active)&active;')
    return src
if __name__=='__main__':
    cli=argparse.ArgumentParser()
    cli.add_argument('--root',type=Path,default=here.parent)
    cli.add_argument('--source',type=Path)
    a=cli.parse_args()
    if a.source:s=a.source.read_text()
    else:s=subprocess.check_output([sys.executable,'-B',a.root/'fast12/hybrid.py','vec-dual-strong-lazy'],text=True)
    print(transform(s),end='')
