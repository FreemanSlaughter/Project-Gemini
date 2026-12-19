"""Check search coordinates, prior starts, all retained proofs and strict merit cutoffs."""
import argparse
import csv
from decimal import Decimal as D
import math
import sys
import groups
from groups import GROUPS
from scan import HERE, ROOT, PACKED

sys.path.insert(0,str(ROOT/'pursuit'))
from review import PRIMES, STEP, catalogue, check_progress, cover, cutoff, expand, replay, save, survivors


def prior_starts():
    fields = catalogue()
    for previous in getattr(groups,'PREVIOUS',('pursuit',)):
        with (ROOT/previous/'results.tsv').open() as f:
            for row in csv.DictReader(f,delimiter='\t'):
                g = int(row['gap'])
                if int(row['first_prime']) < expand(fields[g]):
                    fields[g] = row['first_prime']
    return fields


def check_prefix(origin,n,p,early):
    """A retained window must have failed the initial Fermat tests on both sides."""
    alive=bytearray([1])*n
    depth=7000 if p<=139 else 16384
    for q in PRIMES:
        if q>depth:
            break
        first=(-origin)%q
        alive[first::q]=bytes(len(range(first,n,q)))
    for offsets in (range(n//2-1,-1,-1),range(n//2,n)):
        prefix=[origin+j for j in offsets if alive[j]][:early]
        if len(prefix)!=early or any(pow(2,v-1,v)==1 for v in prefix):
            raise ValueError('Candidate does not pass the prefix filter')
    return sum(alive)


def check_separation():
    """Prove non-overlap of trial windows within this set and against earlier runs."""
    runs = []
    for previous in getattr(groups,'PREVIOUS',('pursuit',)):
        with (ROOT/previous/'counts.tsv').open() as f:
            for r in csv.DictReader(f,delimiter='\t'):
                p,n = int(r['primorial_bound']),int(r['window_length'])
                a,b = cover(p,n,int(r['run'][1:]),ROOT/previous)
                runs.append((previous+' '+r['run'],a,b,n,int(r['first_m']),int(r['last_m'])))
    for tag,p,n,start,blocks,early,cuts in GROUPS:
        for i in cuts:
            a,b = cover(p,n,i,HERE)
            last = start+blocks*STEP-1
            for name,c,d,w,first,end in runs:
                if start*a+b>end*c+d+w-1 or last*a+b+n-1<first*c+d:
                    continue
                common = math.gcd(a,c)
                if (b-d)%common < w or (d-b)%common < n:
                    raise ValueError(f'Possible overlap {tag}{i} vs {name}')
            runs.append((tag+str(i),a,b,n,start,last))


def collect(partial=False):
    if not partial:
        check_separation()
        for name,src in getattr(groups,'DESIGNS',[('12000.331','wheel5'),('15200.359','bigger5'),('4400.137','mid5'),
                         ('13900.331','covers331'),('4450.137','cover4450')]):
            path='cover/custom.'+name
            if (HERE/path).read_bytes() != (ROOT/src/path).read_bytes():
                raise ValueError(f'Cover differs from design in {src}')
    fields = prior_starts()
    hits,counts = [],[]
    for group,p,n,start,blocks,early,cuts in GROUPS:
        for i,cut in cuts.items():
            tag = group+str(i)
            base = HERE/'logs'/tag
            log,pairs = base.with_suffix('.log'),base.with_suffix('.txt')
            if partial and (not log.exists() or not pairs.exists()):
                continue
            lines = log.read_text().splitlines()
            if partial and not lines:
                continue
            if not partial:
                check_progress(lines,blocks,tag)
            last = lines[-1].split()
            seen,selected,tests = (int(last[j]) for j in (0,2,4))
            rejected = 0
            if early:
                previous = 0
                for line in lines:
                    row = line.split()
                    rejected = int(row[10])
                    if row[9]!='rejected' or not previous<=rejected<=int(row[2]):
                        raise ValueError(f'Bad early exit count {tag}')
                    previous = rejected
                if rejected>selected:
                    raise ValueError(f'Too many early exits {tag}')
            skipped = 0
            if group in PACKED:
                for line in lines:
                    row = line.split()
                    if row[11]!='skipped' or int(row[12])<skipped:
                        raise ValueError(f'Invalid skipped count {tag}')
                    skipped = int(row[12])
            a,b = cover(p,n,i,HERE)
            choices = []
            for line in pairs.read_text().splitlines():
                printed,*numbers = line.split()
                gap,lo,hi,row,m,x,y = map(int,numbers)
                origin = a*m+b
                merit = D(gap)/D(lo).ln()
                if not (row==i and start<=m<start+blocks*STEP and origin+x==lo
                        and origin+y==hi and x<n//2<=y and hi-lo==gap and gap>0
                        and abs(D(printed)-merit)<D('1e-9')):
                    raise ValueError(f'Invalid candidate {tag} {line}')
                old = expand(fields[gap])
                choices.append((merit,gap,lo,hi,m,x,y,old))
            if partial and not choices:
                continue
            best = max(choices)[0]
            if not partial and abs(best-D(last[6]))>D('0.000051'):
                raise ValueError(f'Maximum differs from log in {tag}')
            counts.append([tag,p,n,start,start+blocks*STEP-1,cut,early,seen,selected,
                           rejected,tests,last[8].removesuffix('s'),f'{best:.12f}'])
            if PACKED:
                counts[-1].append(skipped)
            for merit,gap,lo,hi,m,x,y,old in choices:
                if merit<min(best,D(24)) and lo>=old:
                    continue
                size = survivors(a*m+b,n,p)
                if early and not partial and check_prefix(a*m+b,n,p,early)!=size:
                    raise ValueError(f'Sieve mismatch for {tag}')
                if size>cut:
                    raise ValueError(f'Survivor count above cutoff at {tag} {m}')
                goal,_ = cutoff(lo)
                hits.append((merit,tag,m,x,y,size,gap,lo,hi,old,D(gap)/D(old).ln(),goal))
    if len({r[7] for r in hits})!=len(hits):
        raise ValueError('Duplicate pairs')
    print('Windows, selected, early exits, tests',*(sum(row[i] for row in counts) for i in (7,8,9,10)),flush=True)
    return sorted(hits,reverse=True),counts


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--partial',action='store_true')
    mode.add_argument('--generate',action='store_true')
    args = parser.parse_args()
    hits,counts = collect(args.partial)
    if args.partial:
        for m,t,mult,x,y,c,g,lo,hi,old,prior,goal in hits:
            print(f'{t} {mult} {g} {m:.12f} {m-prior:+.8f} {goal}')
        return
    rows = [replay(row,args.generate,HERE) for row in hits]
    save('counts.tsv','run primorial_bound window_length first_m last_m cutoff prefix_pairs windows selected early_exits screens cpu_seconds best_merit'+(' skipped' if PACKED else ''),
         counts,args.generate,HERE)
    save('results.tsv','run multiplier left_offset right_offset survivors gap first_prime second_prime merit previous_start previous_merit delta minimum_gap_for_overall_record shortfall',
         rows,args.generate,HERE)


if __name__=='__main__':
    main()
