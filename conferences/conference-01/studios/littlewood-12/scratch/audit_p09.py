#!/usr/bin/env python3
import pathlib
import re

tex_path = pathlib.Path("/home/brand/Repos/math/conference/round-14/island-4/drafts/ec-dlog-golf-09-outer-collapse-pencils-and-walls/main.tex")
log_path = pathlib.Path("/home/brand/Repos/math/conference/studios/littlewood-12/scratch/paper09-build/main.log")

b = tex_path.read_bytes()
tex = b.decode("latin1")
non_ascii = [i for i, x in enumerate(b) if x >= 128]
semi = tex.count(";")
dashes = list(re.finditer(r"--", tex))

labels = set(re.findall(r"\\label\{([^}]+)\}", tex))
refs = set(re.findall(r"\\(?:eq)?ref\{([^}]+)\}", tex))
bibs = set(re.findall(r"\\bibitem\{([^}]+)\}", tex))
cites = set()
for grp in re.findall(r"\\cite(?:\[[^\]]*\])?\{([^}]+)\}", tex):
    for c in grp.split(","):
        cites.add(c.strip())

print(f"TEX bytes={len(b)} non_ascii={len(non_ascii)} semicolons={semi} double_dashes={len(dashes)}")
print(f"labels={len(labels)} refs={len(refs)} dangling_refs={refs - labels} unref_labels={labels - refs}")
print(f"bibs={len(bibs)} cites={len(cites)} dangling_cites={cites - bibs} unref_bibs={bibs - cites}")

log = log_path.read_text(encoding="latin1")
for pat, name in [
    (r"^!.*", "HARD_BANG"),
    (r"LaTeX Error.*", "LATEX_ERR"),
    (r"LaTeX Warning.*", "LATEX_WARN"),
    (r"Overfull \\[hv]box.*", "OVERFULL"),
    (r"Underfull \\[hv]box.*", "UNDERFULL"),
]:
    hits = re.findall(pat, log, flags=re.M)
    print(f"{name}: {len(hits)}")
    for h in hits:
        print("  ", h)
pages = re.findall(r"Output written on .*?\((\d+) pages", log)
print("Pages:", pages)
