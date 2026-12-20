"""Compare three search rules on matched windows and estimate the distribution of large merits."""
from pathlib import Path
from tempfile import TemporaryDirectory
import csv,math,os,subprocess,sys
from groups import HERE,ROOT,GROUPS,BASE,limits,previous
sys.path[:0]=[str(ROOT/'staged9'),str(ROOT/'rank8'),str(ROOT/'pursuit')]
from review import cover
from check import primes
from experiment import command
from forecast import LEVELS

def build(tmp):
    # Force the original noncompact strikes, independently of the production build.
    text=(ROOT/'beyond10/compile.py').read_text()
    point=text.index('flags=['+"'-DPROFILE331',")
    text=text[:point]+"""patch('#include "stages.hpp"','#include "stages.hpp"\\n#include "forecast.hpp"')
patch(' Stages stages(', ' Forecast forecast(ranker,primes,A,B,N,blocks);\\n Stages stages(')
patch('            cout<<"\\\\n";\\n            continue;', '''            if(a<=c32&&b<=c65&&d<=ceiling){
                cout<<" ";
                forecast.print(i,sieve,xs,mid,deep,tmp.data(),result);
            }else cout<<char(10);
            continue;''')
"""+text[point:]
    text=text.replace("'-I',here,*flags","'-I',here,'-I',root/'staged9','-DPREFIX_COUNTS',*flags")
    (tmp/'compile.py').write_text(text)
    exe=tmp/'dump'
    subprocess.run([sys.executable,tmp/'compile.py','--root',ROOT,'--gmp','-o',exe],check=True)
    return exe

def profile(exe,g,i):
    tag,p,n,start,blocks,k,cuts=g
    step,base=cover(p,n,i,HERE)
    coarse=BASE[tag][i]
    new=limits(tag,i)
    old=previous(tag,i)
    assert max(coarse,old[0])<=new[0] and blocks>=32
    alpha=math.prod(q/(q-1) for q in primes)
    chosen=[]
    prior=[]
    single=[]
    extra=[]
    added=late=0
    remain=[]
    prob=[]
    forecasts=[]
    marginal=[]
    dropped=[]
    for j in range(4):
        first=start+16384*((2*j+1)*blocks//8-4)
        r=subprocess.run(command(exe,g,i,first,8,True),cwd=HERE,env=dict(os.environ,GAP_WHEEL=str(p)),
                         check=True,capture_output=True,text=True)
        data=r.stdout.splitlines()
        assert len(data)==int(r.stderr.splitlines()[-1].split()[14])
        for line in data:
            m,c,d,e,f,s,left,*levels=line.split()
            m,c,d,e,f,left=map(int,(m,c,d,e,f,left))
            s=float(s)*1e-13
            assert new[0]>=c>=d>=e>=f>=0 and 0<=left<=2*k
            if c<=coarse:single.append(s)
            prev=c<=old[0] and d<=old[1] and e<=old[2] and f<=old[3]
            now=d<=new[1] and e<=new[2] and f<=new[3]
            assert len(levels)==len(LEVELS)*now
            if prev:
                prior.append(s)
                if not now:dropped.append(s)
            if d<=new[1] and new[2]<e<=new[2]+8:
                late+=1
                if f<=new[3]:extra.append(s)
            if not now:continue
            if not prev:marginal.append(s)
            chosen.append(s)
            added+=c>coarse
            remain.append(left)
            prob.append((1-alpha/math.log(step*m+base))**left)
            forecasts.append(tuple(map(float,levels)))
    def fmt(x):return format(x,'.12g')
    def mass(a):return fmt(math.fsum(a))
    assert len(chosen)==len(prior)-len(dropped)+len(marginal)
    estimates=[len(single),len(chosen),added,fmt(sum(remain)/len(remain)),fmt(math.fsum(prob)/len(prob)),
               mass(single),mass(chosen),late,len(extra),mass(extra),len(prior),mass(prior),len(marginal),
               mass(marginal),len(dropped),mass(dropped)]
    totals=[mass(v) for v in zip(*forecasts,strict=True)]
    assert math.isclose(float(totals[-1]),float(mass(chosen)),rel_tol=2.e-10)
    return estimates,totals

def run(dest):
    dest.mkdir(parents=True,exist_ok=True)
    with TemporaryDirectory() as tmp,(dest/'estimates.tsv').open('w') as f,(dest/'forecast.tsv').open('w') as h:
        exe=build(Path(tmp))
        def writer(file):return csv.writer(file,delimiter='\t',lineterminator='\n').writerow
        a,b=writer(f),writer(h)
        a('run windows baseline staged added mean_remaining pass_probability base_expected staged_expected extra_third extra_final extra_expected prior prior_expected gained gained_expected lost lost_expected'.split())
        b(['run','windows','selected',*LEVELS])
        for g in GROUPS:
            for i in g[-1]:
                est,levels=profile(exe,g,i)
                name=g[0]+str(i)
                a([name,524288,*est])
                b([name,524288,est[1],*levels])
                f.flush()
                h.flush()
if __name__=='__main__':run(Path(sys.argv[1]))
