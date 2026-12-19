"""Compare nominal probabilities, certified hits, replay counts and test costs."""
import csv
import math
from pathlib import Path
import sys

here=Path(__file__).resolve().parent
root=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else here.parent
DEPTHS=(0,24,32,34,40,48,56,64)
PRICE=1.314e-14

def read(path):
    with path.open() as f:
        return list(csv.DictReader(f,delimiter='\t'))

def write(name,header,rows):
    with (here/name).open('w') as f:
        out=csv.writer(f,delimiter='\t',lineterminator='\n')
        out.writerow(header.split())
        for row in rows:
            out.writerow([f'{v:.10g}' if isinstance(v,float) else v for v in row])

def poisson_cdf(n,mu):
    # Used only for the rare tails above 24.
    mass=total=math.exp(-mu)
    for i in range(1,n+1):
        mass*=mu/i
        total+=mass
    return total

def poisson_interval(n):
    def cutoff(k,q):
        a,b=0.,100.
        for i in range(90):
            m=(a+b)/2
            if poisson_cdf(k,m)>q: a=m
            else: b=m
        return (a+b)/2
    return cutoff(n-1,.975),cutoff(n,.025)

def predicted_clear(row,A,P):
    # Uniform multiplier integration. The cutoff can vary in selection
    # frequency with m, so this is a check of the average, not an identity.
    k=int(row['prefix_pairs'])
    m1,m2=map(int,(row['first_m'],row['last_m']))
    count=int(row['selected'])
    p=[P/math.log(A*(m1+(m2-m1)*(x+.5)/1024)) for x in range(1024)]
    n=sum((1-q)**(2*k) for q in p)*count/len(p)
    logical=sum((1+(1-q)**(2*k))/q for q in p)*count/len(p)
    return n,logical

def main():
    runs={}
    hits={}
    for folder in ('aim','early359'):
        proofs=read(root/folder/'results.tsv')
        for row in read(root/folder/'counts.tsv'):
            if row['primorial_bound']!='359': continue
            key=folder,row['run']
            runs[key]=row
            hits[key]=[float(p['merit']) for p in proofs if p['run']==key[1] and float(p['merit'])>24]
    data={}
    for r in read(here/'samples.tsv'):
        key=(r['folder'],r['run'])
        profile=r['profile']
        depth=r['K']
        t=-1 if r['threshold']=='best' else float(r['threshold'])
        ix=key,profile,depth,t
        factor=1 if profile=='mid' else int(runs[key]['selected'])/int(r['selected'])
        assert ix not in data
        data[ix]=float(r['mass'])*factor,float(r['screens'])*factor,int(r['selected'])

    primes=[i for i in range(2,16385) if all(i%j for j in range(2,math.isqrt(i)+1))]
    A=math.prod(i for i in primes if i<=359)
    P=math.prod(i/(i-1) for i in primes)
    summary=[]
    for key,row in runs.items():
        k=row['prefix_pairs']
        pres,logical=predicted_clear(row,A,P)
        n=int(row['selected'])
        clear=n-int(row['early_exits'])
        tests=int(row['screens'])+int(row.get('skipped',0))
        mu=data[key,'tails',k,24][0]
        at_max=data[key,'tails',k,-1][0]
        summary.append([*key,n,clear,pres,tests,logical,len(hits[key]),mu,float(row['best_merit']),at_max,math.exp(-at_max)])
    write('rows.tsv','folder run selected clear predicted_clear tests predicted_tests above24 predicted_above24 best mass_at_best cdf_at_best',summary)
    pp=sorted(r[-1] for r in summary)
    dist=max(max((i+1)/len(pp)-v,v-i/len(pp)) for i,v in enumerate(pp))
    print('maximum_cdf_mean',f'{sum(pp)/len(pp):.6f}')
    print('maximum_uniform_distance',f'{dist:.6f}')
    print('runs',len(runs),'windows',sum(int(r['windows']) for r in runs.values()))
    for j in [2,3,4,5,6]:
        print(['selected','clear','predicted_clear','tests','predicted_tests'][j-2],f'{sum(r[j] for r in summary):.12g}')

    thresholds=sorted({t for key,p,k,t in data if p=='tails' and t>0})
    out=[]
    for t in thresholds:
        byrow=[data[key,'tails',r['prefix_pairs'],t][0] for key,r in runs.items()]
        mu=sum(byrow)
        actual=[sum(v>t for v in h) for h in hits.values()]
        N=sum(actual) if t>=24 else "-"
        e_rows=sum(1-math.exp(-m) for m in byrow)
        active=sum(x>0 for x in actual) if t>=24 else sum(float(r['best_merit'])>t for r in runs.values())
        out.append([f"{t:.14g}",N,mu,active,e_rows,-math.expm1(-mu),poisson_cdf(N,mu) if t>=24 else "-"])
        if t==24:
            lo,hi=poisson_interval(N)
            print('above24_ratio_95pct',f'{lo/mu:.6f}',f'{hi/mu:.6f}')
            print('observed_repeat_rows',sum(x>=2 for x in actual))
            print('expected_repeat_rows',f'{sum(1-(1+m)*math.exp(-m) for m in byrow):.6f}')
    write('tails.tsv','merit above predicted_above rows predicted_rows prob_any poisson_cdf',out)

    # The centre blocks are an exact match to the retention experiment.
    actual=read(root/'early359/retention.tsv')
    out=[]
    for k in DEPTHS:
        chosen=[r for r in actual if int(r['K'])==k]
        for t in range(12,25,2):
            observed=expected=0
            for r in chosen:
                m,_,N=data[('early359',r['run']),'mid',str(k),t]
                assert N==int(r['selected'])
                observed+=int(r[f'above{t}'])
                expected+=m
            out.append([k,t,observed,expected,(observed-expected)/math.sqrt(expected)])
    write('matched.tsv','K merit above predicted_above poisson_z',out)

    target=thresholds[-1]
    out=[]
    for k in ['0','24','32','34','40','48','56','64','80','96','128','adaptive','relaxed']:
        gain=cost=0
        for key in runs:
            m,c,_=data[key,'tails',k,target]
            gain+=m
            cost+=c
        out.append([k,gain,cost,gain/cost])
    write('adaptive.tsv','policy mass logical_tests mass_per_test',out)
    lower=out[6][-1]
    floor=out[0][2]/2
    _,g,c,_=out[-1]
    delta=g-PRICE*c
    upper=PRICE+delta/(floor if delta>=0 else 2*floor)
    print('upper_rate',f'{upper:.11g}')
    print('K56_gain_pct_vs_32',f'{100*(lower/out[2][-1]-1):.6f}')
    print('adaptive_gain_pct_vs_56',f'{100*(out[-2][-1]/lower-1):.6f}')
    print('upper_gain_pct_vs_56',f'{100*(upper/lower-1):.6f}')
    assert all(x[-1]<=upper*(1+1e-8) for x in out[:-1])

if __name__=='__main__':
    main()
