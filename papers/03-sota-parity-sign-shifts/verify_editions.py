"""Match common positive rows against the tables and both TeX sources."""
import json
import re
import sys
from fractions import Fraction
from pathlib import Path

archive = Path(__file__).resolve().parent
short = archive.parent / "03-short-sota-parity-sign-shifts"
tables = archive.parents[1] / "tables"
assert __debug__ and sys.argv[1:] in ([], ["--red"])

def compact(s):
    return re.sub(r"[\s$+]", "", s)

def load(name):
    return json.loads((tables / ("r23_" + name + ".json")).read_text())

def scaled(r, key, scale):
    a = r[key]
    v = Fraction(int(a["num"]), int(a["den"])) * scale
    assert v.denominator == 1
    return int(v)

def check(values, source):
    target = "&".join(map(str, values))
    lines = [compact(s).rstrip("\\") for s in source.splitlines()]
    assert any(s == target or s.startswith(target + "&") for s in lines), target

for f in short.glob("*.json"):
    name = "r23_fifth.json" if f.name == "fifth.json" else f.name
    assert f.read_bytes() == (tables / name).read_bytes(), f.name

q = (short / "main.tex").read_text("ascii")
if "--red" in sys.argv:
    q = q.replace("360,60,39", "360,75,48")
def paper(name):
    return (archive / (name + ".tex")).read_text("ascii")

claims = {}
for r in load("fifth")["rows"]:
    d, t = max(r["shifts"]), r["rough_den"]
    claims[3,d] = t
    v = [scaled(r["rationals"], "green_" + k, 10**7) for k in ("T","A","B","C","gap")]
    assert sum(v[:-1]) - 10**7 == v[-1] > 0
    step, rem = divmod(r["mesh"], 5*(len(r["knots"])-1))
    assert rem == 0
    for src in (q, paper("sym42")):
        check([d, *v], src)
        check([d, t, r["k"], r["mesh"], r["extension"], r["degree"], step], src)
    assert f"({d},{t})" in compact(paper("main"))

for name in ("d20_b5_sym","b5_ladder","enlarged_b5_b7"):
    for r in load(name)["rows"]:
        d, b = r["diameter"], r["b0"]
        if d == 36 or (name == "enlarged_b5_b7" and d == 20):
            continue  # archival rows only
        a = r["green_scaled_1e7"]
        if isinstance(a, dict):
            t = scaled(r, "t_green", 1)
            claims[b,d] = t
            v = [a[k] for k in ("T","A","B","C","D3","E4")]
            check([d,b,t,r["inv_delta"],r["N"],r["mesh_h"],r["m_shift"],r["step"],r["s4"]], q)
            src, first = "nacre-d20-b5", t
        else:
            assert int(r["t_green_den"]) == 1
            t, v = int(r["t_green_num"]), a
            src, first = "nacre-enlarged-b5-b7", d
            assert f"({d},{t})" in compact(q)
        gap = r["green_gap_1e7"]
        assert sum(v) - 10**7 == gap > 0
        check([first,*v,gap],q)
        check([d,r["k"],b,t,*v,gap],paper(src))

r = load("rotate")["rationals"]
v = [scaled(r,"189_"+k,10**10) for k in ("gain1","gain2","gain3","gain4","good","cost","gap")]
assert sum(v[:5])-v[5] == v[6] > 0
check([189,*v],paper("peel"))
assert "+".join(map(str,v[:5])) + f"-{v[5]}={v[6]}" in re.sub(r"\s","",q)
claims[11,16] = 189
for b in (3,5,7,11):
    ds = sorted(d for k,d in claims if k == b)
    check([b,",".join(map(str,ds)),",".join(str(claims[b,d]) for d in ds)],q)
print("Matched 10 headline rows and two fixed-polynomial comparisons.")
