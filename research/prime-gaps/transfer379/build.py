"""Build the 379# scorer with a final positional filter."""
import argparse
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess,sys
here=Path(__file__).resolve().parent
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('--root',type=Path,default=here.parent)
p.add_argument('-o',required=True,type=Path)
p.add_argument('--gmp',action='store_true')
a=p.parse_args()
root=a.root.resolve()
text=(root/'rank8/compile.py').read_text()
def edit(old,new):
    global text
    if text.count(old)!=1:raise RuntimeError(old)
    text=text.replace(old,new)
edit('if(!base&&!dump&&!cascade&&!slide)return 1;', '''const bool positional=mode=="position", margin=mode=="margin";
 if(!base&&!dump&&!cascade&&!slide&&!positional&&!margin)return 1;''')
edit('if(d>ceiling)continue;', '''if(positional){
            if(ranker.score(i,sieve,xs,mid,deep,tmp.data()).second < ceiling)continue;
        }else if(margin){
            if(d>ceiling+2)continue;
            if(d>=ceiling-2&&ranker.score(i,sieve,xs,mid,deep,tmp.data()).second<2.5)continue;
        }else if(d>ceiling)continue;''')
with TemporaryDirectory() as tmp:
    folder=Path(tmp)
    (folder/'compile.py').write_text(text)
    subprocess.run([sys.executable,folder/'compile.py','--root',root,'--wheel','379','-o',a.o,*(['--gmp'] if a.gmp else [])],check=True)
