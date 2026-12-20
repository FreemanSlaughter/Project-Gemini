"""Compare 359# projections with other designs, including high10 pattern files."""
import sys
from pathlib import Path
from common import HERE,covers,project,distance,reference
parents={project(rs) for count,drop,rs in covers(HERE)}
assert len(parents)==20
if len(sys.argv)<2:raise SystemExit("Usage: separate.py DIRECTORY [DIRECTORY ...]")
for directory in map(Path,sys.argv[1:]):
    other=[]
    for path in sorted((directory/'cover').glob('custom.*')):
        if int(path.suffix[1:])>=359:other.extend(reference(path))
    if (directory/'patterns.txt').exists():other.extend(reference(directory/'patterns.txt'))
    assert other,directory
    d=min(distance(a,b) for a in parents for b in other)
    if d<=10**6:raise ValueError(f'Overlap with {directory}')
    print(len(other),'patterns with minimum projected separation',d)
