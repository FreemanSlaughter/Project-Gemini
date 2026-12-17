import re
import sys

door = open(sys.argv[1]).read().split("\n")
lean = open(sys.argv[2]).read()
NAT = chr(8469)
ARROW = chr(8594)
INTZ = chr(8484)


def rows(start):
    return "".join(ln.strip() for ln in door[start:start + 6])


def lean_list(name):
    m = re.search(r"def " + name + r" : List " + NAT + r" :=\s*\[(.*?)\]", lean, re.S)
    return [int(x) for x in re.findall(r"\d+", m.group(1))]


for name, start in (("digR", 25), ("digB", 37)):
    d = [int(c) for c in rows(start)]
    l = lean_list(name)
    print(name, "door len", len(d), "lean len", len(l), "equal", d == l)
    if d != l:
        bad = [i for i in range(min(len(d), len(l))) if d[i] != l[i]]
        print("first mismatches", bad[:10])


def weights(name):
    pat = r"def " + name + r" : " + NAT + " " + ARROW + " " + INTZ + r" := fun r =>\s*\[(.*?)\]\.getD"
    m = re.search(pat, lean, re.S)
    return [int(x) for x in re.findall(r"-?\d+", m.group(1))]


def door_line(i):
    return [int(x) for x in door[i].split()]


for name, i in (("RA", 21), ("RB", 22), ("RC", 23), ("BA", 33), ("BB", 34), ("BC", 35)):
    try:
        print(name, weights(name) == door_line(i))
    except Exception as e:
        print(name, "parse error", e)
