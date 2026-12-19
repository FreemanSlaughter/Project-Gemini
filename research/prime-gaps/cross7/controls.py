"""Compare actual donor residues with random donor pools at the same search budget."""
import csv
import math
import random
from statistics import mean
from combine import HERE, TAIL, SMALL, WIDTH, GAP, P, MOD, best_for_class, parent_rows

REPS=10
SEED=337359


def validate(rows,parents):
    # Check the unshifted score by tracking the nearest right prime instead
    # of the nearest left. Verify the published shifted rows separately.
    lines=(HERE/'cover/custom.14000.359').read_text().splitlines()
    for row in rows:
        anchor=parents[int(row['anchor'])]
        donors=[parents[int(g)] for g in row['donors'].split(',')]
        if len(set(donors))!=4:
            raise ValueError('Repeated source')
        shift=int(row['shift'])
        residues=[(-anchor)%q for q in SMALL[:-4]]+[(-o)%q for o,q in zip(donors,TAIL,strict=True)]
        if list(map(int,row['shifts_at_347_349_353_359'].split(',')))!=residues[-4:]:
            raise ValueError('Mismatch in donor offsets')
        start=sum(-r*(MOD//q)*pow(MOD//q,-1,q) for r,q in zip(residues,SMALL,strict=True))%MOD
        valid=[t for t in range(1-GAP,GAP) if math.gcd(start+t,MOD)==1]
        n=sum(shift-WIDTH//2<=x<shift+WIDTH//2 for x in valid)
        if int(row['offsets'])!=n:
            raise ValueError('Mismatch in population')
        if int(row['row'])<=len(lines):
            test=[n]+[(r+WIDTH//2-shift)%q for r,q in zip(residues,SMALL,strict=True)]
            if list(map(int,lines[int(row['row'])-1].split()))!=test:
                raise ValueError('Cover differs')
        left=0
        probability=0.
        for i,x in enumerate(valid):
            if x<0:
                continue
            while valid[left]<=x-GAP:
                left+=1
            probability+=P*(1-P)**(i-left)
        probability+=(1-P)**sum(t>=0 for t in valid)
        if not math.isclose(probability,float(row['combined_score']),rel_tol=1e-9):
            raise ValueError('Directional mismatch')


def main():
    with (HERE/'selection.tsv').open() as f:
        rows=list(csv.DictReader(f,delimiter='\t'))
    parents=parent_rows()
    validate(rows,parents)
    rng=random.Random(SEED)
    print('pool','classes','mean_all','mean_top4','best',sep='\t',flush=True)
    def show(name,scores):
        scores=sorted(scores,reverse=True)
        print(name,len(scores),*(f'{x:.10g}' for x in (mean(scores),mean(scores[:4]),scores[0])),sep='\t',flush=True)
    show('unchanged',[float(r['original_score']) for r in rows])
    show('recombined',[float(r['combined_score']) for r in rows])
    for k in range(REPS):
        # A random residue modulo the product gives independent projections.
        mock={g:rng.randrange(math.prod(TAIL)) for g in sorted(parents)}
        show('random'+str(k+1),[best_for_class(parents[int(r['anchor'])],mock)[0] for r in rows])

    # Preserve all zero residues and randomize each nonzero projection.
    # This checks whether striking at the primorial origin explains the lift.
    modulus=math.prod(TAIL)
    for k in range(REPS):
        mock={}
        for g,origin in sorted(parents.items()):
            value=0
            for q in TAIL:
                t=modulus//q
                projection=rng.randrange(1,q) if origin%q else 0
                value+=t*pow(t,-1,q)*projection
            mock[g]=value%modulus
        show('matched'+str(k+1),[best_for_class(parents[int(r['anchor'])],mock)[0] for r in rows])


if __name__=='__main__':
    main()
