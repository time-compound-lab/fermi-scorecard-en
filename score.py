"""Scoring: compares estimates.py (sample estimates) with actual.py (published figures)."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from estimates import Q, est
from actual import A, DROP

L10 = lambda x: math.log10(x)
gm = lambda xs: math.exp(sum(map(math.log, xs)) / len(xs))
fold = lambda r: max(r, 1 / r)
# Round halves up everywhere (0.875 -> 0.88, 186.5 -> 187). Python's format rounds them down or to even, so one figure could appear as two
up = lambda v: v * (1 + 1e-9)


def score(key):
    x, y = Q[key], A[key]
    assert len(x["f"]) == len(y["f"]), key
    act = [t[0] for t in y["f"]]
    revs = [i for i, t in enumerate(y["f"]) if t[1] == "r"]
    assert len(revs) <= 1, key
    if revs:
        i = revs[0]
        v = x["const"]
        for j, f in enumerate(x["f"]):
            if j != i:
                v *= act[j] ** f["e"]
        act[i] = (y["total"] / v) ** (1 / x["f"][i]["e"])
    e = est(x)
    form = x["const"]
    for f, q in zip(x["f"], act):
        form *= q ** f["e"]
    rows, lg2 = [], 0
    for f, q, t in zip(x["f"], act, y["f"]):
        r = f["v"] / q                       # estimate / actual
        push = r ** f["e"]                   # how many times it pushed the total
        rows.append(dict(name=f["name"], v=f["v"], act=q, r=r, push=push, hit=f["lo"] <= q <= f["hi"],
                         lo=f["lo"], hi=f["hi"], unit=f["unit"], k=f["k"], kind=t[1], src=t[2], note=t[3], e=f["e"], why=f["why"]))
        lg2 += ((L10(f["hi"]) - L10(f["lo"])) / 2) ** 2
    w = 10 ** math.sqrt(lg2)
    worst = 10 ** sum((L10(f["hi"]) - L10(f["lo"])) / 2 for f in x["f"])
    mid = x["const"]
    for f in x["f"]:
        mid *= math.sqrt(f["lo"] * f["hi"]) ** f["e"]
    ratio = e / y["total"]
    gap = form / y["total"]                  # formula gap: the formula with every actual value put in, over the actual total
    p = gap
    for r in rows:
        p *= r["push"]
    assert abs(p / ratio - 1) < 1e-9, key
    return dict(key=key, title=x["title"], unit=x["unit"], seen=x["seen"], est=e, total=y["total"], ratio=ratio,
                fold=fold(ratio), dig=abs(L10(ratio)), gap=gap, rows=rows, lo=mid / w, hi=mid * w, w=w,
                wlo=mid / worst, whi=mid * worst, hit=mid / w <= y["total"] <= mid * w,
                whit=mid / worst <= y["total"] <= mid * worst)


ORDER = [k for k in Q if k in A][:50]
ALL = [score(k) for k in ORDER]

if __name__ == "__main__":
    print("used", len(ORDER), "| dropped", list(DROP), "| spare, not used", [k for k in Q if k not in ORDER and k not in DROP])
    for i, s in enumerate(ALL, 1):
        print(f"{i:2d} {s['key']:9s} estimate {s['est']:.3g}  actual {s['total']:.4g}  {up(s['ratio']):.2f}x  gap {up(s['gap']):.2f}  "
              f"range {'hit' if s['hit'] else 'MISS'} ({s['lo']:.3g} to {s['hi']:.3g}) | " +
              " ; ".join(f"{r['name']} {r['v']:g}/{r['act']:.4g} push {up(r['push']):.2f}{'' if r['hit'] else ' (out of range)'} {r['kind']}" for r in s["rows"]))
    F = [r for s in ALL for r in s["rows"]]
    print("totals: average miss", round(gm([s["fold"] for s in ALL]), 3), "| within 1.25x", sum(s["fold"] <= 1.25 for s in ALL), "| within 2x", sum(s["fold"] <= 2 for s in ALL), "| largest", max((round(s["fold"], 2), s["key"]) for s in ALL))
    for k in (0, 1):
        g = [r for r in F if r["k"] == k]
        print(("judgment", "known figure")[k], len(g), "average miss", round(gm([fold(r["r"]) for r in g]), 3), "in range", sum(r["hit"] for r in g))
    print("totals in range", sum(s["hit"] for s in ALL))
    for n in (0, 1, 2):
        g = [s for s in ALL if s["seen"] == n]
        if g:
            print(("made without knowing the total", "knew the number of digits", "made knowing the total")[n], len(g), "average miss", round(gm([s["fold"] for s in g]), 3))
